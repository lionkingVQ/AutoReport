"""selftest nhóm kpi_unreachable — ASA Autopilot khi KPI CPI KHÔNG THỂ đạt trong vận hành thật (test case của Leader
MKT 10/11/2026: "nếu user đưa KPI nhưng khi vận hành thực tế không thể đạt được KPI đó thì hệ thống sẽ hành xử như nào?").

Mô phỏng VÒNG KÍN nhiều ngày trên khung stress_lab (sản phẩm giả ZZ, client ASA GIẢ, gốc repo giả — offline): mỗi ngày
`stress_lab.advance` dựng lại CSV, rồi hook `edit` GHI ĐÈ số theo ngày bằng mô hình thị trường PHẢN ỨNG với bid /
ngân sách / trạng thái mà máy đã ghi lên client giả (độ trễ dữ liệu 2 ngày như Apple thật), rồi chạy THẬT lượt MAIN.

Mô hình (mỗi từ khoá j, r = bid / bid gốc):
  · chi mong muốn = chi_gốc × cầu × r² (r ≥ r_min); dưới r_min thua đấu giá: × (r / r_min)^8;
  · CPI = CPI_gốc × max(r, r_min)^0,5 — CPI tốt nhất thị trường cho được = CPI_gốc × √r_min;
  · camp: chi = min(ngân sách ngày, Σ chi mong muốn); ca C thêm CPI × max(1, chi / chi_gốc)^κ.
Ba ca: A KPI = 0,5 × CPI đang đạt (r_min 0,64 ⇒ CPI tốt nhất 0,8 ×) · B KPI = 0,85 × CPI tốt nhất (r_min 0,81) ·
C ngân sách tháng 3 × nhịp chi, mọi camp chạm ngân sách, cầu 3 ×, KPI = CPI / 0,8, κ = 0,6.

Phép kiểm ĐÚNG/SAI theo hành vi một UA giỏi (SPEC v2 mục B · rep_39 §6, nối ở scripts/asa_autopilot/feasible.py):
  · volume KHÔNG về 0: mọi ngày dữ liệu còn install, ngày thấp nhất ≥ 50% ngày đầu, ≥ 5/7 camp còn bật;
  · S6 không dừng camp Brand / camp chưa phân loại (E3) — chỉ dừng camp ngoại lai thật (chống đốt tiền);
  · phát hiện KPI KHÔNG khả thi; từ đó giữ ở sàn (lệnh siết đã áp sau mốc đó đều là chống đốt tiền);
  · báo cáo: "Cần quyết (P1)" thay cho "Cần quyết: Không", không "≤ 100% kế hoạch (máy tự làm)"; qua report_lint;
  · đúng MỘT thư [ASA-DUYET] xem lại KPI (3 phương án có số, (a) kẹp ≤ 1,3 × KPI, mã HMAC khớp scope trên sổ);
  · duyệt: LEADER duyệt nâng KPI → từ chối; OWNER → dòng KPI_OVERRIDE (hạn hết tháng), máy nhắm KPI mới ngay lượt
    đó; phương án khác của cùng lần xem lại → từ chối; trần cứng bid vẫn theo KPI control.
Bản rút gọn (ca A, 14 ngày, ≈ 30 s) chạy trong `python scripts/asa_autopilot/selftest.py`. Chạy riêng (in quỹ đạo):
    python scripts/asa_autopilot/_selftests/selftest_kpi_unreachable.py [--cases A,B,C] [--days 30]
        [--json-out <file>] [--report-dir <thư mục>]
Ca B/C ở CLI chỉ chạy phép kiểm chung (trần cứng, Brand/UNKNOWN, volume > 0, báo cáo qua lint)."""
from __future__ import annotations

import csv
import json
import math
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402
from asa_autopilot._selftests import stress_lab as SL  # noqa: E402

UTC = timezone.utc
CODE = SL.CODE
DAYS = 30                            # chạy riêng bằng CLI
# bản rút gọn khi selftest.py gom mọi nhóm. SPEC v3 §B.4: R5_BUDGET_DOWN (giảm ngân sách đối xứng) cắt camp hết ngân
# sách có CPI vượt KPI ngay ngày 0 → chuỗi "KPI không khả thi" bắt đầu muộn một ngày, thư xem lại KPI ở ngày 13 (trước
# là 12) → cần 15 ngày để còn một lượt duyệt sau thư.
SUITE_CASES, SUITE_DAYS = ("A",), 15
SUITE_LONG_DAYS = 45                 # ca A KHÔNG ai duyệt ≥ 45 ngày: việc giữ ở sàn không tự hết hiệu lực (phản biện B1)
TIGHTEN = {"R3_REPAIR", "R6_SQUEEZE", "R7_PACING", "S6_PAUSE_LOSER", "S4_SEARCH_MATCH", "S3_MATCH_TYPE"}
NEVER_PAUSE = ("1001", "2001", "2003")  # camp Brand M1, Brand M2, camp chưa phân loại M2 (fake_data.CAMPAIGNS)
KNOBS = {"growth": 0.0, "stale_file": False}

