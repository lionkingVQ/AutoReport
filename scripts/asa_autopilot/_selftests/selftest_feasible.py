"""selftest nhóm "feasible" — KPI không khả thi (SPEC v2 mục B · rep_39 §6) ở cấp HÀM, trên Facts dựng tay (nhanh,
offline, sản phẩm giả ZZ, thị trường giả M1/M2). Quỹ đạo nhiều ngày ở selftest_kpi_unreachable.py.

Phủ: quyết định KPI trên sổ (kẹp ≤ 1,3 × KPI control, OWNER mới được nâng, KPI control đổi → hết hiệu lực, hết
tháng/hết hạn) · allocate nhắm KPI người duyệt · đánh giá khả thi theo thị trường (INFEASIBLE, đến hạn xem lại,
loại trừ cổng toàn vẹn, volume sụp, không chi ≥ 3 ngày) · giữ ở sàn + sàn volume + chống đốt tiền · giữ thực thể đối
chứng · S6 mới (max(KPI ô, KPI thị trường), không Brand/UNKNOWN, trần 30% chi ô, ngoại lai được dừng) · S9 bật lại
camp do S6 dừng · đề xuất xem lại KPI hai chiều + mã đúng cú pháp DUYET · cờ thiếu tiêu · báo cáo P1 (không "≤ 100%
kế hoạch (máy tự làm)" khi chi = 0) · chiều siết của khoá policy mới."""
from __future__ import annotations

import copy
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import fakes  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402
from asa_autopilot._selftests.selftest_decide import (AS_OF, GREEN, NOW, W, ls, mk_alloc, mk_bundle,  # noqa: E402
                                                      mk_ctx)

K = M.EntityKind
R = M.RuleId
UTC = timezone.utc
TODAY = NOW.date()


def _act(rule: R, ref: M.EntityRef, fld: M.Field, before: Any, after: Any, *, direction=M.Direction.DOWN,
         cell="M1|GENERIC", evidence: Optional[dict] = None, group: Optional[str] = None) -> M.Action:
    return M.Action(action_id=f"PENDING-{id(ref) % 10000}", product=fakes.FAKE_CODE, rule_id=rule, entity=ref,
                    field=fld, op=M.Op.SET, before=before, after=after, direction=direction, cell=cell,
                    evidence=dict(evidence or {}), group_id=group)


def _exec(aid: str, rule: str, kind: str, cid: str, *, days_ago: float, cell: str = "M1|GENERIC", kid=None, agid=None,
          field="bid", before=1.0, after=0.9, direction="DOWN", evidence: Optional[dict] = None) -> dict:
    return {"action_id": aid, "rule_id": rule, "entity": {"kind": kind, "campaign_id": cid, "adgroup_id": agid,
            "keyword_id": kid}, "field": field, "op": "SET", "before": before, "after": after, "direction": direction,
            "cell": cell, "state": "EXECUTED", "evidence": dict(evidence or {}),
            "executed_at": (NOW - timedelta(days=days_ago)).isoformat()}


# ===================================================================================== config / policy
def _config(h: Harness, fr: fakes.FakeRoot, tmp: Path) -> None:
    from asa_autopilot import config, feasible as FE
    base = fr.load_policy()
    h.check("policy _default có khối feasibility + trần chi ô bị S6 dừng",
            isinstance(base["_default"].get("feasibility"), dict)
            and base["_default"]["structure"]["pause_loser"].get("max_cell_spend_share_28d") == 0.30)
    keys = [k for k in base["_default"]["feasibility"] if not k.startswith("_")]
    h.check("mọi khoá feasibility có luật siết đăng ký tường minh (TIGHTEN_RULES)",
            all(f"feasibility.{k}" in config.TIGHTEN_RULES for k in keys),
            str([k for k in keys if f"feasibility.{k}" not in config.TIGHTEN_RULES]))
    cases = [("nới chống đốt tiền hard_max 3,0 → ConfigError", {"feasibility": {"hard_max_cpi_x_kpi": 3.0}}, True),
             ("siết hard_max 1,8 → được", {"feasibility": {"hard_max_cpi_x_kpi": 1.8}}, False),
             ("tắt feasibility → ConfigError", {"feasibility": {"enabled": False}}, True),
             ("nới mức nâng KPI 1,5 × → ConfigError", {"feasibility": {"kpi_override_max_x": 1.5}}, True),
             ("đổi tham số thống kê z80 → ConfigError (eq)", {"feasibility": {"z80": 1.5}}, True),
             ("nới trần chi ô S6 lên 50% → ConfigError", {"structure": {"pause_loser": {"max_cell_spend_share_28d": 0.5}}},
              True),
             # phản biện B3: khoá làm thị trường INFEASIBLE sớm hơn / nâng sàn / tắt chống đốt tiền = NỚI an toàn tiền
             ("nâng sàn volume (0,6 ×) → ConfigError (sàn riêng khai ở control)",
              {"feasibility": {"volume_floor_x_baseline": 0.6}}, True),
             ("sàn volume 100 × mốc → ConfigError", {"feasibility": {"volume_floor_x_baseline": 100}}, True),
             ("burn_vs_market_cpi_x 1000 (tắt chống đốt tiền) → ConfigError",
              {"feasibility": {"burn_vs_market_cpi_x": 1000}}, True),
             ("burn_vs_market_cpi_x 1,2 (chống đốt tiền nhạy hơn) → được", {"feasibility": {"burn_vs_market_cpi_x": 1.2}},
              False),
             ("min_days 0 → ConfigError", {"feasibility": {"min_days": 0}}, True),
             ("min_days 21 (kết luận khó hơn) → được", {"feasibility": {"min_days": 21}}, False),
             ("min_tighten_steps 0 → ConfigError", {"feasibility": {"min_tighten_steps": 0}}, True),
             ("gap_tol 0 → ConfigError", {"feasibility": {"gap_tol": 0}}, True),
             ("ladder_min_net_volume 50 → ConfigError", {"feasibility": {"ladder_min_net_volume": 50}}, True),
             ("baseline_peak_cap_x 3 (mốc cao hơn) → ConfigError", {"feasibility": {"baseline_peak_cap_x": 3}}, True),
             ("baseline_peak_cap_x 1,2 → được", {"feasibility": {"baseline_peak_cap_x": 1.2}}, False),
             ("khối phản biện (min_days 0, steps 0, gap 0, ladder 50, burn 1000, sàn 100) → ConfigError",
              {"feasibility": {"min_days": 0, "min_tighten_steps": 0, "gap_tol": 0, "ladder_min_net_volume": 50,
                               "burn_vs_market_cpi_x": 1000, "volume_floor_x_baseline": 100}}, True)]
    for label, blk, bad in cases:
        pol = copy.deepcopy(base)
        pol[fakes.FAKE_CODE] = blk
        fr.write_policy(pol)
        try:
            config.load_policy(fakes.FAKE_CODE)
            h.check(label, not bad)
        except M.ConfigError as e:
            h.check(label, bad, str(e)[:200])
    fr.write_policy(base)
    ctl = fakes.sample_control()
    ctl["feasibility"] = {"min_installs_per_day": {"M1": 0}}
    fr.write_control(ctl)
    h.raises("control.feasibility.min_installs_per_day ≤ 0 → ConfigError", M.ConfigError, config.load_control,
             fakes.FAKE_CODE)
    ctl["feasibility"] = {"min_installs_per_day": {"M1": 12.5}}
    fr.write_control(ctl)
    c = config.load_control(fakes.FAKE_CODE)
    b = mk_bundle(fr)
    from dataclasses import replace
    h.check("control ghi đè sàn volume theo thị trường", FE.floor_override(replace(b, control=c), "M1") == 12.5
            and FE.floor_override(replace(b, control=c), "M2") is None)
    fr.write_control(fakes.sample_control())
    pol = copy.deepcopy(base)
    pol["_default"]["feasibility"]["min_days"] = -1
    b2 = replace(b, policy={**pol["_default"], "global": pol["global"]})
    h.raises("feasibility.min_days âm → ConfigError (không đoán)", M.ConfigError, FE.params, b2)


