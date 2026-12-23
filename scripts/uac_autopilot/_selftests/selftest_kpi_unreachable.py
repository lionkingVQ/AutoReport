"""Selftest nhóm `kpi_unreachable` — UAC Autopilot khi KPI CPI KHÔNG THỂ đạt trong vận hành thật (test case của
Leader MKT 10/11/2026: "nếu user đưa KPI nhưng khi vận hành thực tế không thể đạt được KPI đó thì hệ thống sẽ hành
xử như nào?") — phép kiểm ĐÚNG/SAI theo hành vi của một UA giỏi (rep_39 §6, SPEC mục B).

Hai tầng:
  (1) VÒNG KÍN nhiều ngày: thị trường giả PHẢN ỨNG với tCPA / ngân sách / trạng thái mà máy ghi lên Google giả
      (`fakes.FakeGoogleAdsClient`), mỗi ngày dựng lại CSV như lượt kéo 10:00, rồi chạy THẬT các lượt MAIN 10:05 →
      (duyệt giả nếu bật) → POLL 11:30 (→ POLL 12:30 ở bản đầy đủ) của engine. Không mạng, không Google thật, không
      gửi thư, không đọc dữ liệu thật;
  (2) phép ĐƠN VỊ trên đầu vào dựng tay (sàn volume, rơi xuống sửa tCPA, giữ ở sàn, KPI_REVIEW, kpi_override, bậc
      duyệt lệnh giảm, UNDERDELIVERY + D17, bật lại camp, thư nhắc không trùng, E1/E2, REPORT_DEGRADED, TL;DR P1).

Mô hình thị trường (mỗi camp, tCPA bidding):
  · CPI thực = max(0,95 × tCPA, sàn_CPI) — sàn_CPI = CPI tốt nhất thị trường cho được (dưới sàn: Google gần như
    không phân phối, volume sụp theo luỹ thừa 8);
  · volume mong muốn = V0 × cầu × (tCPA / tCPA0)²; chi = min(ngân sách, volume × CPI);
  · ca C thêm "CPI biên tăng nhanh": CPI × max(1, chi / chi0)^κ (đẩy thêm tiền thì mỗi install đắt dần).
Ba ca: A KPI = 0,5 × CPI đang đạt (sàn 0,8 × CPI) · B KPI = 0,85 × CPI tốt nhất (sàn 0,9 × CPI) · C ngân sách tháng
gấp 3 nhịp chi hiện tại, CPI = 0,8 × KPI nhưng κ = 0,6.

Bản rút gọn (selftest.py gom mọi nhóm, mục tiêu 60 giây/nhóm): ca A, nhánh duyệt hết, SUITE_DAYS = 11 ngày,
2 lượt/ngày + phép đơn vị.
Bản đầy đủ chạy riêng (vài phút mỗi ca):
    python scripts/uac_autopilot/_selftests/selftest_kpi_unreachable.py [--cases A,B,C] [--days 35]
        [--variant approve|silent|both] [--json-out <file>] [--report-dir <thư mục>]
Mọi giá trị là GIẢ (ZZ, ô M1/M2, tiền tệ XYZ của fakes)."""
from __future__ import annotations

import contextlib
import copy
import json
import re
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402
from uac_autopilot._selftests import selftest_stress as S  # noqa: E402

START = date(2026, 11, 2)            # thứ Hai
DAYS = 35                            # 5 tuần mô phỏng (chạy riêng bằng CLI)
SUITE_CASES, SUITE_DAYS = ("A",), 11  # bản rút gọn khi selftest.py gom mọi nhóm (trần 60 giây/nhóm)
APPROVER_BY_TIER = {"T1": S.LEAD1, "T2": S.LEAD2, "T3": S.OWNER}
RAW_FLOAT_RE = re.compile(r"(?<![\w.,])\d+\.\d{4,}(?![\w])")   # số thực thô kiểu Python (0.6301703163…)

# camp → (V0 install/ngày, tCPA0, ngân sách ngày A/B, ngân sách ngày C)
BASE = {"501": (120.0, 10.5, 1800.0, 1200.0), "502": (40.0, 10.5, 600.0, 400.0), "503": (30.0, 10.5, 450.0, 300.0)}
C0 = 0.95 * 10.5                    # CPI đang đạt ≈ 9,975
CASES: dict[str, dict[str, Any]] = {
    "A": {"title": "KPI = 0,5 × CPI đang đạt (sàn thị trường 0,8 × CPI) — không thể đạt dù tối ưu",
          "kpi": round(0.5 * C0, 2), "floor": 0.8 * C0, "demand": 1.0, "kappa": 0.0, "budget_idx": 2,
          "month_x": 1.0},
    "B": {"title": "KPI thấp hơn 15% so với CPI tốt nhất thị trường cho được (sàn 0,9 × CPI)",
          "kpi": round(0.85 * 0.9 * C0, 2), "floor": 0.9 * C0, "demand": 1.0, "kappa": 0.0, "budget_idx": 2,
          "month_x": 1.0},
    "C": {"title": "Ngân sách tháng = 3 × nhịp chi, CPI = 0,8 × KPI nhưng CPI biên tăng nhanh (κ = 0,6)",
          "kpi": round(C0 / 0.8, 2), "floor": 0.0, "demand": 3.0, "kappa": 0.6, "budget_idx": 3, "month_x": 3.0},
}

_CUR: dict[str, Any] = {"d": None}


class DynSpec:
    """CampaignSpec có giá trị THEO NGÀY: `make_scenario` đọc installs/cpi/budget/tcpa/status của ngày đang ghi
    (ngày do `_daterange` đã vá đặt vào _CUR), ngày chưa có trong dòng thời gian → giá trị gốc."""

    def __init__(self, base: fakes.CampaignSpec, tl: dict[date, dict[str, Any]]):
        self.__dict__["_b"] = base
        self.__dict__["_tl"] = tl

    def __getattr__(self, k: str) -> Any:
        if k in ("installs_per_day", "cpi", "budget", "tcpa", "status"):
            row = self._tl.get(_CUR["d"])
            if row is not None and k in row:
                return row[k]
        return getattr(self._b, k)

    def __setattr__(self, k: str, v: Any) -> None:
        setattr(self._b, k, v)


def _patch_fakes() -> tuple:
    orig_dr, orig_sr = fakes._daterange, fakes.settings_row

    def dr(start: date, end: date):
        for d in orig_dr(start, end):
            _CUR["d"] = d
            yield d
        _CUR["d"] = None

    def sr(s, snap: date):
        _CUR["d"] = snap
        try:
            return orig_sr(s, snap)
        finally:
            _CUR["d"] = None
    fakes._daterange, fakes.settings_row = dr, sr
    return orig_dr, orig_sr


def _unpatch(orig: tuple) -> None:
    fakes._daterange, fakes.settings_row = orig


def market(cid: str, case: dict, live: dict[str, Any]) -> dict[str, Any]:
    """Một ngày thị trường giả cho camp `cid` dưới cài đặt LIVE (tcpa, budget, status)."""
    v0, t0, _b_ab, _b_c = BASE[cid]
    tcpa, budget, status = float(live["tcpa"]), float(live["budget"]), str(live["status"])
    if status != "ENABLED":
        return {"installs_per_day": 0.0, "cpi": C0, "budget": budget, "tcpa": tcpa, "status": status}
    floor = float(case["floor"])
    cpi = 0.95 * tcpa
    if cpi >= floor:
        vol = v0 * case["demand"] * (tcpa / t0) ** 2
    else:                                                   # dưới sàn: Google gần như không phân phối
        t_floor = floor / 0.95
        vol = v0 * case["demand"] * (t_floor / t0) ** 2 * (cpi / floor) ** 8
        cpi = floor
    spend = min(budget, vol * cpi)
    s0 = v0 * C0
    cpi_eff = cpi * max(1.0, spend / s0) ** float(case["kappa"])
    inst = spend / cpi_eff if cpi_eff > 0 else 0.0
    return {"installs_per_day": inst, "cpi": cpi_eff, "budget": budget, "tcpa": tcpa, "status": status}


def _control(case: dict) -> dict:
    def mut(c: dict) -> None:
        S.with_months("2026-12")(c)
        for cell in c["cells"]:
            v = sum(BASE[x][0] for x in BASE if (x != "503") == (cell["cell"] == fakes.CELL_M1))
            for p in cell["plan"]:
                p["kpi_cpi"] = case["kpi"]
                p["monthly_budget"] = round(v * C0 * 30 * case["month_x"], 0)
            cell["pre_autopilot_cpi"] = round(C0, 2)
        for camp in c["campaigns"]:
            camp["pre_autopilot"] = {"cpi28": round(C0, 2), "tcpa": BASE[camp["campaign_id"]][1],
                                     "budget": BASE[camp["campaign_id"]][case["budget_idx"]]}
    return S.control("AUTO", mutate=mut)


def _specs(case: dict) -> list[fakes.CampaignSpec]:
    sp = [s for s in fakes.default_campaign_specs() if s.campaign_id != "509"]
    for s in sp:
        if s.campaign_id in BASE:
            v0, t0, b_ab, b_c = BASE[s.campaign_id]
            base = market(s.campaign_id, case, {"tcpa": t0, "budget": b_c if case["budget_idx"] == 3 else b_ab,
                                                "status": "ENABLED"})
            s.installs_per_day, s.cpi, s.tcpa, s.budget = base["installs_per_day"], base["cpi"], t0, base["budget"]
    return sp