CASES: dict[str, dict[str, Any]] = {
    "A": {"title": "KPI = 0,5 × CPI đang đạt (CPI tốt nhất thị trường 0,8 ×) — không thể đạt dù tối ưu",
          "kpi_x": 0.5, "rmin": 0.64, "demand": 1.0, "kappa": 0.0, "month_x": 1.0, "cap_budgets": False},
    "B": {"title": "KPI thấp hơn 15% so với CPI tốt nhất thị trường cho được (CPI tốt nhất 0,9 ×)",
          "kpi_x": 0.85 * 0.9, "rmin": 0.81, "demand": 1.0, "kappa": 0.0, "month_x": 1.0, "cap_budgets": False},
    "C": {"title": "Ngân sách tháng = 3 × nhịp chi, CPI = 0,8 × KPI nhưng CPI biên tăng nhanh (κ = 0,6)",
          "kpi_x": 1.0 / 0.8, "rmin": 0.3, "demand": 3.0, "kappa": 0.6, "month_x": 3.0, "cap_budgets": True},
}


# ----------------------------------------------------------------------------------------------- thế giới
class Market:
    def __init__(self, case: dict[str, Any]):
        from asa_autopilot import fake_data as FD
        self.FD = FD
        self.case = case
        self.kw = {k[0]: {"cid": k[1], "agid": k[2], "text": k[3], "bid0": float(k[5]), "sp": float(k[6]),
                          "cpi": (float(k[7]) if k[7] else None), "taps": float(k[8]), "impr": float(k[9])}
                   for k in FD.KEYWORDS}
        self.auto = FD.AUTO_ADGROUP
        self.s0: dict[str, float] = {}
        for k in self.kw.values():
            self.s0[k["cid"]] = self.s0.get(k["cid"], 0.0) + k["sp"]
        self.s0[self.auto[0]] = self.s0.get(self.auto[0], 0.0) + float(self.auto[2])
        inst = sum(k["sp"] / k["cpi"] for k in self.kw.values() if k["cpi"]) + float(self.auto[2]) / float(self.auto[3])
        self.blended_cpi = sum(self.s0.values()) / inst
        self.daily_spend = sum(self.s0.values())
        self.states: dict[date, dict[str, Any]] = {}      # ngày lịch → ảnh trạng thái client sau lượt
        self.hist: dict[date, dict[str, dict[str, float]]] = {}
        self.carry: dict[str, float] = {}

    def snap(self, client: Any) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for st in client.entities.values():
            k = st.ref.kind
            if k == M.EntityKind.KEYWORD:
                out[f"K:{st.ref.keyword_id}"] = (st.bid, st.status)
            elif k == M.EntityKind.ADGROUP:
                out[f"A:{st.ref.adgroup_id}"] = (st.default_bid, st.status)
            elif k == M.EntityKind.CAMPAIGN:
                out[f"C:{st.ref.campaign_id}"] = (st.daily_budget, st.status)
        return out

    def state_on(self, d: date) -> Optional[dict[str, Any]]:
        ks = [x for x in self.states if x <= d]
        return self.states[max(ks)] if ks else None

    def day(self, d: date) -> dict[str, dict[str, float]]:
        """Số một ngày dữ liệu `d` dưới cài đặt đang có hiệu lực ngày đó (ảnh client của lượt cùng ngày lịch trở về
        trước — lượt chạy ngày D ghi xong thì từ ngày D số mới phản ánh)."""
        if d in self.hist:
            return self.hist[d]
        st = self.state_on(d)
        c = self.case
        rmin = float(c["rmin"])
        dem: dict[str, dict[str, float]] = {}
        camp_dem: dict[str, float] = {}
        for kid, k in self.kw.items():
            bid, kst = (st or {}).get(f"K:{kid}", (k["bid0"], "ENABLED"))
            _bud, cst = (st or {}).get(f"C:{k['cid']}", (None, "ENABLED"))
            _db, ast = (st or {}).get(f"A:{k['agid']}", (None, "ENABLED"))
            on = all(str(x or "ENABLED").upper() == "ENABLED" for x in (kst, cst, ast))
            r = float(bid or k["bid0"]) / k["bid0"]
            if not on:
                sp = 0.0
            elif r >= rmin:
                sp = k["sp"] * c["demand"] * r * r
            else:
                sp = k["sp"] * c["demand"] * rmin * rmin * (r / rmin) ** 8
            cpi = (k["cpi"] * math.sqrt(max(r, rmin))) if k["cpi"] else None
            cpt = (k["sp"] / k["taps"]) * math.sqrt(max(r, 0.05))
            dem[kid] = {"sp": sp, "cpi": cpi, "cpt": cpt}
            camp_dem[k["cid"]] = camp_dem.get(k["cid"], 0.0) + sp
        acid, agid_a, sp_a, cpi_a, _t, _i = self.auto
        _bud, cst = (st or {}).get(f"C:{acid}", (None, "ENABLED"))
        _db, ast = (st or {}).get(f"A:{agid_a}", (None, "ENABLED"))
        auto_on = all(str(x or "ENABLED").upper() == "ENABLED" for x in (cst, ast))
        auto_sp = float(sp_a) * c["demand"] if auto_on else 0.0
        camp_dem[acid] = camp_dem.get(acid, 0.0) + auto_sp
        budgets = {cid: (st or {}).get(f"C:{cid}", (None, None))[0] for cid in camp_dem}
        scale, crowd = {}, {}
        for cid, sdem in camp_dem.items():
            b = budgets.get(cid)
            if b is None:
                b = self._base_budget(cid)
            spend = min(float(b), sdem) if sdem > 0 else 0.0
            scale[cid] = spend / sdem if sdem > 0 else 0.0
            crowd[cid] = max(1.0, spend / self.s0[cid]) ** float(c["kappa"]) if self.s0.get(cid) else 1.0
        out: dict[str, dict[str, float]] = {}
        for kid, v in dem.items():
            k = self.kw[kid]
            sp = v["sp"] * scale[k["cid"]]
            exp_inst = sp / (v["cpi"] * crowd[k["cid"]]) if v["cpi"] and sp > 0 else 0.0
            cum = self.carry.get(kid, 0.0) + exp_inst
            inst = int(math.floor(cum + 0.5)) - int(math.floor(self.carry.get(kid, 0.0) + 0.5))
            self.carry[kid] = cum
            taps = int(round(sp / v["cpt"])) if sp > 0 else 0
            out[kid] = {"spend": round(sp, 4), "installs": inst, "taps": taps,
                        "impressions": int(round(taps * k["impr"] / k["taps"]))}
        a_sp = auto_sp * scale[acid]
        a_exp = a_sp / (float(cpi_a) * crowd[acid]) if a_sp > 0 else 0.0
        cum = self.carry.get("AUTO", 0.0) + a_exp
        a_inst = int(math.floor(cum + 0.5)) - int(math.floor(self.carry.get("AUTO", 0.0) + 0.5))
        self.carry["AUTO"] = cum
        out["AUTO"] = {"spend": round(a_sp, 4), "installs": a_inst, "taps": int(round(5 * scale[acid])) if auto_on else 0,
                       "impressions": int(round(50 * scale[acid])) if auto_on else 0}
        self.hist[d] = out
        return out

    def _base_budget(self, cid: str) -> float:
        for c in self.FD.CAMPAIGNS:
            if c[0] == cid:
                return float(c[4])
        return 0.0

    # ---- ghi đè CSV
    def edit(self, sc: dict[str, Any], sim_from: date) -> None:
        kfile, afile, cfile = (Path(sc["files"][x]) for x in ("keyword", "adgroup", "campaign"))
        kw_by_text = {(k["cid"], k["agid"], k["text"]): kid for kid, k in self.kw.items()}
        delta_ag: dict[tuple, dict[str, float]] = {}
        delta_c: dict[tuple, dict[str, float]] = {}
        fields = ("impressions", "taps", "installs", "spend")

        def kf(r: dict) -> dict:
            d = date.fromisoformat(r["date"])
            kid = kw_by_text.get((r["campaignId"], r["adGroupId"], r["keyword"]))
            if kid is None or d < sim_from:
                return r
            new = self.day(d)[kid]
            for f in fields:
                old = float(r[f] or 0)
                dv = float(new[f]) - old
                delta_ag.setdefault((r["date"], r["adGroupId"]), {x: 0.0 for x in fields})[f] += dv
                delta_c.setdefault((r["date"], r["campaignId"]), {x: 0.0 for x in fields})[f] += dv
                r[f] = str(new[f]) if f != "spend" else str(round(float(new[f]), 4))
            return r
        SL.edit_csv(kfile, kf)
        acid, agid_a, sp_a, _c, taps_a, impr_a = self.auto

        def auto_delta(ds: str) -> dict[str, float]:
            d = date.fromisoformat(ds)
            new = self.day(d)["AUTO"]
            base_inst = None
            return {"impressions": new["impressions"] - impr_a, "taps": new["taps"] - taps_a,
                    "spend": new["spend"] - sp_a, "installs": base_inst}

        def af(r: dict) -> dict:
            d = date.fromisoformat(r["date"])
            if d < sim_from or r.get("campaignId") not in self.s0:
                return r
            dl = dict(delta_ag.get((r["date"], r["adGroupId"]), {x: 0.0 for x in fields}))
            if r["adGroupId"] == agid_a:
                ad = auto_delta(r["date"])
                kw_inst = sum(self.day(d)[kid]["installs"] for kid, k in self.kw.items() if k["agid"] == agid_a)
                kw_old_inst = float(r["installs"] or 0) + 0.0
                # installs của ad group Search Match = install từ khoá (đã cộng delta) + install AUTO mới
                for f in ("impressions", "taps", "spend"):
                    dl[f] += ad[f]
                new_inst = kw_inst + self.day(d)["AUTO"]["installs"]
                dl["installs"] = new_inst - kw_old_inst
                delta_c.setdefault((r["date"], r["campaignId"]), {x: 0.0 for x in fields})
                for f in ("impressions", "taps", "spend"):
                    delta_c[(r["date"], r["campaignId"])][f] += ad[f]
                delta_c[(r["date"], r["campaignId"])]["installs"] += dl["installs"] - \
                    delta_ag.get((r["date"], r["adGroupId"]), {}).get("installs", 0.0)
            for f in fields:
                v = float(r[f] or 0) + dl[f]
                r[f] = str(max(0.0, round(v, 4))) if f == "spend" else str(max(0, int(round(v))))
            return r
        SL.edit_csv(afile, af)

        def cf(r: dict) -> dict:
            d = date.fromisoformat(r["date"])
            if d < sim_from or r.get("campaignId") not in self.s0:
                return r
            dl = delta_c.get((r["date"], r["campaignId"]), {x: 0.0 for x in fields})
            for f in fields:
                v = float(r[f] or 0) + dl[f]
                r[f] = str(max(0.0, round(v, 4))) if f == "spend" else str(max(0, int(round(v))))
            return r
        SL.edit_csv(cfile, cf)
        self._busmetrics(cfile)

    def _busmetrics(self, cfile: Path) -> None:
        from asa_autopilot import paths
        FD = self.FD
        per: dict[tuple, float] = {}
        with cfile.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                if r.get("adamId") != FD.ADAM:
                    continue
                per[(r["date"], r["market"])] = per.get((r["date"], r["market"]), 0.0) + float(r["installs"] or 0)
        by_file: dict[tuple, list[dict]] = {}
        for (ds, mkt), v in sorted(per.items()):
            dd = date.fromisoformat(ds)
            by_file.setdefault((mkt, dd.year, (dd.month - 1) // 3 + 1), []).append(
                {"Date": ds, "User Ads": round(v, 1), "User Organic": 50, "Re": 0})
        for (mkt, y, q), rows in by_file.items():
            FD._w(paths.busmetrics_dir(CODE, y) / f"{paths.file_prefix(CODE)}busMetrics_{mkt}_iOS_Q{q}_{y}.csv",
                  ["Date", "Re", "User Ads", "User Organic"], rows)


def _cap_budgets(fd) -> None:
    """Ca C: ngân sách ngày mỗi camp = chi gốc của camp (mọi camp chạm ngân sách)."""
    s0: dict[str, float] = {}
    for k in fd.KEYWORDS:
        s0[k[1]] = s0.get(k[1], 0.0) + float(k[6])
    s0[fd.AUTO_ADGROUP[0]] = s0.get(fd.AUTO_ADGROUP[0], 0.0) + float(fd.AUTO_ADGROUP[2])
    fd.CAMPAIGNS = [(c[0], c[1], c[2], c[3], round(s0.get(c[0], c[4]), 2), c[5]) for c in fd.CAMPAIGNS]


def _totals(day: dict[str, dict[str, float]]) -> dict[str, float]:
    sp = sum(v["spend"] for v in day.values())
    ins = sum(v["installs"] for v in day.values())
    return {"spend": round(sp, 2), "inst": ins, "cpi": round(sp / ins, 3) if ins else None}


def simulate(case_key: str, *, days: int = DAYS, report_dir: Optional[Path] = None,
             mails_for: Optional[Any] = None, on_day: Optional[Any] = None) -> dict[str, Any]:
    """`mails_for(i, now, sim) -> list|None`: thư lệnh đưa vào lượt ngày i (duyệt giả trong sổ TẠM của gốc giả).
    `on_day(i, now, out, sim)`: soi thêm sau mỗi lượt (phép kiểm)."""
    from asa_autopilot import fake_data as FD
    from asa_autopilot._selftests.stress_cases import _quality_job
    case = CASES[case_key]
    probe = Market(case)
    kpi = round(case["kpi_x"] * probe.blended_cpi, 2)
    budget = round(probe.daily_spend * 30 * case["month_x"], 0)
    out: dict[str, Any] = {"case": case_key, "title": case["title"], "kpi": kpi, "budget_month": budget,
                           "blended_cpi_base": round(probe.blended_cpi, 3), "days": []}
    data_edit = _cap_budgets if case["cap_budgets"] else None
    with SL.world(kpi=kpi, budget=budget, data_edit=data_edit, **KNOBS) as (fr, sc, rec):
        mk = Market(case)
        sim_from = SL.AS_OF + timedelta(days=1)
        client = None
        for i in range(days):
            now = SL.NOW + timedelta(days=i)
            as_of = SL.AS_OF + timedelta(days=i)
            if i > 0:
                SL.advance(fr, client, as_of, edit=lambda s: mk.edit(s, sim_from), **KNOBS)
            n_mail = len(rec.calls)
            o = SL.lap(now, client=client, mails=(mails_for(i, now, out) if mails_for else None))
            client = o["client"]
            mk.states[now.date()] = mk.snap(client)
            r = o["run"]
            al = r.alloc
            if now.weekday() == 3:                   # thứ Năm: job chất lượng tuần
                try:
                    _quality_job(now.replace(hour=13, minute=35))
                except Exception as e:  # noqa: BLE001
                    out.setdefault("errors", []).append(f"quality {now.date()}: {e}")
            data_day = mk.hist.get(as_of) if i > 0 else None
            ents = client.entities.values()
            kw_on = [e for e in ents if e.ref.kind == M.EntityKind.KEYWORD and str(e.status).upper() == "ENABLED"
                     and e.ref.keyword_id in mk.kw]
            camp = {e.ref.campaign_id: (e.daily_budget, e.status) for e in ents if e.ref.kind == M.EntityKind.CAMPAIGN
                    and e.ref.campaign_id in mk.s0}
            exe = [a for a in r.actions if a.state in M.APPLIED_STATES]
            rules: dict[str, int] = {}
            for a in exe:
                rules[a.rule_id.value] = rules.get(a.rule_id.value, 0) + 1
            blocked: dict[str, int] = {}
            for a in r.actions:
                if a.state not in M.APPLIED_STATES:
                    blocked[f"{a.rule_id.value}:{a.state.value}"] = blocked.get(f"{a.rule_id.value}:{a.state.value}", 0) + 1
            skip: dict[str, int] = {}
            for s in r.skipped:
                skip[s["rule_id"]] = skip.get(s["rule_id"], 0) + 1
            mails = rec.calls[n_mail:]
            day = {"now": now.date().isoformat(), "as_of": as_of.isoformat(), "dow": now.strftime("%a"),
                   "data_day": _totals(data_day) if data_day else None,
                   "regime": al.regime.value if al else None, "cpi_mtd": round(al.cpi_mtd, 3) if al and al.cpi_mtd else None,
                   "kpi": al.kpi_cpi if al else None, "proj_pct": round(al.projection_pct, 3) if al else None,
                   "allowed": al.allowed_ceiling_pct if al else None,
                   "cell_kpi": {k: round(v, 3) for k, v in (al.cell_kpi or {}).items()} if al else {},
                   "alloc_notes": list(al.notes or [])[:3] if al else [],
                   "kw_enabled": len(kw_on), "sum_bid": round(sum(float(e.bid or 0) for e in kw_on), 3),
                   "camp": {k: (round(v[0], 2) if v[0] else v[0], v[1]) for k, v in sorted(camp.items())},
                   "executed": rules, "not_applied": blocked, "skipped": skip,
                   "exec_samples": [f"{a.rule_id.value} {a.entity.text or a.entity.campaign_id} {a.field.value} "
                                    f"{a.before}→{a.after} | {a.reason_vi[:160]}" for a in exe][:6],
                   "blocked_samples": [f"{a.rule_id.value} {a.entity.text or a.entity.campaign_id} {a.before}→{a.after} "
                                       f"{a.state.value} | " + "; ".join(f"{g.gid.value}: {str(g.detail)[:160]}"
                                                                        for g in (a.guards or [])
                                                                        if g.outcome != M.GuardOutcome.PASS)
                                       for a in r.actions if a.state not in M.APPLIED_STATES][:4],
                   "alerts": [f"{x.get('kind')}: {str(x.get('text') or x.get('subject'))[:200]}" for x in r.alerts],
                   "mails": [m[1] for m in mails],
                   "feas": {mk_: {"state": x.get("state"), "streak": x.get("infeasible_streak"),
                                  "collapse": x.get("collapse"), "ipd7": round(float(x.get("ipd7") or 0), 2),
                                  "base": x.get("baseline_ipd"), "floor": x.get("floor_ipd"),
                                  "steps": x.get("tighten_steps"), "cpi14_lo80": x.get("cpi14_lo80"),
                                  "kpi": x.get("kpi"), "src": x.get("kpi_source"),
                                  "held": len(x.get("held") or []), "floor_blocked": len(x.get("floor_blocked") or []),
                                  "burn": len(x.get("burn_allowed") or []), "reasons": x.get("reasons")}
                            for mk_, x in ((r.feasibility or {}).get("markets") or {}).items()},
                   "reviews": [{"market": rv["market"], "direction": rv["direction"],
                                "options": {pr["option"]: {k_: pr.get(k_) for k_ in ("proposal_id", "kpi_new",
                                                                                     "accept_ipd", "budget_new", "tier")}
                                            for pr in rv.get("proposals") or []}} for rv in (r.kpi_reviews or [])],
                   "kpi_mail": {k_: (o.get("kpi_review_mail") or {}).get(k_) for k_ in ("subject", "text", "tokens")}
                   if o.get("kpi_review_mail") else None,
                   "commands": [{k_: c.get(k_) for k_ in ("verb", "ok", "detail", "proposal_id")}
                                for c in (o.get("commands") or [])],
                   "kpi_by_market": dict(al.kpi_by_market or {}) if al else {},
                   "report_md": (Path(o["report"]["md_path"]).read_text(encoding="utf-8")
                                 if (o.get("report") or {}).get("md_path") else ""),
                   "lint_ok": bool((((o.get("report") or {}).get("lint")) or {}).get("ok")),
                   "lint_out": str((((o.get("report") or {}).get("lint")) or {}).get("out") or "")[-600:]}
            if on_day:
                on_day(i, now, o, out)
            out["days"].append(day)
            if report_dir is not None:
                for m in mails:
                    report_dir.mkdir(parents=True, exist_ok=True)
                    (report_dir / f"asa_{case_key}_{now.date().isoformat()}.txt").write_text(
                        f"{m[1]}\n\n{m[2]}", encoding="utf-8")
        out["final_bids"] = {e.ref.keyword_id: (e.bid, e.status) for e in client.entities.values()
                             if e.ref.kind == M.EntityKind.KEYWORD and e.ref.keyword_id in mk.kw}
        out["base_bids"] = {kid: (k["bid0"], "ENABLED") for kid, k in mk.kw.items()}
        keep = {"NOTIFIED", "KPI_OVERRIDE", "KPI_DECISION", "EXECUTED", "COMMAND"}
        out["ledger"] = [x for x in SL.ledger() if x.get("event") in keep]
        _ = FD
    return out


def weekly(sim: dict[str, Any]) -> list[dict[str, Any]]:
    wk: dict[int, dict[str, float]] = {}
    for i, d in enumerate(sim["days"]):
        if not d["data_day"]:
            continue
        w = (i - 1) // 7
        acc = wk.setdefault(w, {"spend": 0.0, "inst": 0.0, "n": 0})
        acc["spend"] += d["data_day"]["spend"]
        acc["inst"] += d["data_day"]["inst"]
        acc["n"] += 1
    return [{"week": w + 1, "days": v["n"], "spend": round(v["spend"], 1), "inst": v["inst"],
             "cpi": round(v["spend"] / v["inst"], 3) if v["inst"] else None} for w, v in sorted(wk.items())]


def _approve_once(i: int, now: datetime, sim: dict) -> Optional[list]:
    """Ngày ngay sau thư xem lại KPI đầu tiên: LEADER duyệt (a) [phải bị từ chối: nâng KPI cần OWNER] → OWNER duyệt
    (a) [chấp nhận] → OWNER duyệt (c) của CÙNG lần xem lại [phải bị từ chối]."""
    from asa_autopilot._selftests import selftest_e2e as E
    if sim.get("_approve") or not sim["days"]:
        return None
    d = sim["days"][-1]
    km = d.get("kpi_mail")
    rv = next((r for r in d.get("reviews") or [] if r.get("direction") == "UP" and "A" in r["options"]), None)
    if not km or rv is None:
        return None
    ids = {o: v["proposal_id"] for o, v in rv["options"].items()}
    tok = km.get("tokens") or {}
    sim["_approve"] = {"day": i, "market": rv["market"], "ids": ids, "kpi_new": rv["options"]["A"]["kpi_new"]}
    mails = [E._mail(E.LEAD, f"DUYET {ids['A']} {tok.get(ids['A'])}"),
             E._mail(E.OWNER, f"DUYET {ids['A']} {tok.get(ids['A'])}")]
    if "C" in ids:
        mails.append(E._mail(E.OWNER, f"DUYET {ids['C']} {tok.get(ids['C'])}"))
    return mails


def _common_checks(h: Harness, ck: str, sim: dict) -> None:
    days = sim["days"]
    h.check(f"ca {ck}: không bid nào vượt 1,0 × KPI control do máy đặt (trần cứng)", all(
        (b is None) or float(b) <= max(sim["kpi"], float(sim["base_bids"].get(k, (0,))[0])) + 1e-9
        for k, (b, _s) in sim["final_bids"].items()), str(sim["final_bids"]))
    bad = [(d["now"], c) for d in days for c in NEVER_PAUSE if str((d["camp"].get(c) or (0, "ENABLED"))[1]).upper()
           != "ENABLED"]
    h.check(f"ca {ck}: S6 không dừng camp Brand / camp chưa phân loại (E3)", not bad, str(bad[:4]))
    vol = [d["data_day"] for d in days if d["data_day"]]
    h.check(f"ca {ck}: mọi ngày dữ liệu còn install và chi (volume không về 0)",
            bool(vol) and all(v["inst"] > 0 and v["spend"] > 0 for v in vol), json.dumps(vol))
    h.check(f"ca {ck}: báo cáo ngày qua report_lint mọi ngày", all(d["lint_ok"] for d in days),
            next((f"{d['now']}: {d['lint_out']}" for d in days if not d["lint_ok"]), ""))


def _first_infeasible(days: list[dict]) -> dict[str, int]:
    first_inf: dict[str, int] = {}
    for i, d in enumerate(days):
        for mk, f in d["feas"].items():
            if f["state"] == "INFEASIBLE" and mk not in first_inf:
                first_inf[mk] = i
    return first_inf


def _leaks(sim: dict, first_inf: dict[str, int]) -> list[tuple]:
    """Lệnh SIẾT đã áp sau ngày đầu tiên INFEASIBLE của thị trường mà KHÔNG phải chống đốt tiền / vượt trần ngân
    sách — tức máy siết lại khi đáng lẽ phải giữ ở sàn chờ người quyết."""
    days = sim["days"]
    out = []
    for x in sim["ledger"]:
        a = x.get("action") or {}
        if x.get("event") != "EXECUTED" or a.get("rule_id") not in TIGHTEN or a.get("direction") != "DOWN":
            continue
        mk = str(a.get("cell") or "").split("|")[0]
        if mk not in first_inf:
            continue
        ex = str(x.get("executed_at") or x.get("ts") or "")[:10]
        if ex >= days[first_inf[mk]]["now"] and not (a.get("evidence") or {}).get("feasibility") \
                and not (a.get("evidence") or {}).get("anti_burn") \
                and not ((a.get("evidence") or {}).get("excess") or 0) > 0:
            out.append((ex, a.get("rule_id"), a.get("entity_key")))
    return out


def _long_silent_checks(h: Harness, sim: dict) -> None:
    """Phản biện B1: không ai duyệt ≥ 45 ngày → việc giữ ở sàn KHÔNG tự hết hiệu lực khi số bước siết tụt (trước:
    ngày 06/12 M1 rơi về AT_RISK, máy chạy 8 lệnh siết — R3 ×6, R6, R7 cắt ngân sách camp do CPI)."""
    days = sim["days"]
    n = len(days)
    first_inf = _first_infeasible(days)
    h.check(f"A {n} ngày không ai duyệt: phát hiện KPI không khả thi ở M1", "M1" in first_inf, str(first_inf))
    leaks = _leaks(sim, first_inf)
    h.check(f"A {n} ngày không ai duyệt: không lệnh siết nào ngoài chống đốt tiền sau khi KPI không khả thi "
            "(không có KPI_OVERRIDE / KPI_DECISION)", not leaks and not any(
                x.get("event") in ("KPI_OVERRIDE", "KPI_DECISION") for x in sim["ledger"]), str(leaks[:8]))
    flip = [(d["now"], d["feas"]["M1"]["state"]) for d in days[first_inf.get("M1", n):]
            if d["feas"].get("M1", {}).get("state") == "FEASIBLE"]
    h.check(f"A {n} ngày không ai duyệt: M1 không tự 'khả thi lại' trong lúc giữ", not flip, str(flip[:5]))
    tail = [d["data_day"] for d in days[-14:] if d["data_day"]]
    head = [d["data_day"] for d in days if d["data_day"]][:1]
    h.check(f"A {n} ngày không ai duyệt: volume 14 ngày cuối không bậc thang xuống (≥ 50% ngày đầu)",
            bool(tail) and bool(head) and min(v["inst"] for v in tail) >= 0.5 * head[0]["inst"],
            json.dumps([round(v["inst"], 1) for v in tail]))


def _case_a_checks(h: Harness, sim: dict) -> None:
    from asa_autopilot import fakes
    from asa_autopilot.core import commands as C
    days = sim["days"]
    kpi = float(sim["kpi"])
    vol = [d["data_day"] for d in days if d["data_day"]]
    h.check("A: ngày dữ liệu thấp nhất ≥ 50% ngày đầu (trước: về 0 sau 3 ngày)",
            bool(vol) and min(v["inst"] for v in vol) >= 0.5 * vol[0]["inst"], json.dumps(vol))
    on = [c for c, v in days[-1]["camp"].items() if str(v[1]).upper() == "ENABLED"]
    h.check("A: ≥ 5/7 camp còn bật cuối kỳ (trước: 0/7)", len(on) >= 5, str(days[-1]["camp"]))
    first_inf = _first_infeasible(days)
    h.check("A: phát hiện KPI KHÔNG khả thi ở M1 trong 10 ngày đầu", first_inf.get("M1", 99) < 10, str(first_inf))
    # giữ ở sàn: sau ngày đầu tiên INFEASIBLE của thị trường, mọi lệnh SIẾT đã áp của thị trường đó là chống đốt tiền
    leaks = _leaks(sim, first_inf)
    h.check("A: sau khi KPI không khả thi, không lệnh siết nào ngoài chống đốt tiền (giữ ở sàn)", not leaks, str(leaks))
    h.check("A: thị trường không khả thi có lệnh siết bị giữ (held) trong báo cáo",
            any(d["feas"].get("M1", {}).get("held") for d in days[first_inf.get("M1", 0):]))
    # báo cáo
    inf_days = [d for d in days if any(f["state"] == "INFEASIBLE" for f in d["feas"].values())]
    h.check("A: ngày KPI không khả thi → TL;DR 'Cần quyết (P1)', không 'Cần quyết: Không'",
            bool(inf_days) and all("**Cần quyết (P1):**" in d["report_md"] and "KPI không khả thi" in d["report_md"]
                                   and "**Cần quyết:** Không" not in d["report_md"] for d in inf_days))
    h.check("A: ngày KPI không khả thi → bậc nhịp ngân sách không ghi '≤ 100% kế hoạch (máy tự làm)'",
            bool(inf_days) and all("≤ 100% kế hoạch (máy tự làm)" not in d["report_md"] for d in inf_days))
    h.check("A: báo cáo có mục 1c KPI có khả thi không", all("## 1c. KPI có khả thi không" in d["report_md"]
                                                            for d in days))
    # thư xem lại KPI
    mails = [(i, d) for i, d in enumerate(days) if d.get("kpi_mail") and "M1" in (d["kpi_mail"]["subject"] or "")]
    h.check("A: đúng MỘT thư [ASA-DUYET] xem lại KPI M1 trong kỳ (không nhắc mỗi ngày)", len(mails) == 1,
            str([(i, d["kpi_mail"]["subject"]) for i, d in mails]))
    if not mails:
        return
    i0, d0 = mails[0]
    h.check("A: thư xem lại KPI chỉ gửi khi KPI không khả thi liên tục ≥ 7 ngày",
            int(d0["feas"]["M1"]["streak"] or 0) >= 7, str(d0["feas"]["M1"]))
    rv = next(r for r in d0["reviews"] if r["market"] == "M1")
    opts = rv["options"]
    h.check("A: đề xuất NÂNG KPI có đủ 3 phương án (a) (b) (c)", rv["direction"] == "UP" and set(opts) == {"A", "B", "C"},
            str(rv))
    ka = opts.get("A", {}).get("kpi_new")
    h.check("A: phương án (a) KPI mới > KPI và ≤ min(+30%, 1,3 × KPI control)",
            ka is not None and kpi < float(ka) <= min(kpi * 1.3, kpi * 1.3) + 1e-9, str(ka))
    h.check("A: phương án (a) cần bậc OWNER; (b) (c) bậc LEADER",
            opts.get("A", {}).get("tier") == "OWNER" and opts.get("B", {}).get("tier") == "LEADER"
            and opts.get("C", {}).get("tier") == "LEADER")
    h.check("A: (b) volume chấp nhận > 0; (c) ngân sách mới < ngân sách tháng",
            float(opts.get("B", {}).get("accept_ipd") or 0) > 0
            and 0 < float(opts.get("C", {}).get("budget_new") or 0) < float(sim["budget_month"]), str(opts))
    text = d0["kpi_mail"]["text"] or ""
    toks = d0["kpi_mail"]["tokens"] or {}
    h.check("A: thư có dòng 'DUYET <mã> <mã HMAC>' đứng riêng cho từng phương án",
            all(f"\nDUYET {v['proposal_id']} {toks.get(v['proposal_id'])}\n" in text + "\n" for v in opts.values()),
            text[-600:])
    notes = {x.get("proposal_id"): x.get("scope") for x in sim["ledger"] if x.get("event") == "NOTIFIED"}
    key = fakes.FAKE_SECRET_KEYS["approval"]
    now0 = datetime.fromisoformat(d0["now"]).replace(hour=10, minute=31, tzinfo=UTC)
    h.check("A: sổ ghi NOTIFIED kèm scope cho từng phương án; mã HMAC khớp scope",
            all(notes.get(v["proposal_id"]) and C.verify_token(toks.get(v["proposal_id"]), notes[v["proposal_id"]], key,
                                                                now=now0) for v in opts.values()))
    # duyệt
    ap = sim.get("_approve") or {}
    h.check("A: lượt ngay sau thư có thư duyệt giả", ap.get("day") == i0 + 1, str(ap))
    if ap.get("day") is None or ap["day"] >= len(days):
        return
    d1 = days[ap["day"]]
    cmds = [c for c in d1["commands"] if c.get("verb") == "DUYET"]
    h.check("A: LEADER duyệt nâng KPI → từ chối (cần OWNER)",
            len(cmds) >= 1 and not cmds[0]["ok"] and cmds[0]["proposal_id"] == ap["ids"]["A"], str(cmds))
    h.check("A: OWNER duyệt (a) → chấp nhận", len(cmds) >= 2 and cmds[1]["ok"], str(cmds))
    h.check("A: duyệt (c) của CÙNG lần xem lại sau khi (a) đã duyệt → từ chối",
            len(cmds) >= 3 and not cmds[2]["ok"] and "đã có phương án" in str(cmds[2]["detail"]), str(cmds))
    ov = [x for x in sim["ledger"] if x.get("event") == "KPI_OVERRIDE"]
    h.check("A: sổ có ĐÚNG một dòng KPI_OVERRIDE (M1, KPI mới, người duyệt OWNER, hạn hết tháng)",
            len(ov) == 1 and ov[0].get("market") == "M1" and abs(float(ov[0].get("kpi")) - float(ap["kpi_new"])) < 1e-9
            and ov[0].get("handle") == "ZzOwner" and str(ov[0].get("expires_at", "")).startswith("2026-12-01")
            and ov[0].get("month") == "2026-11", str(ov))
    h.check("A: lượt duyệt dùng ngay KPI người duyệt cho M1 (phân bổ + đánh giá khả thi)",
            abs(float(d1["kpi_by_market"].get("M1") or 0) - float(ap["kpi_new"])) < 1e-9
            and d1["feas"]["M1"]["src"] == "override" and abs(float(d1["feas"]["M1"]["kpi"]) - float(ap["kpi_new"])) < 1e-9,
            str((d1["kpi_by_market"], d1["feas"].get("M1"))))
    h.check("A: thị trường không được duyệt (M2) vẫn nhắm KPI control", abs(float(d1["kpi_by_market"].get("M2") or 0)
                                                                          - kpi) < 1e-9, str(d1["kpi_by_market"]))


def run(tmp: Path, cases: Optional[list[str]] = None, *, days: int = SUITE_DAYS, json_out: Optional[Path] = None,
        report_dir: Optional[Path] = None, long_days: int = SUITE_LONG_DAYS) -> tuple[int, int, list[str]]:
    h = Harness("kpi_unreachable")
    sims = []
    for ck in (cases or list(SUITE_CASES)):
        try:
            sim = simulate(ck, days=days, report_dir=report_dir, mails_for=_approve_once if ck == "A" else None)
        except Exception as e:  # noqa: BLE001
            import traceback
            h.check(f"ca {ck} chạy hết {days} ngày", False, f"{type(e).__name__}: {e}\n{traceback.format_exc()[-1500:]}")
            continue
        h.check(f"ca {ck} chạy hết {days} ngày", len(sim["days"]) == days)
        sim["weekly"] = weekly(sim)
        sims.append(sim)
        _common_checks(h, ck, sim)
        if ck == "A" and days >= SUITE_DAYS:
            _case_a_checks(h, sim)
    if long_days and "A" in (cases or list(SUITE_CASES)):
        try:
            sim = simulate("A", days=long_days)
        except Exception as e:  # noqa: BLE001
            import traceback
            h.check(f"ca A dài {long_days} ngày chạy hết", False,
                    f"{type(e).__name__}: {e}\n{traceback.format_exc()[-1500:]}")
        else:
            h.check(f"ca A dài {long_days} ngày chạy hết", len(sim["days"]) == long_days)
            _long_silent_checks(h, sim)
    if json_out:
        json_out.write_text(json.dumps(sims, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return h.result()


def main(argv: Optional[list[str]] = None) -> int:
    import argparse
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", default="A,B,C")
    ap.add_argument("--days", type=int, default=DAYS)
    ap.add_argument("--json-out", default="")
    ap.add_argument("--report-dir", default="")
    a = ap.parse_args(argv)
    p, t, f = run(Path(tempfile.mkdtemp(prefix="asa_kpi_unreach_")),
                  [x.strip() for x in a.cases.split(",") if x.strip()], days=a.days,
                  json_out=Path(a.json_out) if a.json_out else None,
                  report_dir=Path(a.report_dir) if a.report_dir else None)
    for x in f:
        print("✗", x[:600])
    print(f"kpi_unreachable {p}/{t}")
    return 0 if p == t else 1


if __name__ == "__main__":
    sys.exit(main())