# ===================================================================================== quyết định trên sổ
def _ov(**kw: Any) -> dict:
    base = {"event": "KPI_OVERRIDE", "product": fakes.FAKE_CODE, "market": "M1", "kpi": 2.4, "kpi_control": 2.0,
            "month": "2026-11", "expires_at": "2026-12-01T00:00:00+00:00", "handle": "ZzOwner", "tier": "OWNER",
            "review_id": "AS-ZZ-20261101-901", "option": "A", "direction": "UP", "ts": "2026-11-02T10:00:00+00:00"}
    base.update(kw)
    return base


def _decisions(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import feasible as FE
    d = FE.decisions([_ov()], b, now=NOW, today=TODAY)
    h.check("KPI_OVERRIDE hợp lệ (OWNER) → KPI M1 = 2,40", d["kpi"].get("M1", {}).get("kpi") == 2.4, str(d))
    d = FE.decisions([_ov(kpi=5.0)], b, now=NOW, today=TODAY)
    h.check("KPI_OVERRIDE 5,00 → kẹp ≤ 1,3 × KPI control = 2,60", d["kpi"].get("M1", {}).get("kpi") == 2.6, str(d))
    d = FE.decisions([_ov(handle="ZzLead", tier="LEADER")], b, now=NOW, today=TODAY)
    h.check("LEADER nâng KPI → bỏ (cần OWNER)", "M1" not in d["kpi"] and d["invalid"], str(d))
    d = FE.decisions([_ov(handle="Ai_Do", tier="OWNER")], b, now=NOW, today=TODAY)
    h.check("người duyệt không có trong control → bỏ", "M1" not in d["kpi"] and d["invalid"])
    d = FE.decisions([_ov(kpi_control=1.8)], b, now=NOW, today=TODAY)
    h.check("KPI control đã đổi sau khi duyệt → override hết hiệu lực", "M1" not in d["kpi"] and d["invalid"])
    d = FE.decisions([_ov(month="2026-10", expires_at="2026-11-01T00:00:00+00:00")], b, now=NOW, today=TODAY)
    h.check("override tháng trước → không áp sang tháng này", not d["kpi"])
    d = FE.decisions([_ov(expires_at="2026-11-06T00:00:00+00:00")], b, now=NOW, today=TODAY)
    h.check("override hết hạn → bỏ", not d["kpi"])
    d = FE.decisions([_ov(product="YY")], b, now=NOW, today=TODAY)
    h.check("dòng của sản phẩm khác → bỏ (không mượn)", not d["kpi"])
    d = FE.decisions([_ov(kpi=1.6, handle="ZzLead", tier="LEADER", direction="DOWN")], b, now=NOW, today=TODAY)
    h.check("LEADER siết KPI 1,60 → được", d["kpi"].get("M1", {}).get("kpi") == 1.6, str(d))
    d = FE.decisions([_ov(kpi=0.5, handle="ZzLead", tier="LEADER", direction="DOWN")], b, now=NOW, today=TODAY)
    h.check("siết quá sâu 0,50 → kẹp ≥ (1 − 30%) × KPI control = 1,40", d["kpi"].get("M1", {}).get("kpi") == 1.4,
            str(d))
    dec = [_ov(event="KPI_DECISION", option="B", accept_ipd=7.5, handle="ZzLead", tier="LEADER", kpi=None),
           _ov(event="KPI_DECISION", option="C", budget_new=2500.0, handle="ZzLead", tier="LEADER", market="M2",
               kpi=None),
           _ov(event="KPI_DECISION", option="C", budget_new=2000.0, handle="ZzLead", tier="LEADER", market="M2",
               kpi=None)]
    d = FE.decisions(dec, b, now=NOW, today=TODAY)
    h.check("phương án (b) → chấp nhận volume M1; (c) → ngân sách tháng = mức THẤP nhất đã duyệt",
            d["accept"].get("M1", {}).get("accept_ipd") == 7.5 and d["budget"] == 2000.0 and set(d["decided"]) ==
            {"M1", "M2"}, str(d))
    ev, f = FE.decision_entry({"option": "A", "market": "M1", "month": "2026-11", "kpi_new": 2.4, "kpi_control": 2.0,
                               "tier": "OWNER", "review_id": "R", "proposal_id": "P", "direction": "UP"},
                              handle="ZzOwner", now=NOW, tz="UTC")
    h.check("DUYET (a) → dòng KPI_OVERRIDE hạn 00:00 ngày đầu tháng sau (múi giờ org)",
            ev == "KPI_OVERRIDE" and f["kpi"] == 2.4 and f["expires_at"] == "2026-12-01T00:00:00+00:00", str(f))
    _ev, f = FE.decision_entry({"option": "C", "market": "M1", "month": "2026-11", "budget_new": 1800.0},
                               handle="ZzLead", now=NOW, tz="Asia/Ho_Chi_Minh")
    h.check("hạn hết tháng theo múi giờ org (UTC+7 → 30/11 17:00 UTC)",
            _ev == "KPI_DECISION" and f["expires_at"] == "2026-11-30T17:00:00+00:00" and f["budget_new"] == 1800.0,
            str(f))


def _allocate(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import allocate
    w = W()
    w.camp("C1", "M1", "GENERIC").camp_daily("C1", (30.0, 60.0, 10.0, 500.0))
    w.camp("C2", "M2", "GENERIC").camp_daily("C2", (10.0, 20.0, 10.0, 200.0))
    f = w.facts()
    a0 = allocate.allocate(f, b, M.Memory(), ls(), now=NOW, quality=GREEN)
    a1 = allocate.allocate(f, b, M.Memory(), ls(), now=NOW, quality=GREEN, kpi_override={"M1": 2.6})
    h.check("không override: chế độ CUT (CPI tháng 2,00 > 0,95 × KPI) — nhắm KPI control",
            a0.kpi_target == 2.0 and a0.kpi_regime is None and a0.kpi_by_market.get("M1") == 2.0, str(a0.kpi_by_market))
    h.check("override M1 2,60: KPI hiệu lực = bình quân theo install (10 × 2,6 + 10 × 2,0) / 20 = 2,30",
            abs(a1.kpi_target - 2.3) < 1e-6 and a1.kpi_by_market.get("M1") == 2.6 and a1.kpi_by_market.get("M2") == 2.0,
            f"{a1.kpi_target} {a1.kpi_by_market}")
    h.check("override nâng KPI ô của M1 (λ theo KPI hiệu lực)", a1.cell_kpi.get("M1|GENERIC", 0) >
            a0.cell_kpi.get("M1|GENERIC", 0), f"{a0.cell_kpi} {a1.cell_kpi}")
    from asa_autopilot import diagnose as D
    h.check("trần cứng vẫn theo KPI control (kpi_market) dù có override", D.kpi_market(b, "M1") == 2.0
            and D.kpi_target(a1, b, "M1") == 2.6)


# ===================================================================================== đánh giá khả thi
def _infeasible_world(collapse: bool = False) -> W:
    w = W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    # 15–28 ngày trước: 30 USD / 10 install mỗi ngày (CPI 3,00); 14 ngày gần: CPI 4,00, volume ½
    w.kw("C1", "A1", "K1", "alpha", 1.5, d14=(280, 560, 70, 3000), d7=(140, 280, 30 if collapse else 35, 1500),
         prev=(420, 840, 140, 5000))
    w.camp("C2", "M2", "GENERIC").ag("C2", "A2")
    w.kw("C2", "A2", "K2", "beta", 1.0, d14=(140, 280, 140, 2000))           # CPI 1,00 — khả thi
    return w


def _steps(days_ago: list[float]) -> list[dict]:
    return [_exec(f"AS-ZZ-2026110{i}-01", "R3_REPAIR", "KEYWORD", "C1", kid="K1", agid="A1", days_ago=d)
            for i, d in enumerate(days_ago)]


def _assess(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import feasible as FE
    f = _infeasible_world().facts()
    st = ls(_steps([20, 15]))
    al = mk_alloc()
    fe = FE.assess(f, b, st, al, {"kpi": {}}, now=NOW, today=TODAY)
    m1, m2 = fe["markets"].get("M1", {}), fe["markets"].get("M2", {})
    h.check("M1 CPI 14 ngày 4,00 ≫ KPI 2,00, 2 bước siết, volume ½ mốc → INFEASIBLE", m1.get("state") == "INFEASIBLE",
            str({k: m1.get(k) for k in ("state", "reasons", "tighten_steps", "net_volume_ratio")}))
    h.check("M1 KHÔNG khả thi liên tục 7 ngày → đến hạn xem lại KPI", m1.get("infeasible_streak") == 7
            and m1.get("review_due") is True, str(m1.get("history")))
    h.check("mốc = install/ngày cao nhất khối 7 ngày (10), sàn = 0,5 × mốc (5)",
            abs(float(m1.get("baseline_ipd") or 0) - 10.0) < 1e-6 and abs(float(m1.get("floor_ipd") or 0) - 5.0) < 1e-6,
            str((m1.get("baseline_ipd"), m1.get("floor_ipd"))))
    h.check("M2 CPI 1,00 < KPI → FEASIBLE, không đến hạn", m2.get("state") == "FEASIBLE" and not m2.get("review_due"))
    h.check("M1 volume 7 ngày 5,0/ngày = 50% mốc → chưa 'sụp' (ngưỡng < 50%)", m1.get("collapse") is False)
    fe1 = FE.assess(f, b, ls(_steps([20])), al, {"kpi": {}}, now=NOW, today=TODAY)
    h.check("chỉ 1 bước siết → chưa kết luận INFEASIBLE", fe1["markets"]["M1"]["state"] != "INFEASIBLE",
            fe1["markets"]["M1"]["state"])
    f_bad = _infeasible_world().facts(integrity_ok=False)
    fe2 = FE.assess(f_bad, b, st, al, {"kpi": {}}, now=NOW, today=TODAY)
    h.check("cổng toàn vẹn trượt → không bao giờ INFEASIBLE (hạ AT_RISK, ghi loại trừ), không đến hạn",
            fe2["markets"]["M1"]["state"] == "AT_RISK" and "integrity_gate" in fe2["markets"]["M1"]["excluded"]
            and not fe2["markets"]["M1"]["review_due"])
    fc = FE.assess(_infeasible_world(collapse=True).facts(), b, st, al, {"kpi": {}}, now=NOW, today=TODAY)
    h.check("volume 7 ngày < 50% mốc → cờ volume sụp", fc["markets"]["M1"]["collapse"] is True
            and fc["markets"]["M1"]["collapse_reason"] == "volume")
    wb = _infeasible_world(collapse=True)
    wb.camp("C4", "M2", "BRAND").ag("C4", "A4")
    wb.kw("C4", "A4", "K4", "zzapp", 1.0, d14=(4200, 8400, 4200, 9000))      # M2 300 install/ngày → M1 ≈ 3% sản phẩm
    fs = FE.assess(wb.facts(), b, st, al, {"kpi": {}}, now=NOW, today=TODAY)
    h.check("thị trường quá nhỏ (mốc < 5% Σ mốc sản phẩm) sụp → không cờ P1 (nhiễu), ghi collapse_small",
            fs["markets"]["M1"]["collapse"] is False and fs["markets"]["M1"].get("collapse_small") is True,
            str({k: fs["markets"]["M1"].get(k) for k in ("collapse", "baseline_ipd")}))
    fz = _infeasible_world().facts()
    df = fz.daily
    m = (df["date"] > AS_OF - timedelta(days=3)) & (df["market"] == "M1")
    df.loc[m, "spend"] = 0.0
    df.loc[m, "installs"] = 0.0
    fe3 = FE.assess(fz, b, st, al, {"kpi": {}}, now=NOW, today=TODAY)
    h.check("thị trường không chi 3 ngày liên tục → volume sụp (không chi)", fe3["markets"]["M1"]["collapse"] is True
            and fe3["markets"]["M1"]["zero_spend_days"] >= 3, str(fe3["markets"]["M1"].get("zero_spend_days")))
    fo = FE.assess(f, b, st, mk_alloc(kpi_by_market={"M1": 2.6, "M2": 2.0}), {"kpi": {"M1": {"kpi": 2.6}}}, now=NOW,
                   today=TODAY)
    h.check("đánh giá dùng KPI người duyệt (2,60) và ghi nguồn override", fo["markets"]["M1"]["kpi"] == 2.6
            and fo["markets"]["M1"]["kpi_source"] == "override")
    json.dumps(FE.public(fe), allow_nan=False)
    h.check("kết quả đánh giá JSON được (không inf/NaN, bỏ đối tượng đường cong)", "_curve" not in
            FE.public(fe)["markets"]["M1"])
    # đề xuất xem lại KPI
    revs = FE.reviews(fe, {"decided": {}}, [], b, al, now=NOW, today=TODAY)
    up = next((r for r in revs if r["market"] == "M1"), None)
    h.check("đề xuất NÂNG KPI M1: có (a) và (b); (a) ≤ min(+30%, 1,3 × control)", up is not None and up["direction"] ==
            "UP" and {"A", "B"} <= {p["option"] for p in up["proposals"]}
            and all(p.get("kpi_new") is None or 2.0 < p["kpi_new"] <= 2.6 + 1e-9 for p in up["proposals"]), str(up))
    from asa_autopilot.core import commands as C
    pids = [p["proposal_id"] for p in (up or {}).get("proposals", [])]
    ok_ids = [c for pid in pids for c in C.parse_commands(f"DUYET {pid} ABCDEFGHJK") if c.verb == "DUYET"]
    h.check("mã phương án đúng cú pháp DUYET <mã> <mã HMAC> (lệnh thư phân tích được)", pids and len(ok_ids) == len(pids),
            str(pids))
    from autopilot_core import networks as NET
    h.check("mã phương án thuộc ASA (không lẫn sang UAC)", all(NET.action_network(p) == "ASA" for p in pids))
    h.check("scope mỗi phương án mang loại KPI_REVIEW + thị trường + tháng + hạn",
            all(p["scope"].get("kind") == "KPI_REVIEW" and p["scope"].get("market") == "M1"
                and p["scope"].get("month") == "2026-11" and p["scope"].get("expires_at") for p in up["proposals"]))
    h.check("thị trường đã có quyết định trong tháng → không đề xuất lại",
            not FE.reviews(fe, {"decided": {"M1": {}}}, [], b, al, now=NOW, today=TODAY))
    sent = [{"event": "NOTIFIED", "product": fakes.FAKE_CODE, "ts": (NOW - timedelta(days=2)).isoformat(),
             "scope": {"kind": "KPI_REVIEW", "market": "M1"}}]
    h.check("đã gửi trong 7 ngày → không gửi lại mỗi ngày", not FE.reviews(fe, {"decided": {}}, sent, b, al, now=NOW,
                                                                         today=TODAY))
    # chiều SIẾT
    w = W()
    w.camp("C3", "M1", "GENERIC").camp_daily("C3", (20.0, 40.0, 20.0, 400.0))
    fd = FE.assess(w.facts(), b, ls(), al, {"kpi": {}}, now=NOW, today=TODAY)
    revd = FE.reviews(fd, {"decided": {}}, [], b, mk_alloc(projection_month=2950.0), now=NOW, today=TODAY)
    dn = next((r for r in revd if r["market"] == "M1"), None)
    h.check("CPI 1,00 thấp xa KPI 2,00 suốt 28 ngày + chi đủ kế hoạch → đề xuất SIẾT KPI (bậc LEADER, ≥ 70% KPI)",
            dn is not None and dn["direction"] == "DOWN" and dn["proposals"][0]["tier"] == "LEADER"
            and 1.4 - 1e-9 <= dn["proposals"][0]["kpi_new"] < 2.0, str(dn))
    h.check("chi chưa đủ kế hoạch (dự phóng 50%) → không đề xuất siết",
            not FE.reviews(fd, {"decided": {}}, [], b, mk_alloc(projection_month=1500.0), now=NOW, today=TODAY))
    _blocked(h, b)
    _baseline(h, b)


def _blocked(h: Harness, b: M.Bundle) -> None:
    """Phản biện B1: lệnh giữ ở sàn không tự hết hiệu lực khi chưa ai quyết (bước siết tụt vì máy đang giữ)."""
    from asa_autopilot import feasible as FE
    f = _infeasible_world().facts()
    al = mk_alloc()
    rid = f"AS-{fakes.FAKE_CODE}-20261103-901"

    def note(days: float, **sc: Any) -> dict:
        return {"event": "NOTIFIED", "product": fakes.FAKE_CODE, "ts": (NOW - timedelta(days=days)).isoformat(),
                "proposal_id": rid + "1",
                "scope": {"kind": "KPI_REVIEW", "market": "M1", "direction": "UP", "review_id": rid, **sc}}
    d0 = FE.decisions([], b, now=NOW, today=TODAY)
    fe0 = FE.assess(f, b, ls(_steps([20])), al, d0, now=NOW, today=TODAY)
    h.check("B1 tiền đề: 1 bước siết, không đề xuất nào đang chờ → chưa INFEASIBLE",
            fe0["markets"]["M1"]["state"] != "INFEASIBLE", fe0["markets"]["M1"]["state"])
    d1 = FE.decisions([note(4)], b, now=NOW, today=TODAY)
    h.check("B1 đề xuất NÂNG KPI M1 đã gửi 4 ngày, chưa quyết → pending M1", d1.get("pending", {}).get("M1", {})
            .get("review_id") == rid, str(d1.get("pending")))
    fe1 = FE.assess(f, b, ls(_steps([20])), al, d1, now=NOW, today=TODAY)
    m1 = fe1["markets"]["M1"]
    h.check("B1 đang chờ người xem lại KPI → bước siết coi như bị chặn → vẫn INFEASIBLE dù chỉ còn 1 bước",
            m1["state"] == "INFEASIBLE" and m1.get("blocked") is True,
            str({k: m1.get(k) for k in ("state", "reasons", "blocked")}))
    fe1b = FE.assess(f, b, ls([]), al, d1, now=NOW, today=TODAY)
    h.check("B1 … kể cả khi số bước siết trong cửa sổ đã về 0 (máy giữ lâu)",
            fe1b["markets"]["M1"]["state"] == "INFEASIBLE", fe1b["markets"]["M1"]["state"])
    w = W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "alpha", 1.5, d14=(140, 280, 140, 3000), prev=(140, 280, 140, 3000))   # CPI 1,00 < KPI
    fe1c = FE.assess(w.facts(), b, ls([]), al, d1, now=NOW, today=TODAY)
    h.check("B1 đang chờ nhưng CPI đã về dưới KPI → KHÔNG INFEASIBLE (bị chặn chỉ thay điều kiện bước siết)",
            fe1c["markets"]["M1"]["state"] != "INFEASIBLE", fe1c["markets"]["M1"]["state"])
    ov = _ov(review_id=rid, ts=(NOW - timedelta(days=1)).isoformat())
    d2 = FE.decisions([note(4), ov], b, now=NOW, today=TODAY)
    h.check("B1 người đã quyết lần xem lại đó (KPI_OVERRIDE) → hết pending", "M1" not in d2.get("pending", {}),
            str(d2.get("pending")))
    h.check("B1 thông báo quá cũ (> 2 × nhắc lại + hạn = 21 ngày) → hết pending",
            "M1" not in FE.decisions([note(25)], b, now=NOW, today=TODAY).get("pending", {}))
    h.check("B1 đề xuất SIẾT KPI (DOWN) không phải lệnh giữ → không pending",
            "M1" not in FE.decisions([note(2, direction="DOWN")], b, now=NOW, today=TODAY).get("pending", {}))
    h.check("B1 sản phẩm khác → không pending",
            "M1" not in FE.decisions([dict(note(2), product="YY")], b, now=NOW, today=TODAY).get("pending", {}))
    k1 = M.EntityRef(K.KEYWORD, "C1", "A1", "K1", "alpha", "EXACT")
    sk: list = []
    out = FE.hold_and_floor([_act(R.R3_REPAIR, k1, M.Field.BID, 1.5, 1.35, evidence={"cpi14": 4.0})], fe1b, f, b,
                            M.Memory(), sk)
    h.check("B1 đang chờ người xem lại KPI → R3 (không đốt tiền) bị GIỮ, không siết lại", not out
            and k1.key() in fe1b["markets"]["M1"].get("held", []), str(sk))


def _baseline(h: Harness, b: M.Bundle) -> None:
    """Phản biện B4: mốc volume không bị một tuần đỉnh đẩy lên trong 8 tuần; đà sụp vẫn không kéo mốc xuống."""
    from asa_autopilot import feasible as FE
    end = AS_OF
    promo = sorted((end - timedelta(days=i), 30.0, 30.0 if 28 <= i <= 34 else 10.0) for i in range(56))
    raw = FE.baseline_ipd(promo, end, 56)
    cap = FE.baseline_ipd(promo, end, 56, 1.5)
    h.check("B4 một tuần khuyến mãi 30/ngày (5 tuần trước), thường 10/ngày: mốc thô 30 → mốc kẹp 15 (sàn 7,5 < 10)",
            abs(raw - 30.0) < 1e-6 and abs(cap - 15.0) < 1e-6, str((raw, cap)))
    sag = sorted((end - timedelta(days=i), 30.0, 3.0 if i < 21 else 10.0) for i in range(56))
    h.check("B4 sụp 3 tuần gần nhất (3/ngày) sau 5 tuần 10/ngày → mốc vẫn 10 (không trôi theo đà sụp)",
            abs(FE.baseline_ipd(sag, end, 56, 1.5) - 10.0) < 1e-6, str(FE.baseline_ipd(sag, end, 56, 1.5)))
    P = FE.params(b)
    h.check("B4 policy mặc định có baseline_peak_cap_x = 1,5", float(P.get("baseline_peak_cap_x") or 0) == 1.5)
    w = W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "alpha", 1.5, d14=(70, 140, 14, 1000))
    f = w.facts()
    k1 = M.EntityRef(K.KEYWORD, "C1", "A1", "K1", "alpha", "EXACT")
    fe = {"enabled": True, "params": {"hard_max_cpi_x_kpi": 2.0},
          "markets": {"M1": {"market": "M1", "kpi": 3.0, "state": "AT_RISK", "ipd7": 10.0, "floor_ipd": 0.5 * cap,
                             "cpi14": 5.0, "cpi14_lo80": 4.5, "pending_removed_ipd": 0.0}}}
    out = FE.hold_and_floor([_act(R.R3_REPAIR, k1, M.Field.BID, 1.5, 1.35, evidence={"cpi14": 5.0})], fe, f, b,
                            M.Memory(), [])
    h.check("B4 R3 bớt rất ít volume ở thị trường 10/ngày, sàn mới 7,5 → được chạy", len(out) == 1, str(fe))


# ===================================================================================== giữ ở sàn / sàn volume
def _hold(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import feasible as FE
    w = W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "alpha", 1.5, d14=(49, 98, 14, 1000))
    w.kw("C1", "A1", "K2", "beta", 1.5, d14=(126, 252, 14, 1000))
    w.kw("C1", "A1", "K3", "gamma", 1.2, d14=(28, 56, 0, 500))
    f = w.facts()
    k = {x: M.EntityRef(K.KEYWORD, "C1", "A1", x, t, "EXACT") for x, t in (("K1", "alpha"), ("K2", "beta"),
                                                                           ("K3", "gamma"))}

    def feas(state: str, ipd7: float, floor: float, cpi14: float = 3.0) -> dict:
        return {"enabled": True, "params": {"hard_max_cpi_x_kpi": 2.0},
                "markets": {"M1": {"market": "M1", "kpi": 2.0, "state": state, "ipd7": ipd7, "floor_ipd": floor,
                                   "cpi14": cpi14, "cpi14_lo80": cpi14 * 0.9, "pending_removed_ipd": 0.0}}}
    acts = [_act(R.R3_REPAIR, k["K1"], M.Field.BID, 1.5, 1.35, evidence={"cpi14": 3.5}),
            _act(R.R3_REPAIR, k["K2"], M.Field.BID, 1.5, 1.27, evidence={"cpi14": 9.0}),
            _act(R.R1_BRAKE, k["K3"], M.Field.STATUS, "ENABLED", "PAUSED"),
            _act(R.R7_PACING, M.EntityRef(K.CAMPAIGN, "C1"), M.Field.DAILY_BUDGET, 100.0, 80.0,
                 evidence={"excess": 120.0}),
            _act(R.S6_PAUSE_LOSER, M.EntityRef(K.CAMPAIGN, "C9"), M.Field.STATUS, "ENABLED", "PAUSED",
                 evidence={"experiment_id": "AS-ZZ-20261101-03"})]
    fe = feas("INFEASIBLE", 2.0, 1.0)
    sk: list = []
    out = FE.hold_and_floor(list(acts), fe, f, b, M.Memory(), sk)
    keys = {(a.rule_id, a.entity.key()) for a in out}
    h.check("KPI không khả thi → R3 thường bị GIỮ (không siết thêm)", (R.R3_REPAIR, k["K1"].key()) not in keys
            and k["K1"].key() in fe["markets"]["M1"].get("held", []), str(sk))
    h.check("… trừ thực thể đốt tiền: CPI 9,00 > 2 × KPI và > 1,5 × CPI thị trường → vẫn siết (ghi evidence)",
            (R.R3_REPAIR, k["K2"].key()) in keys and next(a for a in out if a.entity.key() == k["K2"].key())
            .evidence.get("feasibility", {}).get("verdict") == "HOLD_BURN")
    h.check("phanh 0 install (R1), R7 vượt trần ngân sách, thử nghiệm A8 thua → không bị giữ",
            (R.R1_BRAKE, k["K3"].key()) in keys and (R.R7_PACING, "C:C1") in keys and (R.S6_PAUSE_LOSER, "C:C9") in keys)
    fe = feas("INFEASIBLE", 2.0, 1.0, cpi14=7.0)
    out = FE.hold_and_floor(list(acts[:2]), fe, f, b, M.Memory(), [])
    h.check("CPI 9,00 nhưng thị trường CPI 7,00 (không ngoại lai) → KHÔNG coi là đốt tiền, vẫn giữ",
            not any(a.rule_id == R.R3_REPAIR for a in out))
    # sàn volume (thị trường khả thi)
    s6 = _act(R.S6_PAUSE_LOSER, M.EntityRef(K.CAMPAIGN, "C1"), M.Field.STATUS, "ENABLED", "PAUSED",
              evidence={"anti_burn": False, "cpi28": 3.5})
    fe = feas("FEASIBLE", 2.2, 1.5)
    sk = []
    out = FE.hold_and_floor([s6], fe, f, b, M.Memory(), sk)
    h.check("dừng camp đưa install/ngày dự phóng dưới sàn, CPI ≤ trần chống đốt tiền → không tự chạy (MANUAL)",
            not out and fe["markets"]["M1"].get("floor_blocked") and "sàn" in sk[0]["reason_vi"], str(sk))
    s6b = _act(R.S6_PAUSE_LOSER, M.EntityRef(K.CAMPAIGN, "C1"), M.Field.STATUS, "ENABLED", "PAUSED",
               evidence={"anti_burn": True, "cpi28": 30.0})
    fe = feas("FEASIBLE", 2.2, 1.5)
    out = FE.hold_and_floor([s6b], fe, f, b, M.Memory(), [])
    h.check("… camp đốt tiền dưới sàn → vẫn dừng + ghi verdict ALLOW_T1 + cảnh báo P1",
            len(out) == 1 and out[0].evidence["feasibility"]["verdict"] == "ALLOW_T1"
            and any(x["kind"] == "CHONG_DOT_TIEN" for x in FE.alerts(fe, today=TODAY)))
    fe = feas("FEASIBLE", 50.0, 10.0)
    out = FE.hold_and_floor([s6], fe, f, b, M.Memory(), [])
    h.check("dự phóng vẫn trên sàn → lệnh chạy bình thường", len(out) == 1 and "feasibility" not in out[0].evidence)
    fe = feas("FEASIBLE", 3.0, 1.0)
    fe["markets"]["M1"]["pending_removed_ipd"] = 1.5
    out = FE.hold_and_floor([s6], fe, f, b, M.Memory(), [])
    h.check("lệnh siết đã áp mà dữ liệu chưa phản ánh được trừ trước khi so sàn", not out)
    fe = {"enabled": False, "markets": {}}
    h.check("tắt / lỗi đánh giá → không chặn lệnh giảm nào", len(FE.hold_and_floor(list(acts), fe, f, b, M.Memory(),
                                                                                     [])) == len(acts))
    # ---- phản biện B2: S4 tắt Search Match + S3 dừng bản Broad cũng là lệnh SIẾT (giữ / sàn)
    ag = M.EntityRef(K.ADGROUP, "C1", "A1")

    def s4(sp: float, ins: float) -> M.Action:
        return _act(R.S4_SEARCH_MATCH, ag, M.Field.SEARCH_MATCH, True, False,
                    evidence={"auto_spend28": sp, "auto_installs28": ins, "kpi_cell": 2.0})
    fe = feas("INFEASIBLE", 2.0, 1.0)
    sk = []
    out = FE.hold_and_floor([s4(35.0, 10.0)], fe, f, b, M.Memory(), sk)
    h.check("B2 thị trường INFEASIBLE: S4 tắt Search Match (CPI AUTO 3,50 ≤ trần đốt tiền) → GIỮ",
            not out and ag.key() in fe["markets"]["M1"].get("held", []), str(sk))
    fe = feas("INFEASIBLE", 2.0, 1.0)
    out = FE.hold_and_floor([s4(40.0, 0.0)], fe, f, b, M.Memory(), [])
    h.check("B2 … Search Match chi mà 0 install → đốt tiền, vẫn tắt", len(out) == 1
            and out[0].evidence.get("feasibility", {}).get("verdict") == "HOLD_BURN")
    fe = feas("FEASIBLE", 2.2, 2.0)
    sk = []
    out = FE.hold_and_floor([s4(35.0, 10.0)], fe, f, b, M.Memory(), sk)
    h.check("B2 S4 đưa dự phóng (2,2 − 10/28 = 1,84) dưới sàn 2,0 → MANUAL",
            not out and ag.key() in fe["markets"]["M1"].get("floor_blocked", []), str(sk))
    fe = feas("FEASIBLE", 2.2, 1.5)
    h.check("B2 S4 dự phóng vẫn trên sàn → chạy",
            len(FE.hold_and_floor([s4(35.0, 10.0)], fe, f, b, M.Memory(), [])) == 1)
    s4up = _act(R.S4_SEARCH_MATCH, ag, M.Field.SEARCH_MATCH, False, True, direction=M.Direction.UP)
    fe = feas("INFEASIBLE", 2.0, 1.0)
    h.check("B2 S4 BẬT Search Match (chiều tăng) → không phải lệnh siết, không bị giữ",
            len(FE.hold_and_floor([s4up], fe, f, b, M.Memory(), [])) == 1)

    def s3_pack(gid: str, rule: R = R.S3_MATCH_TYPE) -> list:
        cr = M.Action(action_id="PENDING-S3C", product=fakes.FAKE_CODE, rule_id=rule,
                      entity=M.EntityRef(K.KEYWORD, "C1", "A1", None, "alpha", "EXACT"), field=M.Field.EXISTENCE,
                      op=M.Op.CREATE, before=None, after=None, direction=M.Direction.NONE, cell="M1|GENERIC",
                      evidence={"offterm_share": 0.6, "cpi28": 3.5}, group_id=gid, group_seq=0,
                      create_payload={"text": "alpha", "matchType": "EXACT"})
        pz = _act(rule, M.EntityRef(K.KEYWORD, "C1", "A1", "K1", "alpha", "BROAD"), M.Field.STATUS,
                  "ENABLED", "PAUSED", evidence={"offterm_share": 0.6, "cpi28": 3.5}, group=gid)
        pz.group_seq = 1
        return [cr, pz]
    fe = feas("INFEASIBLE", 2.0, 1.0)
    sk = []
    out = FE.hold_and_floor(s3_pack("S3-M1-x-01"), fe, f, b, M.Memory(), sk)
    h.check("B2 thị trường INFEASIBLE: gói S3 (tạo Exact + dừng Broad, CPI 3,50 không đốt tiền) → bỏ CẢ gói",
            not out and any("bỏ cả gói" in x["reason_vi"] for x in sk), str(sk))
    fe = feas("FEASIBLE", 1.2, 1.0)
    out = FE.hold_and_floor(s3_pack("S3-M1-x-02"), fe, f, b, M.Memory(), [])
    h.check("B2 gói S3 đưa dự phóng (1,2 − 1/ngày × 60% lệch term = 0,6) dưới sàn 1,0 → bỏ CẢ gói (MANUAL)",
            not out and bool(fe["markets"]["M1"].get("floor_blocked")), str(fe["markets"]["M1"]))
    fe = feas("FEASIBLE", 50.0, 10.0)
    out = FE.hold_and_floor(s3_pack("S3-M1-x-03"), fe, f, b, M.Memory(), [])
    h.check("B2 gói S3 ở thị trường khả thi, trên sàn → giữ nguyên cả gói", len(out) == 2)
    fe = feas("INFEASIBLE", 2.0, 1.0)
    h.check("B2 gói khác (S1 hái từ khoá) không phải siết → không bị giữ",
            len(FE.hold_and_floor(s3_pack("S1-M1-x-04", R.S1_HARVEST), fe, f, b, M.Memory(), [])) == 2)
    # pending_removed: bước siết hôm qua chưa có trong dữ liệu (trễ 2 ngày)
    st = ls([_exec("AS-ZZ-20261106-01", "R3_REPAIR", "KEYWORD", "C1", kid="K1", agid="A1", days_ago=1, before=1.5,
                   after=1.0)])
    pend = FE.pending_removed(st, f, b, None, AS_OF)
    h.check("pending: hạ bid K1 1,50 → 1,00 hôm qua ≈ 1/3 volume K1 (1/ngày) × 100% chưa phản ánh",
            abs(pend.get("M1", 0.0) - 1.0 / 3.0) < 0.02, str(pend))


def _control(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import feasible as FE
    w = W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "alpha", 1.5, d14=(30, 60, 10, 1000))
    w.kw("C1", "A1", "K2", "beta", 1.5, d14=(60, 120, 20, 1000))
    w.camp("C2", "M2", "GENERIC").ag("C2", "A2")
    w.kw("C2", "A2", "K5", "solo", 1.0, d14=(30, 60, 10, 1000))
    f = w.facts()
    r1 = M.EntityRef(K.KEYWORD, "C1", "A1", "K1", "alpha", "EXACT")
    r2 = M.EntityRef(K.KEYWORD, "C1", "A1", "K2", "beta", "EXACT")
    r5 = M.EntityRef(K.KEYWORD, "C2", "A2", "K5", "solo", "EXACT")
    acts = [_act(R.R3_REPAIR, r1, M.Field.BID, 1.5, 1.35), _act(R.R6_SQUEEZE, r2, M.Field.BID, 1.5, 1.42),
            _act(R.R3_REPAIR, r5, M.Field.BID, 1.0, 0.9, cell="M2|GENERIC")]
    sk: list = []
    out = FE.keep_control(list(acts), f, ls(), b, now=NOW, skipped=sk)
    h.check("ô có 2 từ khoá, hôm nay đổi CẢ HAI → bỏ lệnh trên từ khoá chi ít hơn (K1) làm đối chứng",
            [a.entity.key() for a in out if a.cell == "M1|GENERIC"] == [r2.key()] and "ĐỐI CHỨNG" in sk[0]["reason_vi"],
            str([a.entity.key() for a in out]))
    h.check("ô chỉ có 1 thực thể → không giữ (không có gì để đối chứng)", any(a.entity.key() == r5.key() for a in out))
    out = FE.keep_control([acts[0], _act(R.R1_BRAKE, r2, M.Field.STATUS, "ENABLED", "PAUSED")], f, ls(), b, now=NOW,
                          skipped=[])
    h.check("phanh an toàn không tính là 'đổi' và không bao giờ bị bỏ", len(out) == 2)
    st = ls([_exec("AS-ZZ-20261101-01", "R3_REPAIR", "KEYWORD", "C1", kid="K2", agid="A1", days_ago=5)])
    out = FE.keep_control([acts[0]], f, st, b, now=NOW, skipped=[])
    h.check("K2 đang trong cửa sổ theo dõi → K1 là đối chứng duy nhất còn lại → không đổi K1", not out)


# ===================================================================================== S6 / S9
def _s6_world() -> W:
    w = W()
    w.camp("C1", "M1", "GENERIC").camp_daily("C1", (10.0, 20.0, 3.0, 300.0))     # CPI 3,33 — 71% chi ô
    w.camp("C2", "M1", "GENERIC").camp_daily("C2", (4.0, 8.0, 1.0, 100.0))       # CPI 4,00 — 29% chi ô
    w.camp("C5", "M1", "BRAND").camp_daily("C5", (10.0, 20.0, 1.0, 100.0))       # Brand CPI 10
    w.camp("C6", "M2", "COMPETITOR").camp_daily("C6", (20.0, 40.0, 0.5, 300.0))  # CPI 40 — ngoại lai
    w.camp("C7", "M2", "GENERIC").camp_daily("C7", (10.0, 20.0, 5.0, 300.0))     # CPI 2,00 — KPI ô thấp 0,8
    w.camp("C8", "M2", "UNKNOWN").camp_daily("C8", (10.0, 20.0, 1.0, 100.0))     # chưa phân loại CPI 10
    return w


def _s6(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import structure
    al = mk_alloc(cell_kpi={"M1|GENERIC": 2.0, "M1|BRAND": 1.0, "M2|COMPETITOR": 2.0, "M2|GENERIC": 0.8},
                  experiment_cap=0.0)
    sk: list = []
    acts = structure.plan_structure(_s6_world().facts(), al, GREEN, [], ls(), M.Memory(), b, mk_ctx(), skipped=sk)
    s6 = {a.entity.key() for a in acts if a.rule_id == R.S6_PAUSE_LOSER}
    h.check("S6 không dừng camp Brand dù CPI 10 (E3)", "C:C5" not in s6 and any(
        s["entity_key"] == "C:C5" and "Brand" in s["reason_vi"] for s in sk), str(s6))
    h.check("S6 không dừng camp chưa phân loại (UNKNOWN — máy không đụng)", "C:C8" not in s6)
    h.check("S6 ngưỡng = 1,5 × max(KPI ô 0,8, KPI thị trường 2,0): CPI 2,00 → không dừng", "C:C7" not in s6)
    h.check("S6 trần 30% chi ô: camp 71% chi ô (không đốt tiền) → giữ; camp 29% → dừng",
            "C:C1" not in s6 and "C:C2" in s6 and any(s["entity_key"] == "C:C1" and "trần" in s["reason_vi"] for s in sk),
            str([s for s in sk if s["rule_id"] == "S6_PAUSE_LOSER"]))
    h.check("S6 camp ngoại lai CPI 40 (> 2 × KPI và > 1,5 × CPI thị trường) → dừng dù chiếm 100% chi ô",
            "C:C6" in s6 and next(a for a in acts if a.entity.key() == "C:C6").evidence.get("anti_burn") is True)
    led = ls([_exec("AS-ZZ-20261101-01", "S6_PAUSE_LOSER", "CAMPAIGN", "C3", days_ago=20, field="status",
                    before="ENABLED", after="PAUSED")])
    w = _s6_world()
    w.camp("C3", "M1", "GENERIC", status="PAUSED").camp_daily("C3", (3.0, 6.0, 0.5, 50.0))
    acts = structure.plan_structure(w.facts(), al, GREEN, [], ls(), M.Memory(), b, mk_ctx(), skipped=[])
    h.check("S6 (đối chứng): chưa camp nào bị dừng trong 28 ngày → C2 (≈ 24% chi ô) dừng được",
            "C:C2" in {a.entity.key() for a in acts if a.rule_id == R.S6_PAUSE_LOSER})
    acts = structure.plan_structure(w.facts(), al, GREEN, [], led, M.Memory(), b, mk_ctx(), skipped=[])
    s6 = {a.entity.key() for a in acts if a.rule_id == R.S6_PAUSE_LOSER}
    h.check("S6 cộng dồn chi 28 ngày của camp S6 đã dừng (C3) vào trần ô: 24% + 18% > 30% → C2 giữ", "C:C2" not in s6,
            str(s6))


def _s9(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import structure
    w = W()
    w.camp("C1", "M1", "GENERIC", status="PAUSED").camp_daily("C1", (0.0, 0.0, 0.0, 0.0))
    w.camp("C2", "M1", "GENERIC", status="PAUSED").camp_daily("C2", (0.0, 0.0, 0.0, 0.0))
    w.camp("C3", "M1", "GENERIC", status="PAUSED").camp_daily("C3", (0.0, 0.0, 0.0, 0.0))
    w.camp("C4", "M1", "GENERIC", status="PAUSED").camp_daily("C4", (0.0, 0.0, 0.0, 0.0))
    w.camp("C9", "M1", "GENERIC").camp_daily("C9", (5.0, 10.0, 2.0, 100.0))
    led_rows = [_exec("AS-ZZ-20261020-01", "S6_PAUSE_LOSER", "CAMPAIGN", "C1", days_ago=15, field="status",
                      before="ENABLED", after="PAUSED"),
                _exec("AS-ZZ-20261025-01", "S6_PAUSE_LOSER", "CAMPAIGN", "C2", days_ago=10, field="status",
                      before="ENABLED", after="PAUSED"),
                _exec("AS-ZZ-20261001-01", "S6_PAUSE_LOSER", "CAMPAIGN", "C3", days_ago=40, field="status",
                      before="ENABLED", after="PAUSED"),
                _exec("AS-ZZ-20261018-01", "S9_REENABLE", "CAMPAIGN", "C3", days_ago=20, field="status",
                      before="PAUSED", after="ENABLED", direction="UP"),
                _exec("AS-ZZ-20261019-01", "S6_PAUSE_LOSER", "CAMPAIGN", "C4", days_ago=18, field="status",
                      before="ENABLED", after="PAUSED", evidence={"experiment_id": "AS-ZZ-20261001-09"})]
    al = mk_alloc(experiment_cap=3000.0)
    acts = structure.plan_structure(w.facts(), al, GREEN, [], ls(led_rows), M.Memory(), b, mk_ctx(), skipped=[])
    s9 = {a.entity.key(): a for a in acts if a.rule_id == R.S9_REENABLE}
    a1 = s9.get("C:C1")
    h.check("S9 bật lại camp do S6 dừng 15 ngày trước (một lần, như thứ mới)", a1 is not None and a1.after == "ENABLED"
            and a1.direction == M.Direction.UP and a1.is_experiment and a1.experiment_cost_cap == 10.0
            and a1.parent_action_id == "AS-ZZ-20261020-01", str(a1 and (a1.after, a1.experiment_cost_cap)))
    h.check("S9 không bật camp mới dừng 10 ngày (< reenable_after_days)", "C:C2" not in s9)
    h.check("S9 không bật lần hai camp đã từng bật lại", "C:C3" not in s9)
    h.check("S9 không bật camp thử nghiệm A8 đã thua", "C:C4" not in s9)
    sk: list = []
    acts = structure.plan_structure(w.facts(), mk_alloc(experiment_cap=3000.0, regime=M.Regime.CUT), GREEN, [],
                                    ls(led_rows), M.Memory(), b, mk_ctx(), skipped=sk)
    h.check("chế độ CUT → không bật lại (chỉ giảm), ghi lý do", not any(a.rule_id == R.S9_REENABLE for a in acts)
            and any(s["entity_key"] == "C:C1" and s["rule_id"] == "S9_REENABLE" for s in sk))
    # camp vừa bật lại vẫn thua → S6 dừng lại (chấm trên số TỪ lúc bật)
    w2 = W()
    w2.camp("C1", "M1", "GENERIC").camp_daily("C1", (8.0, 16.0, 2.0, 100.0))     # 3 ngày: chi 24 ≥ 5 × 2, CPI 4 > 3
    w2.camp("C7", "M1", "GENERIC").camp_daily("C7", (80.0, 160.0, 40.0, 900.0))
    led2 = ls([_exec("AS-ZZ-20261104-01", "S9_REENABLE", "CAMPAIGN", "C1", days_ago=3, field="status",
                     before="PAUSED", after="ENABLED", direction="UP")])
    acts = structure.plan_structure(w2.facts(), mk_alloc(experiment_cap=0.0), GREEN, [], led2, M.Memory(), b, mk_ctx(),
                                    skipped=[])
    a = next((x for x in acts if x.rule_id == R.S6_PAUSE_LOSER and x.entity.key() == "C:C1"), None)
    h.check("camp S9 vừa bật lại vẫn thua (chi ≥ 5 × KPI, CPI > 1,5 × KPI từ lúc bật) → S6 dừng lại",
            a is not None and "bật lại" in a.reason_vi, str(a and a.reason_vi))


# ===================================================================================== thiếu tiêu + báo cáo
def _underdelivery(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import feasible as FE
    w = W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "alpha", 1.0, d14=(210, 420, 98, 3000), prev=(70, 140, 70, 1000))
    f = w.facts()
    P = FE.params(b)
    res = FE.underdelivery_product(FE._market_series(f), b, mk_alloc(), AS_OF, P, {})
    h.check("chi 15 USD/ngày so với kế hoạch 100 USD/ngày suốt 28 ngày + CPI biên cận dưới ≥ KPI → cờ THIẾU TIÊU",
            bool(res) and res.get("flag") is True and res.get("pace_streak_days", 0) >= 10, str(res))
    al = FE.alerts({"enabled": True, "markets": {}, "underdelivery": res, "params": {"hard_max_cpi_x_kpi": 2.0}},
                   today=TODAY)
    h.check("thiếu tiêu → cảnh báo P1 THIEU_TIEU (đề xuất nâng KPI hoặc giảm ngân sách)",
            any(a["kind"] == "THIEU_TIEU" and a["priority"] == "P1" for a in al))
    h.check("CPI tháng > KPI (ca KPI bất khả thi) → không xét thiếu tiêu",
            FE.underdelivery_product(FE._market_series(f), b, mk_alloc(cpi_mtd=2.5), AS_OF, P, {}) is None)
    # phản biện v2: hệ số giá trị LTV/CAC đang CẮT (K 0,14) → nhịp tính trên kế hoạch × K, chi 15/ngày ≈ đủ → KHÔNG cờ
    al_k = mk_alloc()
    al_k.value_factor = 0.14
    rk = FE.underdelivery_product(FE._market_series(f), b, al_k, AS_OF, P, {})
    h.check("K < 1 (máy cắt chi vì LTV/CAC) → nhịp theo kế hoạch × K, không tự coi là thiếu tiêu",
            bool(rk) and not rk.get("flag") and abs(float(rk.get("plan_daily_spend") or 0)
                                                    - float(res.get("plan_daily_spend") or 0) * 0.14) < 1e-6, str(rk))


def _summary(**kw: Any) -> dict:
    s = {"product": fakes.FAKE_CODE, "name": "ZZ", "today": "2026-11-07", "as_of": "2026-11-05", "mode": "LIVE",
         "kpi_cpi": 2.0, "budget_month": 3000.0,
         "alloc": {"projection_pct": 0.35, "auto_ceiling_pct": 1.0, "allowed_ceiling_pct": 1.0, "hard_ceiling_pct": 1.5,
                   "regime": "CUT", "projection_month": 1050.0, "notes": []},
         "cards": {"last_day": {"label": "2026-11-05", "spend": 0.0, "installs": 0, "cpi": None},
                   "d7": {"label": "x", "spend": 0.0, "installs": 0, "cpi": None},
                   "mtd": {"label": "2026-11-01..2026-11-05", "spend": 300.0, "installs": 100, "cpi": 3.0}},
         "actions": [], "skipped": [], "watch": [], "alerts": [], "proposal": None, "kpi_reviews": [],
         "feasibility": {"enabled": True, "markets": {"M1": {"state": "AT_RISK", "collapse": True,
                                                             "collapse_reason": "zero_spend", "kpi": 2.0, "ipd7": 0.0,
                                                             "baseline_ipd": 10.0, "floor_ipd": 5.0,
                                                             "zero_spend_days": 5, "infeasible_streak": 0}}}}
    s.update(kw)
    return s


def _report(h: Harness) -> None:
    from asa_autopilot import report as RP, feasible as FE
    rep = RP.build_daily(_summary())
    md = rep["md"]
    h.check("chi = 0 → TL;DR 'Cần quyết (P1)' volume sụp, KHÔNG 'Cần quyết: Không'",
            "**Cần quyết (P1):**" in md and "volume sụp ở M1" in md and "**Cần quyết:** Không" not in md)
    h.check("chi = 0 → không còn '≤ 100% kế hoạch (máy tự làm)' (bậc ghi volume sụp P1)",
            "≤ 100% kế hoạch (máy tự làm)" not in md and "không chi đồng nào 7 ngày qua" in md
            and "≤ 100% kế hoạch (máy tự làm)" not in rep["text"])
    h.check("báo cáo có mục 1c KPI có khả thi không", "## 1c. KPI có khả thi không" in md)
    ok = _summary(feasibility={"enabled": True, "markets": {"M1": {"state": "FEASIBLE", "collapse": False, "kpi": 2.0}}},
                  cards={"d7": {"spend": 700.0, "installs": 400}, "mtd": {"spend": 500.0, "installs": 300}})
    md2 = RP.build_daily(ok)["md"]
    h.check("bình thường (chi đủ, khả thi) → giữ nguyên '≤ 100% kế hoạch (máy tự làm)' và 'Cần quyết: Không'",
            "≤ 100% kế hoạch (máy tự làm)" in md2 and "**Cần quyết:** Không" in md2 and "Cần quyết (P1)" not in md2)
    al = FE.alerts(_summary()["feasibility"], today=TODAY)
    vs = [a for a in al if a["kind"] == "VOLUME_SUP"]
    h.check("volume sụp → cảnh báo KHẨN (thư riêng), khoá thị trường × tuần ISO (≤ 1 thư/tuần)",
            len(vs) == 1 and vs[0]["urgent"] is True and vs[0]["subject"] == "collapse:M1:2026-W45", str(vs))
    from asa_autopilot import run as RUN
    h.check("mọi loại cảnh báo mới có nhãn tiếng Việt cho thư khẩn",
            all(k in RUN.ALERT_KIND_VI for k in ("VOLUME_SUP", "KPI_KHA_THI", "SAN_VOLUME", "CHONG_DOT_TIEN",
                                                  "THIEU_TIEU")))
    h.check("sự kiện sổ KPI_OVERRIDE / KPI_DECISION có trong hợp đồng dữ liệu",
            M.LedgerEvent.KPI_OVERRIDE.value == "KPI_OVERRIDE" and M.LedgerEvent.KPI_DECISION.value == "KPI_DECISION")


def _agnostic(h: Harness) -> None:
    import re
    src = (Path(__file__).resolve().parents[1] / "feasible.py").read_text(encoding="utf-8")
    try:
        import registry  # type: ignore
        codes = [c for c in registry.project_codes() if len(c) >= 2]
    except Exception:  # noqa: BLE001
        codes = []
    code_part = "\n".join(ln for ln in src.splitlines() if not ln.strip().startswith(("#", '"', "'")))
    hits = [c for c in codes if re.search(rf"(?<![A-Za-z0-9_]){re.escape(c)}(?![A-Za-z0-9_])", code_part)
            and c not in ("A", "B", "C", "UP", "OK")]
    h.check("feasible.py không chứa mã sản phẩm thật (product-agnostic)", not hits, str(hits))
    h.check("feasible.py không import engine UAC", "uac_autopilot" not in src)


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("feasible")
    with fakes.fake_root(tmp / "root") as fr:
        b = mk_bundle(fakes.FakeRoot(root=Path(os.environ["CLAUDE_PROJECT_DIR"])))
        for fn in (_decisions, _allocate, _assess, _hold, _control, _s6, _s9, _underdelivery):
            try:
                fn(h, b)
            except Exception:  # noqa: BLE001
                import traceback
                h.check(f"{fn.__name__} chạy không lỗi", False, traceback.format_exc()[-1500:])
        for fn2 in (_report, _agnostic):
            try:
                fn2(h)
            except Exception:  # noqa: BLE001
                import traceback
                h.check(f"{fn2.__name__} chạy không lỗi", False, traceback.format_exc()[-1500:])
        try:
            _config(h, fr, tmp)
        except Exception:  # noqa: BLE001
            import traceback
            h.check("_config chạy không lỗi", False, traceback.format_exc()[-1500:])
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    import tempfile
    p, t, f = run(Path(tempfile.mkdtemp(prefix="asa_feasible_")))
    for x in f:
        print("✗", x[:800])
    print(f"feasible {p}/{t}")
    sys.exit(0 if p == t else 1)