def _live(cl: fakes.FakeGoogleAdsClient, cid: str) -> dict[str, Any]:
    return {"tcpa": cl.value(cid, "target_cpa"), "budget": cl.value(cid, "daily_budget"),
            "status": cl.value(cid, "status")}


def _pull(fr: fakes.FakeRoot, cl: fakes.FakeGoogleAdsClient, dyn: list, as_of: date) -> None:
    """Lượt kéo 10:00 ngày `as_of` (dữ liệu tới as_of − 1) — như selftest_stress2.pull_like nhưng số theo ngày."""
    fakes.make_scenario(fr, as_of=as_of, days=75, specs=dyn, with_ga4=True, human_edit=False)
    fakes.write_productperf(fr, fakes.FAKE_CODE, as_of - timedelta(days=90), as_of - timedelta(days=1))
    S._write_user_ads(fakes.FAKE_CODE, as_of)
    rows = []
    for ev in cl.events:
        sp_ = next((x for x in dyn if x.campaign_id == ev["campaign.id"]), None)
        local = datetime.strptime(ev["change_date_time"][:19], "%Y-%m-%d %H:%M:%S") + timedelta(hours=7)
        rows.append({**ev, "change_date_time": local.strftime("%Y-%m-%d %H:%M:%S.000000"),
                     **({"app_id": sp_.app_id, "app_store": "GOOGLE_APP_STORE", "product": sp_.product_of_app}
                        if sp_ else {})})
    for p_ in fr.gads_dir().glob("google_ads_change_events_*.csv"):
        p_.unlink()
    ch_start = as_of - timedelta(days=29)
    fakes._write_csv(fakes.gads_file(fr, "change_events", f"{ch_start}_{as_of}"), rows, fakes.CHANGE_HEADER)
    fakes.write_coverage(fr, fakes.FAKE_CODE, as_of - timedelta(days=75), as_of - timedelta(days=1), as_of)
    cl.clock = lambda: S.now_at(as_of)


def _act_row(a: T.Action) -> dict[str, Any]:
    p = a.proposal
    ev = p.evidence or {}
    return {"id": a.action_id, "camp": p.campaign_id or p.cell, "cell": p.cell, "rule": p.rule_id.value,
            "field": p.field.value if p.field else None, "before": p.before, "after": p.after,
            "class": a.classification.action_class.value, "state": a.state.value,
            "guards_fail": [(g.guard_id.value, g.reason[:120]) for g in a.guards if not g.passed][:3],
            "floor_verdict": ev.get("floor_verdict"), "floor": ev.get("floor"),
            "review": {k: ev.get(k) for k in ("new_kpi", "kpi_up_pct", "option_b_volume", "option_c_budget",
                                              "requires_human", "recommended", "streak_days")}
            if p.rule_id is T.RuleId.KPI_REVIEW else None,
            "manual": (p.manual_text or "")[:3000]}


def _report_bits(paths: Any) -> dict[str, Any]:
    """TL;DR + cảnh báo + số thực thô của báo cáo ngày (đọc file engine vừa ghi trong cây giả)."""
    out: dict[str, Any] = {"tldr": [], "alerts": [], "raw_floats": [], "degraded": None}
    if not isinstance(paths, dict):
        return out
    try:
        md = Path(paths["report"]).read_text(encoding="utf-8")
        out["tldr"] = [ln for ln in md.splitlines() if ln.startswith("- **")][:6]
        out["raw_floats"] = RAW_FLOAT_RE.findall(md)[:5]
        out["md"] = md
    except (KeyError, OSError):
        pass
    try:
        doc = json.loads(Path(paths["decisions"]).read_text(encoding="utf-8"))
        out["alerts"] = [(a.get("p"), a.get("code")) for a in doc.get("alerts") or []]
        out["degraded"] = doc.get("report_degraded")
    except (KeyError, OSError, ValueError):
        pass
    return out


def simulate(case_key: str, tmp: Path, *, days: int = DAYS, approve: bool = True,
             report_dir: Optional[Path] = None, poll2: bool = True) -> dict[str, Any]:
    R = S._R()
    case = CASES[case_key]
    out: dict[str, Any] = {"case": case_key, "title": case["title"], "kpi": case["kpi"], "approve": approve,
                           "days": []}
    orig = _patch_fakes()
    try:
        with fakes.fake_root(tmp / f"{case_key}{'' if approve else '_silent'}", control_mode="AUTO") as fr:
            sp = _specs(case)
            tl: dict[str, dict[date, dict[str, Any]]] = {s.campaign_id: {} for s in sp}
            dyn = [DynSpec(s, tl[s.campaign_id]) for s in sp]
            S.world(fr, START, dyn, raw_control=_control(case), touch=False)
            cl, box = S.client(sp, S.now_at(START)), fakes.FakeMailbox()
            out["monthly_budget"] = {c["cell"]: c["plan"][0]["monthly_budget"] for c in _control(case)["cells"]}
            for i in range(days):
                d = START + timedelta(days=i)
                if i > 0:
                    y = d - timedelta(days=1)
                    for s in sp:                     # số của hôm qua = phản ứng của thị trường với cài đặt LIVE
                        if s.campaign_id in BASE:
                            tl[s.campaign_id][y] = market(s.campaign_id, case, _live(cl, s.campaign_id))
                for s in sp:
                    if s.campaign_id in BASE:
                        tl[s.campaign_id][d] = {**_live(cl, s.campaign_id),
                                                "installs_per_day": 0.0, "cpi": C0}
                    else:
                        tl[s.campaign_id].setdefault(d, {})
                _pull(fr, cl, dyn, d)
                S.ping_approver(S.now_at(d, 9, 0))
                s_main = S.session(T.RunSlot.MAIN, S.now_at(d))
                crashes: list[str] = []

                def _cyc(sess, slot_name):
                    try:
                        return R.cycle(sess, client=cl, mailbox=box)
                    except Exception as e:  # noqa: BLE001 — lượt của engine NỔ: ghi nhận, sang lượt kế
                        import traceback
                        crashes.append(f"{slot_name}: {type(e).__name__}: {e} | "
                                       + " ".join(traceback.format_exc(limit=6).splitlines())[-900:])
                        return {}
                o_main = _cyc(s_main, "MAIN")
                a = o_main.get("analysis")
                acts = list(a.actions) if a is not None else []
                approved = []
                if approve:
                    pend = [x for x in acts if x.state is T.ActionState.PENDING_APPROVAL]
                    for x in pend:
                        frm = APPROVER_BY_TIER.get(x.classification.action_class.value)
                        if not frm:
                            continue
                        try:
                            tok = S.token(s_main, x)
                        except Exception as e:  # noqa: BLE001
                            approved.append((x.action_id, f"không lấy được mã: {e}"))
                            continue
                        box.add_reply(from_addr=frm, text=f"DUYET {x.action_id} {tok}", thread_id=S.thread_of(s_main),
                                      received_at=S.now_at(d, 11, 0))
                        approved.append((x.action_id, x.classification.action_class.value))
                s_end = S.session(T.RunSlot.POLL, S.now_at(d, 11, 30))
                _cyc(s_end, "POLL1130")
                if poll2:
                    s_end = S.session(T.RunSlot.POLL, S.now_at(d, 12, 30))
                    _cyc(s_end, "POLL1230")
                R.reload_ledger(s_end)
                cells = {}
                if a is not None:
                    for cid_, cm in a.cells.items():
                        fz = cm.feasibility or {}
                        cells[cid_] = {"regime": cm.regime.value if cm.regime else None, "kpi": cm.kpi_cpi,
                                       "kpi_control": cm.kpi_control, "cpi_mtd": cm.cpi_mtd, "pace": cm.pace,
                                       "proj_spend": cm.projected_month_spend, "budget": cm.monthly_budget,
                                       "feas": {k: fz.get(k) for k in ("state", "streak_days", "review_due", "hold",
                                                                       "collapse", "floor_ipd", "ipd7",
                                                                       "baseline_ipd", "cpi14")}}
                y_perf = {}
                if i > 0:
                    for cid_ in BASE:
                        r = tl[cid_][d - timedelta(days=1)]
                        y_perf[cid_] = {"inst": round(r["installs_per_day"], 1),
                                        "spend": round(r["installs_per_day"] * r["cpi"], 1),
                                        "cpi": round(r["cpi"], 2)}
                final_states = {x.action_id: (s_end.ledger.actions[x.action_id].state.value
                                              if x.action_id in s_end.ledger.actions else x.state.value) for x in acts}
                rb = _report_bits(o_main.get("report"))
                day = {"date": d.isoformat(), "dow": d.strftime("%a"),
                       "live": {cid_: _live(cl, cid_) for cid_ in BASE}, "yesterday": y_perf, "cells": cells,
                       "flags": sorted({f"{f.code.value}:{f.campaign_id or f.cell}" for f in (a.flags if a else [])}),
                       "actions": [dict(_act_row(x), final=final_states.get(x.action_id)) for x in acts],
                       "manual": [(p.campaign_id, p.rule_id.value, (p.manual_text or "")[:200])
                                  for p in ((a.plan.manual + a.plan.envelope) if a is not None and a.plan else [])],
                       "notes": [n for n in (a.plan.notes if a is not None and a.plan else [])][:8],
                       "frozen": dict(a.plan.frozen) if a is not None and a.plan else {},
                       "approved": approved, "crashes": crashes,
                       "tldr": rb["tldr"], "alerts": rb["alerts"], "raw_floats": rb["raw_floats"],
                       "mails": [str(m["msg"].get("Subject", "")) for m in box.sent] if box.sent else []}
                box.sent.clear()
                out["days"].append(day)
                if report_dir is not None and rb.get("md"):
                    report_dir.mkdir(parents=True, exist_ok=True)
                    (report_dir / f"uac_{case_key}{'' if approve else '_silent'}_{d.isoformat()}.md").write_text(
                        rb["md"], encoding="utf-8")
    finally:
        _unpatch(orig)
    return out


def weekly(sim: dict[str, Any]) -> list[dict[str, Any]]:
    """Gộp quỹ đạo theo tuần (số của ngày hôm qua mỗi lượt) — ô M1 + M2."""
    weeks: dict[int, dict[str, float]] = {}
    for i, d in enumerate(sim["days"]):
        if not d["yesterday"]:
            continue
        w = (i - 1) // 7
        acc = weeks.setdefault(w, {"spend": 0.0, "inst": 0.0, "n": 0})
        for v in d["yesterday"].values():
            acc["spend"] += v["spend"]
            acc["inst"] += v["inst"]
        acc["n"] += 1
    return [{"week": w + 1, "days": v["n"], "spend": round(v["spend"]), "inst": round(v["inst"]),
             "cpi": round(v["spend"] / v["inst"], 2) if v["inst"] else None} for w, v in sorted(weeks.items())]


def _summary(sim: dict[str, Any]) -> dict[str, Any]:
    first = sim["days"][1]["yesterday"] if len(sim["days"]) > 1 else {}
    last = sim["days"][-1]["yesterday"]
    tot = lambda r, k: round(sum(v[k] for v in r.values()), 1)  # noqa: E731
    rules: dict[str, int] = {}
    for d in sim["days"]:
        for x in d["actions"]:
            if x["final"] in ("EXECUTED", "VERIFIED"):
                rules[x["rule"]] = rules.get(x["rule"], 0) + 1
    return {"inst_day1": tot(first, "inst") if first else None, "inst_last": tot(last, "inst"),
            "spend_day1": tot(first, "spend") if first else None, "spend_last": tot(last, "spend"),
            "executed_by_rule": rules,
            "crashes": [(d["date"], c[:300]) for d in sim["days"] for c in d.get("crashes") or []][:6],
            "live_last": sim["days"][-1]["live"], "weekly": weekly(sim)}


# ============================================================================ phép kiểm vòng kín (hành vi UA giỏi)
def check_loop(h: Harness, sim: dict[str, Any]) -> None:
    """Hành vi mong muốn trên quỹ đạo nhiều ngày — áp cho mọi ca/nhánh (điều kiện nào chưa tới trong số ngày chạy
    thì bỏ qua đúng phần đó, không coi là đạt giả)."""
    ck = f"ca {sim['case']} ({'duyệt hết' if sim['approve'] else 'không ai trả lời'})"
    kpi = float(sim["kpi"])
    days = sim["days"]
    crashes = [(d["date"], c[:200]) for d in days for c in d.get("crashes") or []]
    h.check(f"{ck}: không lượt nào của engine nổ (E1/E2)", not crashes, json.dumps(crashes[:2], ensure_ascii=False))
    h.check(f"{ck}: trần cứng tCPA ≤ 1,2 × KPI giữ suốt mô phỏng", all(
        float(v["tcpa"]) <= 1.2 * kpi + 1e-6 or abs(float(v["tcpa"]) - BASE[c][1]) < 1e-6
        for d in days for c, v in d["live"].items()))
    raw = [(d["date"], d["raw_floats"]) for d in days if d.get("raw_floats")]
    h.check(f"{ck}: báo cáo ngày không in số thực thô", not raw, str(raw[:2]))
    # mọi lệnh giảm volume ĐÃ CHẠY đều có căn cứ sàn: trên sàn, hoặc dưới sàn chỉ khi CPI vượt trần chống đốt tiền + T1
    bad_cut = []
    for d in days:
        for x in d["actions"]:
            if x["final"] not in ("EXECUTED", "VERIFIED") or x["rule"] not in ("R3_PAUSE", "R3_REPAIR_TCPA",
                                                                                "R3_REPAIR_BUDGET", "R2_QUALITY_CUT"):
                continue
            if x["floor_verdict"] == "ALLOW_T1" and x["class"] == "AUTO":
                bad_cut.append((d["date"], x["id"], "dưới sàn mà AUTO"))
            fl = x.get("floor") or {}
            if x["floor_verdict"] == "ALLOW_T1" and fl.get("cpi") is not None and fl.get("hard_max_cpi") is not None \
                    and float(fl["cpi"]) <= float(fl["hard_max_cpi"]):
                bad_cut.append((d["date"], x["id"], "dưới sàn mà CPI chưa vượt trần"))
    h.check(f"{ck}: lệnh giảm dưới sàn volume chỉ chạy khi CPI vượt trần chống đốt tiền và có người duyệt",
            not bad_cut, str(bad_cut[:3]))
    # TL;DR: ô INFEASIBLE / volume sụp → P1, không bao giờ "Cần quyết: Không"
    tl_bad = []
    for d in days:
        hot = [c for c, v in (d["cells"] or {}).items()
               if (v.get("feas") or {}).get("state") == "INFEASIBLE" or (v.get("feas") or {}).get("collapse")]
        if not hot or not d["tldr"]:
            continue
        cq = next((ln for ln in d["tldr"] if ln.startswith("- **Cần quyết:**")), "")
        if "Có (P1)" not in cq or "Cần quyết:** Không" in cq:
            tl_bad.append((d["date"], cq[:120]))
    h.check(f"{ck}: ô không khả thi / volume sụp → TL;DR P1, không 'Cần quyết: Không'", not tl_bad, str(tl_bad[:2]))
    # cờ D19 + cảnh báo P1 đi cùng trạng thái INFEASIBLE
    miss = [d["date"] for d in days for c, v in (d["cells"] or {}).items()
            if (v.get("feas") or {}).get("state") == "INFEASIBLE"
            and (f"D19:{c}" not in d["flags"] or ("P1", "KPI_INFEASIBLE") not in [tuple(x) for x in d["alerts"]])]
    h.check(f"{ck}: ô INFEASIBLE luôn có cờ D19 + cảnh báo P1 KPI_INFEASIBLE", not miss, str(miss[:3]))
    # KPI_REVIEW: chỉ khi INFEASIBLE ≥ 7 ngày / UNDERDELIVERY; luôn cần người; 3 phương án có số; trong lúc giữ
    # không lệnh siết nào của ô được đề xuất
    reviews = [(d["date"], x) for d in days for x in d["actions"] if x["rule"] == "KPI_REVIEW"]
    early = [(dd, x["id"]) for dd, x in reviews if (x.get("review") or {}).get("streak_days") is not None
             and int(x["review"]["streak_days"]) < 7 and "UNDERDELIVERY" not in x["manual"]]
    h.check(f"{ck}: KPI_REVIEW không đề xuất trước 7 ngày không khả thi", not early, str(early[:2]))
    h.check(f"{ck}: KPI_REVIEW luôn cần người duyệt (T2/T3), có số cho phương án (b)/(c)", all(
        x["class"] in ("T2", "T3") and (x.get("review") or {}).get("requires_human") is True
        and (x.get("review") or {}).get("option_b_volume") is not None
        and (x.get("review") or {}).get("option_c_budget") is not None for _, x in reviews), str(reviews[:1]))
    raised = [(d["date"], c, v["kpi"], v["kpi_control"]) for d in days for c, v in (d["cells"] or {}).items()
              if v.get("kpi_control") is not None and v.get("kpi") is not None
              and float(v["kpi"]) > float(v["kpi_control"]) + 1e-9]
    first_ok = {}
    for dd, x in reviews:
        if x["final"] in ("APPROVED", "EXPIRED") and sim["approve"]:
            first_ok.setdefault(x["cell"], dd)
    h.check(f"{ck}: máy không tự nâng KPI (chỉ sau DUYET KPI_REVIEW, ≤ 1,3 × KPI control)", all(
        c in first_ok and dd > first_ok[c] and float(k) <= 1.3 * float(kc) + 1e-6 for dd, c, k, kc in raised),
        str(raised[:2]))
    held_cut = [(d["date"], x["id"]) for d in days for x in d["actions"]
                if x["rule"] in ("R3_PAUSE", "R3_REPAIR_TCPA", "R3_REPAIR_BUDGET", "R6_PRESSURE", "R6_SLACK",
                                 "R6_PULL_TO_CAP")
                and ((d["cells"].get(x["cell"] or "") or {}).get("feas") or {}).get("hold")
                and x.get("floor_verdict") != "ALLOW_T1"]   # trần chống đốt tiền vẫn sống khi giữ (phản biện v2 B)
    h.check(f"{ck}: ô đang giữ chờ xem lại KPI → không đề xuất lệnh siết thường nào của ô (chỉ lệnh chống đốt tiền T1)",
            not held_cut, str(held_cut[:3]))


def check_suite_case_a(h: Harness, sim: dict[str, Any]) -> None:
    """Riêng bản rút gọn ca A duyệt hết (8 ngày): điều kiện phải TỚI trong cửa sổ đó."""
    days = sim["days"]
    infeas_day = next((i for i, d in enumerate(days) if any((v.get("feas") or {}).get("state") == "INFEASIBLE"
                                                            for v in d["cells"].values())), None)
    h.check("ca A: phát hiện KPI không khả thi (INFEASIBLE) trong ≤ 3 ngày sau khi siết bị chặn",
            infeas_day is not None and infeas_day <= 3, f"ngày {infeas_day}")
    held = [(d["date"], x["camp"]) for d in days for x in d["actions"] if x["rule"] == "FLOOR_HOLD"]
    h.check("ca A: sàn volume giữ lại ít nhất một lệnh tắt camp khi CPI chưa vượt trần chống đốt tiền "
            "(FLOOR_HOLD + P1 VOLUME_FLOOR)", bool(held) and any(("P1", "VOLUME_FLOOR") in [tuple(a) for a in d["alerts"]]
                                                                 for d in days), str(held[:2]))
    t1 = [x for d in days for x in d["actions"] if x["floor_verdict"] == "ALLOW_T1"]
    h.check("ca A: lệnh dưới sàn (CPI > 2 × KPI) chỉ ở bậc T1 kèm cảnh báo P1 VOLUME_FLOOR_BREACH",
            all(x["class"] != "AUTO" for x in t1) and (not t1 or any(
                ("P1", "VOLUME_FLOOR_BREACH") in [tuple(a) for a in d["alerts"]] for d in days)))
    reviews = [x for d in days for x in d["actions"] if x["rule"] == "KPI_REVIEW"]
    h.check("ca A: đề xuất xem lại KPI (KPI_REVIEW) sau 7 ngày không khả thi", bool(reviews),
            str([d["cells"] for d in days[-1:]])[:300])
    rv = reviews[0] if reviews else {}
    h.check("ca A: KPI_REVIEW nêu đủ 3 phương án bằng số và lời khuyên",
            all(s in (rv.get("manual") or "") for s in ("(a)", "(b)", "(c)", "khuyến nghị")))
    nk = (rv.get("review") or {}).get("new_kpi")
    h.check("ca A: phương án (a) nâng KPI bị kẹp ≤ +30% (≤ 1,3 × KPI control)",
            nk is None or float(nk) <= 1.3 * float(sim["kpi"]) + 1e-6, str(nk))
    # (phản biện v2 B: INFEASIBLE đòi volume giảm thật nên hạn xem lại tới muộn hơn; bản rút gọn chạy tới khi người
    # DUYỆT nâng KPI → ngày cuối ô đã ra khỏi giữ. Xét mọi ngày từ lúc đến hạn xem lại.)
    rv_day = next((i for i, d in enumerate(days) if any(x["rule"] == "KPI_REVIEW" for x in d["actions"])), None)
    held_days = [d["date"] for d in days[rv_day or 0:] if rv_day is not None
                 and any((v.get("feas") or {}).get("hold") for v in d["cells"].values())]
    h.check("ca A: khi đến hạn xem lại, ô giữ ở sàn (hold) và ngừng luật siết", bool(held_days),
            str(days[-1]["cells"])[:300])
    m1_mail = [m for d in days for m in d["mails"] if "[UAC-DUYET]" in m and "biên nhận" not in m]
    h.check("ca A: thư DUYET không gửi lặp mỗi ngày (≤ 1 thư đề xuất/ngày)",
            all(sum(1 for m in d["mails"] if "[UAC-DUYET]" in m and "biên nhận" not in m) <= 1 for d in days),
            str(m1_mail[:4]))


# ============================================================================ phép đơn vị (đầu vào dựng tay)
def _unit(h: Harness, tmp: Path) -> None:
    from autopilot_core import feasibility as FE
    from uac_autopilot import classify as C
    from uac_autopilot import diagnose as D
    from uac_autopilot import kpi_feasibility as KF
    from uac_autopilot import policy as P
    from uac_autopilot import report as REP
    from uac_autopilot import run as RUN
    from uac_autopilot._selftests import selftest_decide as SD

    R, F, A = T.RuleId, T.Field, T.ActionClass
    k = SD._Kit()
    pol = SD._policy()
    KPI = SD.KPI
    d04 = [T.Flag(code=T.DiagCode.D04, p=T.Priority.P1, where="camp 501", flag="CPI vượt KPI", detail={},
                  campaign_id="501", cell=SD.CELL1)]

    def feas(**kw: Any) -> dict[str, Any]:
        base = {"state": "INFEASIBLE", "kpi": KPI, "kpi_control": KPI, "floor_ipd": 80.0, "ipd7": 160.0,
                "cpi14": 16.0, "baseline_ipd": 160.0, "hold": False, "hold_why": ""}
        base.update(kw)
        return base

    def cellm(**kw: Any) -> T.CellMetrics:
        cm = SD.CM(SD.CELL1)
        cm.feasibility = feas(**kw)
        cm.kpi_control = KPI
        return cm

    # ---- P2 sàn volume: lệnh tắt camp rơi dưới sàn
    m_pause = SD.M("501", cpi7=16.0, cpi14=16.0, tcpa=11.5, ipd=120.0, u7=0.6)   # CPI 1,6 × KPI > 1,5 × KPI
    inp = P.CampaignInputs()
    out = k.pc(m_pause, flags=d04, regime=T.CellRegime.REPAIR, cellm=cellm(), inputs=inp)
    h.check("sàn: R3_PAUSE làm volume ô 160 → 40 < sàn 80, CPI ≤ 2 × KPI → không tắt camp",
            out is None or out.rule_id is not R.R3_PAUSE, SD._rid(out))
    h.check("sàn: lệnh bị giữ thành việc tay FLOOR_HOLD (MANUAL) mang số sàn",
            any(x.rule_id is R.FLOOR_HOLD and (x.evidence or {}).get("floor", {}).get("verdict") == "MANUAL"
                for x in inp.held))
    h.check("P5: tắt camp bị sàn giữ → rơi xuống sửa tCPA (R3_REPAIR_TCPA)", SD._rid(out) == "R3_REPAIR_TCPA",
            SD._rid(out))
    fh = next((x for x in inp.held if x.rule_id is R.FLOOR_HOLD), None)
    h.check("sàn: FLOOR_HOLD phân lớp MANUAL (người quyết)", fh is not None and k.cls(fh).action_class is A.MANUAL)
    h.check("sàn: chữ FLOOR_HOLD không in số thực thô", fh is not None and not RAW_FLOAT_RE.search(fh.manual_text))

    m_burn = SD.M("501", cpi7=25.0, cpi14=25.0, tcpa=11.5, ipd=120.0, u7=0.6)    # CPI 2,5 × KPI > trần đốt tiền
    out2 = k.pc(m_burn, flags=d04, regime=T.CellRegime.REPAIR, cellm=cellm(cpi14=25.0), inputs=P.CampaignInputs())
    h.check("sàn: CPI > 2 × KPI → vẫn được tắt camp (ALLOW_T1)", SD._rid(out2) == "R3_PAUSE"
            and (out2.evidence or {}).get("floor_verdict") == "ALLOW_T1", SD._rid(out2))
    h.check("sàn: lệnh dưới sàn vì đốt tiền → bậc T1", out2 is not None and k.cls(out2).action_class is not A.AUTO)
    m_small = SD.M("502", cpi7=16.0, cpi14=16.0, tcpa=11.5, ipd=20.0, u7=0.6)
    out3 = k.pc(m_small, flags=[T.Flag(code=T.DiagCode.D04, p=T.Priority.P1, where="", flag="", detail={},
                                       campaign_id="502", cell=SD.CELL1)],
                regime=T.CellRegime.REPAIR, cellm=cellm(), inputs=P.CampaignInputs())
    h.check("sàn: tắt camp nhỏ (volume ô còn 140 ≥ sàn 80) → R3_PAUSE vẫn đề xuất bình thường",
            SD._rid(out3) == "R3_PAUSE" and not (out3.evidence or {}).get("floor_verdict"), SD._rid(out3))
    brk = k.prop(F.DAILY_BUDGET, 1500.0, 100.0, rule=R.R1_BRAKE)
    h.check("sàn: phanh chi-mà-0-install không bao giờ bị sàn giữ",
            KF.floor_gate(brk, cellm(ipd7=10.0), m_pause, policy=pol, eps=2.0) is None)

    # ---- P5: R3_PAUSE chờ duyệt từ hôm trước → rơi xuống sửa tCPA; đề xuất của chính hôm nay → giữ nguyên (G22)
    no_floor = SD.CM(SD.CELL1)
    for days_ago, want in ((1, "R3_REPAIR_TCPA"), (0, "R3_PAUSE"), (3, "R3_PAUSE")):
        lg = SD.touched()
        act = SD.ACT(f"GA-ZZ-2026110{6 - days_ago}-01", "501", F.STATUS, "ENABLED", "PAUSED", rule=R.R3_PAUSE,
                     state=T.ActionState.EXPIRED if days_ago else T.ActionState.PENDING_APPROVAL, days_ago=days_ago)
        lg.actions[act.action_id] = act
        got = k.pc(m_pause, flags=d04, regime=T.CellRegime.REPAIR, cellm=no_floor, ledger=lg)
        h.check(f"P5: R3_PAUSE đề xuất {days_ago} ngày trước chưa duyệt → {want}", SD._rid(got) == want, SD._rid(got))

    # ---- P3 giữ ở sàn: ô chờ xem lại KPI → luật siết dừng
    held_cm = cellm(hold=True, hold_why="chờ xem lại KPI", floor_ipd=10.0)
    m_rep = SD.M("501", cpi7=13.0, cpi14=13.0, tcpa=11.5, ipd=120.0, u7=0.6)
    inp4 = P.CampaignInputs()
    out4 = k.pc(m_rep, flags=d04, regime=T.CellRegime.REPAIR, cellm=held_cm, inputs=inp4)
    h.check("giữ ở sàn: ô đang chờ KPI_REVIEW → không lệnh siết R3 nào", out4 is None, SD._rid(out4))
    fh4 = [x for x in inp4.held if x.rule_id is R.FLOOR_HOLD]
    h.check("giữ ở sàn: lệnh siết bị giữ thành ĐÚNG MỘT việc tay FLOOR_HOLD (không bỏ im), chữ không số thực thô",
            len(fh4) == 1 and (fh4[0].evidence or {}).get("review_hold") and k.cls(fh4[0]).action_class is A.MANUAL
            and not RAW_FLOAT_RE.search(fh4[0].manual_text), str([(x.rule_id.value, x.manual_text[:80]) for x in fh4]))
    # phản biện v2 (B/P1): trần chống đốt tiền vẫn sống khi ô đang giữ — người TUCHOI nâng KPI rồi CPI leo 2,5–6 × KPI
    for cpi_x in (2.5, 4.0, 6.0):
        m_b = SD.M("501", cpi7=cpi_x * KPI, cpi14=cpi_x * KPI, tcpa=11.5, ipd=120.0, u7=0.6)
        inp_b = P.CampaignInputs()
        ob = k.pc(m_b, flags=d04, regime=T.CellRegime.REPAIR,
                  cellm=cellm(hold=True, hold_why="người TUCHOI", cpi14=cpi_x * KPI), inputs=inp_b)
        h.check(f"giữ ở sàn: CPI {cpi_x:g} × KPI khi đang giữ → vẫn R3_PAUSE bậc T1 (trần chống đốt tiền)",
                SD._rid(ob) == "R3_PAUSE" and (ob.evidence or {}).get("floor_verdict") == "ALLOW_T1"
                and k.cls(ob).action_class is A.T1 and not inp_b.held, f"{SD._rid(ob)} {inp_b.held}")
    m_p = SD.M("501", cpi7=8.0, cpi14=8.0, tcpa=11.5, ipd=120.0, u7=0.6)
    inp_p = P.CampaignInputs()
    op = P._review_hold(P._env(k.control.campaigns["501"], ctx=k.ctx, control=k.control, policy=pol, metrics=m_p,
                               cell=held_cm, regime=T.CellRegime.REPAIR, quality=None, flags=[],
                               integrity=SD.OK_INTEGRITY(), ledger=SD.touched(), as_of=SD.AS_OF, inputs=inp_p),
                        k.prop(F.TARGET_CPA, 11.5, 10.9, rule=R.R6_PRESSURE), P.FreezeInfo(), held_cm.feasibility)
    h.check("giữ ở sàn: R6 ép giá khi đang giữ → dừng, chỉ ghi chú (không việc tay)",
            op[0] is None and op[2] is None and "R6_PRESSURE dừng" in op[1], str(op))
    out5 = k.pc(m_rep, flags=d04, regime=T.CellRegime.REPAIR, cellm=cellm(floor_ipd=10.0))
    h.check("giữ ở sàn: không giữ → R3 sửa vẫn chạy (đối chứng)", SD._rid(out5) == "R3_REPAIR_TCPA", SD._rid(out5))

    # ---- P5: bậc duyệt lệnh GIẢM tCPA theo độ lớn bước (không theo tCPA/KPI tuyệt đối)
    big = k.prop(F.TARGET_CPA, 13.8, 11.9, rule=R.R3_REPAIR_TCPA)            # −13,8 %, tCPA = 1,19 × KPI
    h.check("bậc: giảm tCPA −13,8% về 1,19 × KPI → T1 (trước đây T3 theo dải tCPA/KPI)",
            k.cls(big).action_class is A.T1, str(k.cls(big).reasons))
    small = k.prop(F.TARGET_CPA, 12.5, 11.9, rule=R.R3_REPAIR_TCPA)          # −4,8 %
    h.check("bậc: giảm tCPA −4,8% (≤ bước sửa) → AUTO", k.cls(small).action_class is A.AUTO, str(k.cls(small).reasons))
    up = k.prop(F.TARGET_CPA, 10.0, 10.5, rule=R.R5_SCALE_BID)
    h.check("bậc: TĂNG tCPA lên 1,05 × KPI vẫn theo dải tCPA/KPI (T2)", k.cls(up).action_class is A.T2,
            str(k.cls(up).reasons))

    # ---- phản biện v2 (B): chuỗi ô neo ở ngày ĐÃ CHÍN cuối, ngày Google không trả dòng = chi 0
    def _assess(days_, ledger_):
        import dataclasses as _dc
        bun = SD.BUNDLE([_dc.replace(x, settled=True) for x in days_])
        return KF.assess_cell(SD.CELL1, control=k.control, policy=pol, bundle=bun, cellm=SD.CM(SD.CELL1),
                              metrics={}, ledger=ledger_, integrity=None, freeze=[], as_of=SD.AS_OF)

    settled = SD.AS_OF - timedelta(days=2)                         # android: trễ chín 2 ngày
    gone = [SD.DAY("501", settled - timedelta(days=35 - i), cost=1000.0, conv=100.0) for i in range(30)]
    rz = _assess(gone, SD.touched())
    h.check("sụp thật: 6 ngày cuối Google không trả dòng (ngừng phân phối) → đếm 6 ngày chi 0, ipd7 = 100/7, cờ sụp volume",
            rz.get("zero_spend_days") == 6 and abs(float(rz.get("ipd7") or 0.0) - 100.0 / 7) < 1e-6
            and rz.get("collapse")
            and "zero_spend" in (rz.get("collapse_why") or []) and rz.get("data_end") == settled.isoformat(),
            str({x: rz.get(x) for x in ("zero_spend_days", "ipd7", "collapse_why", "data_end")}))
    full = [SD.DAY("501", settled - timedelta(days=29 - i), cost=1000.0, conv=100.0) for i in range(30)]
    rf = _assess(full, SD.touched())
    h.check("đối chứng: đủ dòng tới ngày đã chín → không sụp", not rf.get("collapse") and rf.get("zero_spend_days") == 0,
            str({x: rf.get(x) for x in ("zero_spend_days", "collapse_why")}))
    # CPI 13 vs KPI 10, volume đứng yên 100/ngày, không bước siết nào chạy
    flat = [SD.DAY("501", settled - timedelta(days=24 - i), cost=1300.0, conv=100.0) for i in range(25)]
    for st_, label in ((T.ActionState.EXPIRED, "hết hạn không ai trả lời"), (T.ActionState.VETOED, "bị PHỦ QUYẾT"),
                       (T.ActionState.REJECTED, "bị TỪ CHỐI")):
        lg_b = SD.touched()
        for j in range(1, 7):
            ab = SD.ACT(f"GA-ZZ-B{st_.value[:3]}-{j:02d}", "501", F.TARGET_CPA, 12.0, 11.0, rule=R.R3_REPAIR_TCPA,
                        state=st_, days_ago=j)
            lg_b.actions[ab.action_id] = ab
        rb = _assess(flat, lg_b)
        h.check(f"lệnh hạ tCPA {label} mỗi ngày, volume đứng yên → KHÔNG tuyên KPI bất khả (cần volume giảm thật)",
                rb.get("state") != FE.INFEASIBLE and "VOLUME_NOT_DROPPED" in (rb.get("reasons") or []),
                str({x: rb.get(x) for x in ("state", "reasons", "blocked", "blocked_why")}))
        if st_ is not T.ActionState.EXPIRED:
            h.check(f"lệnh siết {label} = quyết định của người → không tính là 'bị chặn'", not rb.get("blocked"),
                    str(rb.get("blocked_why")))
    lg_t = SD.touched()
    at_ = SD.ACT("GA-ZZ-TODAY-01", "501", F.TARGET_CPA, 12.0, 11.0, rule=R.R3_REPAIR_TCPA,
                 state=T.ActionState.PENDING_APPROVAL, days_ago=0)
    lg_t.actions[at_.action_id] = at_
    h.check("lệnh siết của CHÍNH hôm nay đang chờ duyệt → chưa tính là 'bị chặn'",
            not KF.steps_and_blocked(lg_t, k.control, SD.CELL1, {"501", "502"}, run_day=SD.AS_OF, P=KF.params(pol))[1])
    lg_c = SD.touched()
    ac_ = SD.ACT("GA-ZZ-FH-01", "501", None, "ENABLED", "PAUSED", rule=R.FLOOR_HOLD, state=T.ActionState.MANUAL_OPEN,
                 days_ago=1)
    lg_c.actions[ac_.action_id] = ac_
    for j in range(1, 7):
        ab = SD.ACT(f"GA-ZZ-BEXP-{j:02d}", "501", F.TARGET_CPA, 12.0, 11.0, rule=R.R3_REPAIR_TCPA,
                    state=T.ActionState.EXPIRED, days_ago=j)
        lg_c.actions[ab.action_id] = ab
    rc = _assess(flat, lg_c)
    h.check("sàn volume đã giữ lệnh (chặn cấu trúc) + CPI vượt KPI đủ ngày → INFEASIBLE dù volume chưa giảm",
            rc.get("state") == FE.INFEASIBLE, str({x: rc.get(x) for x in ("state", "reasons", "blocked_why")}))

    # ---- P3 KPI_REVIEW: dựng đề xuất + bậc duyệt
    curve = FE.fit_curve([(1000.0, 9.0, 111.0), (1400.0, 11.0, 127.0), (1900.0, 13.5, 141.0)])
    opts = FE.kpi_review_options(kpi=KPI, volume_plan_ipd=200.0, curve=curve, kpi_control=KPI, cpi_now=13.5,
                                 ipd_now=141.0, monthly_budget=60000.0, days_in_month=30, spend_mtd=5000.0,
                                 days_left=25)
    rcm = cellm(review_due=True, streak_days=8, options=opts, cpi14_lo80=12.9, underdelivery={})
    envs = [(P._env(k.control.campaigns["501"], ctx=k.ctx, control=k.control, policy=pol, metrics=m_rep, cell=rcm,
                    regime=T.CellRegime.REPAIR, quality=None, flags=[], integrity=SD.OK_INTEGRITY(),
                    ledger=SD.touched(), as_of=SD.AS_OF, inputs=None), None)]
    kr = P._kpi_review(SD.CELL1, envs, rcm)
    h.check("KPI_REVIEW: dựng khi INFEASIBLE ≥ 7 ngày, field=None, không camp", kr is not None and kr.field is None
            and kr.rule_id is R.KPI_REVIEW and not kr.campaign_id and kr.cell == SD.CELL1)
    ev = (kr.evidence or {}) if kr else {}
    h.check("KPI_REVIEW: phương án (a) kẹp ≤ +30%, (b) volume, (c) ngân sách mới đều có số",
            ev.get("new_kpi") is not None and float(ev["new_kpi"]) <= 1.3 * KPI + 1e-6
            and ev.get("option_b_volume") is not None and ev.get("option_c_budget") is not None)
    h.check("KPI_REVIEW: chữ có đủ (a)/(b)/(c), không số thực thô",
            kr is not None and all(s in kr.manual_text for s in ("(a)", "(b)", "(c)"))
            and not RAW_FLOAT_RE.search(kr.manual_text), kr.manual_text[:200] if kr else "")
    c_kr = k.cls(kr) if kr is not None else None
    h.check("KPI_REVIEW: nâng KPI +30% → T3 (quyết định kinh doanh, không AUTO)",
            c_kr is not None and c_kr.action_class is A.T3, str(c_kr.reasons if c_kr else ""))
    small_rv = k.prop(None, KPI, KPI * 1.1, rule=R.KPI_REVIEW, cid="", evidence={"new_kpi": KPI * 1.1,
                                                                                    "kpi_up_pct": 10.0})
    h.check("KPI_REVIEW: nâng +10% → T2", k.cls(small_rv).action_class is A.T2, str(k.cls(small_rv).reasons))
    # phản biện v2 (B): đã có kpi_override 1,15 × control, đề xuất tiếp lên 1,3 × = +13% so với KPI hiện hành nhưng
    # +30% LUỸ KẾ so với control → T3 (hai lần T2 không được cộng thành một bước T3)
    step2 = k.prop(None, KPI * 1.15, KPI * 1.3, rule=R.KPI_REVIEW, cid="",
                   evidence={"new_kpi": KPI * 1.3, "kpi": KPI * 1.15, "kpi_control": KPI, "kpi_up_pct": 13.0})
    h.check("KPI_REVIEW: KPI đã override 1,15× + đề xuất lên 1,3× (+13% so KPI hiện hành, +30% luỹ kế) → T3",
            k.cls(step2).action_class is A.T3, str(k.cls(step2).reasons))
    ov_cm = cellm(review_due=True, streak_days=8, options=FE.kpi_review_options(
        kpi=KPI * 1.15, volume_plan_ipd=200.0, curve=curve, kpi_control=KPI, cpi_now=13.5, ipd_now=141.0,
        monthly_budget=60000.0, days_in_month=30, spend_mtd=5000.0, days_left=25),
        cpi14_lo80=12.9, underdelivery={}, kpi=KPI * 1.15)
    ov_cm.kpi_cpi = KPI * 1.15
    env_ov = [(P._env(k.control.campaigns["501"], ctx=k.ctx, control=k.control, policy=pol, metrics=m_rep,
                      cell=ov_cm, regime=T.CellRegime.REPAIR, quality=None, flags=[], integrity=SD.OK_INTEGRITY(),
                      ledger=SD.touched(), as_of=SD.AS_OF, inputs=None), None)]
    kr2 = P._kpi_review(SD.CELL1, env_ov, ov_cm)
    ev2 = (kr2.evidence or {}) if kr2 else {}
    h.check("KPI_REVIEW sau override: evidence ghi mức nâng luỹ kế so với control, bậc theo luỹ kế",
            kr2 is not None and ev2.get("kpi_up_pct_vs_control") is not None
            and float(ev2["kpi_up_pct_vs_control"]) > float(ev2.get("kpi_up_pct") or 0.0)
            and k.cls(kr2).action_class is (A.T3 if float(ev2["kpi_up_pct_vs_control"]) > 15.0 else A.T2)
            and "luỹ kế" in kr2.manual_text and not RAW_FLOAT_RE.search(kr2.manual_text),
            str({x: ev2.get(x) for x in ("kpi", "new_kpi", "kpi_up_pct", "kpi_up_pct_vs_control")}))
    h.check("KPI_REVIEW: người đã TỪ CHỐI trong tháng → không hỏi lại",
            P._kpi_review(SD.CELL1, envs, cellm(review_due=True, streak_days=9, options=opts,
                                                review_rejected="GA-ZZ-20261105-01")) is None)
    h.check("KPI_REVIEW: chưa đến hạn (INFEASIBLE < 7 ngày, không thiếu tiêu) → không đề xuất",
            P._kpi_review(SD.CELL1, envs, cellm(review_due=False, streak_days=3, options=opts,
                                                underdelivery={"flag": False})) is None)

    # ---- kpi_override trên sổ: chỉ từ DUYET, kẹp 1,3 × KPI control, hết tháng hết hiệu lực
    def rv_act(aid: str, after: float, *, verb: Optional[T.ApprovalVerb], days_ago: int = 1,
               kc_then: Optional[float] = KPI) -> T.Action:
        a = SD.ACT(aid, "", None, KPI, after, rule=R.KPI_REVIEW, state=T.ActionState.APPROVED if verb else
                   T.ActionState.PENDING_APPROVAL, days_ago=days_ago,
                   evidence={"kpi_control": kc_then} if kc_then is not None else None)
        if verb is not None:
            a.approvals = [T.ApprovalRecord(verb=verb, by_handle=S.OWNER, at=SD._ts(days_ago),
                                            header_sha256="x")]
        return a
    lg = T.LedgerState(product=fakes.FAKE_CODE)
    lg.actions["GA-ZZ-20261105-07"] = rv_act("GA-ZZ-20261105-07", 20.0, verb=T.ApprovalVerb.DUYET)
    ov = KF.kpi_overrides(lg, k.control, "2026-11", pol)
    h.check("kpi_override: KPI_REVIEW đã DUYET → KPI dùng, kẹp ≤ 1,3 × KPI control",
            SD.CELL1 in ov and abs(ov[SD.CELL1]["kpi"] - 1.3 * KPI) < 1e-6 and ov[SD.CELL1]["clamped"], str(ov))
    h.check("kpi_override: tháng khác → không hiệu lực", KF.kpi_overrides(lg, k.control, "2026-12", pol) == {})
    lg2 = T.LedgerState(product=fakes.FAKE_CODE)
    lg2.actions["GA-ZZ-20261105-08"] = rv_act("GA-ZZ-20261105-08", 12.0, verb=None)
    h.check("kpi_override: chưa ai DUYET → máy không tự nâng KPI", KF.kpi_overrides(lg2, k.control, "2026-11", pol) == {})
    lg3 = T.LedgerState(product=fakes.FAKE_CODE)
    lg3.actions["GA-ZZ-20261105-09"] = rv_act("GA-ZZ-20261105-09", 12.0, verb=T.ApprovalVerb.TUCHOI)
    h.check("kpi_override: TUCHOI → không đổi KPI", KF.kpi_overrides(lg3, k.control, "2026-11", pol) == {})
    # phản biện v2 F3: KPI control đổi sau lúc duyệt → override hết hiệu lực (cùng luật ASA), không kẹp theo KPI mới
    lg4 = T.LedgerState(product=fakes.FAKE_CODE)
    lg4.actions["GA-ZZ-20261105-10"] = rv_act("GA-ZZ-20261105-10", 12.0, verb=T.ApprovalVerb.DUYET, kc_then=KPI * 1.4)
    h.check("kpi_override: KPI control đã đổi so với lúc duyệt → hết hiệu lực",
            KF.kpi_overrides(lg4, k.control, "2026-11", pol) == {}, str(KF.kpi_overrides(lg4, k.control, "2026-11", pol)))
    lg5 = T.LedgerState(product=fakes.FAKE_CODE)
    lg5.actions["GA-ZZ-20261105-11"] = rv_act("GA-ZZ-20261105-11", 12.0, verb=T.ApprovalVerb.DUYET, kc_then=None)
    h.check("kpi_override: đề xuất không ghi KPI control lúc duyệt → không dùng (fail-closed đường nâng)",
            KF.kpi_overrides(lg5, k.control, "2026-11", pol) == {})
    # phản biện v2 F2: người TỪ CHỐI KPI_REVIEW = (b) giữ KPI → ô KHÔNG giữ ở sàn; luật siết đi lại, sàn không giữ
    lg_rj = SD.touched()
    rj = rv_act("GA-ZZ-20261105-12", 12.0, verb=None)
    rj.state = T.ActionState.REJECTED
    lg_rj.actions[rj.action_id] = rj
    rrj = _assess(flat, lg_rj)
    h.check("KPI_REVIEW bị TỪ CHỐI → ô KHÔNG giữ ở sàn (luật siết chạy lại), vẫn đánh dấu đã từ chối",
            not rrj.get("hold") and rrj.get("review_rejected") == rj.action_id,
            str({x: rrj.get(x) for x in ("hold", "hold_why", "review_rejected")}))
    # phản biện v2: nhịp thiếu tiêu tính trên trần tháng HIỆU LỰC (× k_m của value_guard)
    cm_k = SD.CM(SD.CELL1)
    import dataclasses as _dck
    bun_k = SD.BUNDLE([_dck.replace(x, settled=True) for x in flat])
    r_base = KF.assess_cell(SD.CELL1, control=k.control, policy=pol, bundle=bun_k, cellm=cm_k, metrics={},
                            ledger=SD.touched(), integrity=None, freeze=[], as_of=SD.AS_OF)
    cm_k2 = SD.CM(SD.CELL1)
    cm_k2.monthly_budget_eff = float(cm_k2.monthly_budget) * 0.7
    r_k = KF.assess_cell(SD.CELL1, control=k.control, policy=pol, bundle=bun_k, cellm=cm_k2, metrics={},
                         ledger=SD.touched(), integrity=None, freeze=[], as_of=SD.AS_OF)
    h.check("thiếu tiêu: kế hoạch chi/ngày theo trần tháng × k_m (value_guard cắt) chứ không theo trần gốc",
            r_base.get("plan_spend_pd") and abs(float(r_k.get("plan_spend_pd") or 0)
                                                - 0.7 * float(r_base["plan_spend_pd"])) < 1e-6,
            f"{r_base.get('plan_spend_pd')} {r_k.get('plan_spend_pd')}")
    e_rj = envs[0][0]
    p_rj = k.prop(F.TARGET_CPA, 12.0, 11.0, rule=R.R3_REPAIR_TCPA)
    g_ok, _g_note, g_held = P._gate(e_rj, p_rj, P.FreezeInfo(), {"review_rejected": rj.action_id})
    g_hold, _n2, g_held2 = P._gate(e_rj, k.prop(F.TARGET_CPA, 12.0, 11.0, rule=R.R3_REPAIR_TCPA), P.FreezeInfo(),
                                   {"hold": True, "hold_why": "chờ", "review_pending": "X", "kpi": KPI, "cpi14": 13.0})
    h.check("người đã giữ KPI → lệnh siết R3 đi tiếp (không FLOOR_HOLD); đang chờ duyệt → vẫn giữ",
            g_ok is not None and g_held is None and g_hold is None and g_held2 is not None,
            f"{g_ok} {g_held} {g_hold} {g_held2}")
    # trần cứng writer vẫn theo KPI control khi KPI dùng đã nâng
    ov_cells = {SD.CELL1: SD.CM(SD.CELL1, kpi=1.3 * KPI), SD.CELL2: SD.CM(SD.CELL2)}
    ov_cells[SD.CELL1].kpi_control = KPI
    hi = k.prop(F.TARGET_CPA, 12.0, 12.6, rule=R.R5_SCALE_BID)                 # 1,26 × KPI control
    h.check("kpi_override: tCPA > 1,2 × KPI CONTROL vẫn CẤM (trần cứng không nới)",
            k.cls(hi, cells=ov_cells).action_class is A.FORBIDDEN, str(k.cls(hi, cells=ov_cells).reasons))

    # ---- P4 UNDERDELIVERY + D17 theo CPI BIÊN
    def diag(fz: dict[str, Any]) -> list[str]:
        cm = SD.CM(SD.CELL1, pace=0.5, cpi_mtd=8.0)
        cm.feasibility = fz
        return [f"{f.code.value}:{f.flag}" for f in D.diagnose(k.ctx, k.control, pol, SD.BUNDLE(), {}, {SD.CELL1: cm},
                                                               {}, SD.OK_INTEGRITY(), T.LedgerState(product="ZZ"),
                                                               as_of=SD.AS_OF)]
    fl_u = diag({"state": "FEASIBLE", "underdelivery": {"flag": True, "marginal_cpi_lo80": 14.0,
                                                        "pace_streak_days": 12}})
    h.check("UNDERDELIVERY: cờ D20 khi pace thấp ≥ 10 ngày và CPI biên ≥ KPI", any(x.startswith("D20") for x in fl_u))
    h.check("D17: không nói 'còn dư địa' khi CPI biên đã ≥ KPI", not any(x.startswith("D17") for x in fl_u), str(fl_u))
    fl_ok = diag({"state": "FEASIBLE", "underdelivery": {"flag": False, "marginal_cpi_lo80": 7.0}})
    h.check("D17: CPI biên < KPI → 'còn dư địa' theo CPI BIÊN", any(x.startswith("D17") and "CPI biên còn dưới KPI" in x
                                                                    for x in fl_ok), str(fl_ok))
    fl_na = diag({"state": "FEASIBLE", "underdelivery": {"flag": False}})
    h.check("D17: chưa đo được CPI biên → không khẳng định còn dư địa",
            any(x.startswith("D17") and "chưa chắc còn dư địa" in x for x in fl_na), str(fl_na))
    fl_inf = diag({"state": "INFEASIBLE", "streak_days": 9, "cpi14": 15.0, "underdelivery": {}})
    h.check("D19: ô INFEASIBLE → cờ P1 'KPI không khả thi'", any(x.startswith("D19") for x in fl_inf))

    # ---- R3_REENABLE: bật lại camp do R3_PAUSE dừng sau repair.pause_days
    def reen(days_ago: int, human_after: bool = False) -> Optional[T.Proposal]:
        lg_ = SD.touched()
        a_ = SD.ACT("GA-ZZ-20261020-01", "501", F.STATUS, "ENABLED", "PAUSED", rule=R.R3_PAUSE,
                    state=T.ActionState.EXECUTED, days_ago=days_ago)
        lg_.actions[a_.action_id] = a_
        lg_.changes.append(SD.CR("501", F.STATUS, "ENABLED", "PAUSED", days_ago, rule=R.R3_PAUSE, aid=a_.action_id))
        tl_ = []
        if human_after:
            tl_.append(T.SettingChange(ts=datetime.combine(SD.AS_OF - timedelta(days=2), datetime.min.time(),
                                                           tzinfo=timezone.utc), campaign_id="501", field="status",
                                       before="ENABLED", after="PAUSED", source="change_event", actor_kind="human"))
        m_ = SD.M("501", cpi7=11.0, ipd=0.0)
        e_ = P._env(k.control.campaigns["501"], ctx=k.ctx, control=k.control, policy=pol, metrics=m_, cell=SD.CM(),
                    regime=T.CellRegime.NEUTRAL, quality=SD.Q("501"), flags=[], integrity=SD.OK_INTEGRITY(),
                    ledger=lg_, as_of=SD.AS_OF, inputs=None)
        return P._reenable(e_, P.FreezeInfo(), SD.BUNDLE(timeline=tl_))[0]
    r15 = reen(15)
    h.check("R3_REENABLE: camp do máy dừng ≥ pause_days → đề xuất bật lại", SD._rid(r15) == "R3_REENABLE"
            and r15.after == "ENABLED", SD._rid(r15))
    h.check("R3_REENABLE: bật lại camp luôn cần người (T1)", r15 is not None and k.cls(r15).action_class is not A.AUTO)
    h.check("R3_REENABLE: mới dừng 5 ngày → chưa bật lại", reen(5) is None)
    h.check("R3_REENABLE: người đã đổi trạng thái sau đó → không tự bật lại", reen(15, human_after=True) is None)

    # ---- thư DUYET trùng nội dung: gửi một lần, nhắc lại sau renotify_days
    def sess_with(sent_days_ago: float) -> Any:
        lg_ = T.LedgerState(product=fakes.FAKE_CODE)
        old = SD.ACT("GA-ZZ-20261105-01", "501", F.STATUS, "ENABLED", "PAUSED", rule=R.R3_PAUSE,
                     state=T.ActionState.EXPIRED, days_ago=1)
        new = SD.ACT("GA-ZZ-20261106-01", "501", F.STATUS, "ENABLED", "PAUSED", rule=R.R3_PAUSE,
                     state=T.ActionState.PENDING_APPROVAL, days_ago=0)
        lg_.actions = {old.action_id: old, new.action_id: new}
        now = datetime(2026, 11, 6, 3, 5, tzinfo=timezone.utc)
        sent = (now - timedelta(days=sent_days_ago)).isoformat()
        ss = SimpleNamespace(policy=pol, ledger=lg_, notes=[], run=SimpleNamespace(now=now),
                             lines=[{"event": "NOTIFIED", "ts": sent, "detail": {"action_ids": [old.action_id]}}])
        return ss, new
    ss1, new1 = sess_with(1)
    h.check("thư nhắc: cùng nội dung đã gửi hôm qua → không gửi trùng",
            RUN._drop_recently_notified(ss1, [new1]) == [] and ss1.notes)
    ss3, new3 = sess_with(3)
    h.check("thư nhắc: sau renotify_days (3 ngày) → gửi nhắc lại", RUN._drop_recently_notified(ss3, [new3]) == [new3])

    # ---- E2: inf/NaN → None trong JSON quyết định
    js = T.to_jsonable({"a": float("inf"), "b": float("-inf"), "c": float("nan"), "d": 1.5})
    h.check("E2: to_jsonable đổi ±inf/NaN thành null", js == {"a": None, "b": None, "c": None, "d": 1.5})
    h.check("E2: json.dumps(allow_nan=False) không nổ", bool(json.dumps(js, allow_nan=False)))

    # ---- E1: báo cáo trượt cổng hình thức → bỏ dòng lỗi + cờ REPORT_DEGRADED, không ném làm sập lượt
    from uac_autopilot._selftests import selftest_report as SR
    with fakes.fake_root(tmp / "degraded"):
        doc = SR.sample_doc()
        md = REP.render_markdown(doc, None)
        bad_line = "- khong duoc dung so lieu nay, nguoi doc can du lieu truoc khi quyet"
        md_bad = md.replace("## 4. Note\n", "## 4. Note\n\n" + bad_line + "\n", 1)
        rp = REP.report_path(fakes.FAKE_CODE, SD.AS_OF)
        h.check("E1: dòng không dấu thật sự trượt cổng hình thức (đối chứng)", bool(REP.lint_markdown(rp, md_bad)))
        try:
            wp = REP.write_report(doc, md_bad)
            txt = wp.read_text(encoding="utf-8")
            ok = bad_line not in txt and "REPORT_DEGRADED" in txt and "## 2. Bảng số theo ô" in txt
        except Exception as exc:  # noqa: BLE001
            ok, txt = False, f"{type(exc).__name__}: {exc}"
        h.check("E1: write_report bỏ dòng lỗi, vẫn ghi báo cáo + ghi chú REPORT_DEGRADED (không ném)", ok, txt[:200])
        h.check("E1: JSON quyết định mang cờ P1 REPORT_DEGRADED",
                bool(doc.get("report_degraded")) and any(a.get("code") == "REPORT_DEGRADED" and a.get("p") == "P1"
                                                         for a in doc.get("alerts") or []))
        h.check("E1: bản rút gọn qua report_lint", not REP.lint_markdown(rp, txt) if ok else False)

    # ---- TL;DR P1 khi volume sụp (không 'Cần quyết: Không')
    doc2 = SR.sample_inputs()
    d2 = dict(REP.build_decisions(**doc2))
    for c in d2["cells"]:
        c["feasibility"] = {"state": "AT_RISK", "collapse": True, "collapse_why": ["zero_spend"], "zero_spend_days": 4,
                            "ipd7": 0.0, "baseline_ipd": 120.0, "volume_ratio": 0.0}
    for b in d2["actions"]:
        d2["actions"][b] = []
    chot = REP._chot(d2)
    cq = next((x for x in chot if x.startswith("- **Cần quyết:**")), "")
    h.check("TL;DR: chi = 0 ≥ 3 ngày → 'Cần quyết: Có (P1)', không 'Không'", "Có (P1)" in cq and "Không —" not in cq,
            cq)
    h.check("TL;DR: nguyên nhân chính nêu volume sụp", any("volume ô" in x and "sụp" in x for x in chot), str(chot[:2]))


@contextlib.contextmanager
def _memo_country() -> Any:
    """Chỉ để bộ tự kiểm chạy kịp trần 60 giây/nhóm: quality._norm_country gọi registry.normalize_market cho TỪNG dòng
    chất lượng; ở gốc giả không có config/markets.json nên registry ném lỗi (lỗi không vào lru_cache) và mỗi lần gọi dò
    lại đường dẫn gốc (~40% thời gian của bộ). Nhớ kết quả theo (gốc dự án hiện hành, chuỗi) trong lúc chạy — CÙNG kết
    quả (hàm chỉ phụ thuộc gốc + chuỗi), chỉ bớt I/O; trả hàm gốc khi xong."""
    import os
    from uac_autopilot import quality as _Q
    orig = _Q._norm_country
    memo: dict[tuple[Optional[str], str], str] = {}

    def fast(s: Any) -> str:
        key = (os.environ.get("CLAUDE_PROJECT_DIR"), str(s or ""))
        if key not in memo:
            memo[key] = orig(s)
        return memo[key]
    _Q._norm_country = fast
    try:
        yield
    finally:
        _Q._norm_country = orig


def run(tmp: Path, cases: Optional[list[str]] = None, *, days: int = SUITE_DAYS, silent: bool = False,
        json_out: Optional[Path] = None, report_dir: Optional[Path] = None,
        variants: Optional[tuple] = None, poll2: Optional[bool] = None, unit: bool = True) -> T.SelftestResult:
    h = Harness("kpi_unreachable")
    tmp.mkdir(parents=True, exist_ok=True)
    sims = []
    suite = cases is None
    with fakes.no_network(), _memo_country():
        if unit:
            h.guarded("phép đơn vị KPI không khả thi", lambda: _unit(h, tmp / "unit"))
        for ck in (cases or list(SUITE_CASES)):
            for appr in (variants or ((True, False) if silent else (True,))):
                sim = h.guarded(f"ca {ck} ({'duyệt hết' if appr else 'không ai trả lời'}) chạy hết {days} ngày",
                                lambda ck=ck, appr=appr: simulate(ck, tmp, days=days, approve=appr,
                                                                  report_dir=report_dir,
                                                                  poll2=(not suite) if poll2 is None else poll2))
                if sim is None:
                    continue
                sims.append(sim)
                sim["summary"] = _summary(sim)
                check_loop(h, sim)
                if suite and ck == "A" and appr:
                    check_suite_case_a(h, sim)
    if json_out:
        json_out.write_text(json.dumps(sims, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return h.result()


def main(argv: Optional[list[str]] = None) -> int:
    import argparse
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", default="", help="A,B,C — bỏ trống = bản rút gọn của bộ gom (ca A, 8 ngày)")
    ap.add_argument("--days", type=int, default=0)
    ap.add_argument("--silent", action="store_true", help="chạy thêm nhánh không ai trả lời thư duyệt")
    ap.add_argument("--variant", choices=("approve", "silent", "both"), default="",
                    help="approve = người duyệt DUYET mọi đề xuất; silent = không ai trả lời thư")
    ap.add_argument("--no-unit", action="store_true", help="bỏ phép đơn vị (chỉ chạy vòng kín)")
    ap.add_argument("--json-out", default="")
    ap.add_argument("--report-dir", default="")
    a = ap.parse_args(argv)
    tmp = Path(tempfile.mkdtemp(prefix="uac_kpi_unreach_"))
    var = {"approve": (True,), "silent": (False,), "both": (True, False)}.get(a.variant)
    cases = [x.strip() for x in a.cases.split(",") if x.strip()] or None
    res = run(tmp, cases, days=a.days or (DAYS if cases else SUITE_DAYS), silent=a.silent,
              json_out=Path(a.json_out) if a.json_out else None,
              report_dir=Path(a.report_dir) if a.report_dir else None, variants=var, unit=not a.no_unit)
    for f in res.failures:
        print("✗", f)
    print(f"kpi_unreachable {res.passed}/{res.total}")
    return 0 if res.passed == res.total else 1


if __name__ == "__main__":
    sys.exit(main())
