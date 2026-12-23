"""Selftest nhóm `facts_stats` — chủ: facts-stats (facts.py, stats.py).

Hợp đồng: contract.md §6. Phủ: đọc đúng file/cột của pull trên fakes.make_scenario; lọc camp của app sản
phẩm khác (601); camp người quản (509) là tải cố định; metrics.costMicros KHÔNG chia lại; dòng thời gian cài đặt;
lineage `replaces`; cổng toàn vẹn (mỗi IntegrityCheckId một fixture trượt đúng chỗ); CI80, φ, z, Holm, CUSUM,
mCPI, ε, MDE trên số tổng hợp có đáp án tính tay; tính chất (CI chứa điểm, đơn điệu); dải trễ không dao động.
Quy ước: `run(tmp) -> types.SelftestResult`; sản phẩm giả `fakes.fake_root(tmp / "...")`; bọc `fakes.no_network()`;
< 60 giây.
"""
from __future__ import annotations

import copy
import csv
import dataclasses
import json
import math
import os
import random
import sys
import time as _time
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot import facts  # noqa: E402
from uac_autopilot import stats as S  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

AS_OF = fakes.FAKE_AS_OF


# ============================================================================ dựng đầu vào bằng tay
def _policy() -> T.PolicyBundle:
    raw = copy.deepcopy(fakes.SAMPLE_POLICY)
    return T.PolicyBundle(product=fakes.FAKE_CODE, global_=raw["global"], params=raw["_default"], sha="selftest")


def _control(raw: dict[str, Any]) -> T.ControlFile:
    cells = {}
    for c in raw["cells"]:
        cells[c["cell"]] = T.Cell(cell=c["cell"], market=c["market"], platform=T.Platform(c["platform"]),
                                  objective=c.get("objective", "install"),
                                  cpi_definition=c.get("cpi_definition", "google_install_conversions"),
                                  multi_country=bool(c.get("multi_country")), countries=list(c.get("countries") or []),
                                  plan=[T.PlanMonth(**p) for p in c.get("plan") or []],
                                  tcpa_floor=c.get("tcpa_floor"), pre_autopilot_cpi=c.get("pre_autopilot_cpi"),
                                  owner_handle=c.get("owner_handle"))
    camps = {}
    for m in raw["campaigns"]:
        camps[str(m["campaign_id"])] = T.ManagedCampaign(
            campaign_id=str(m["campaign_id"]), customer_id=str(m["customer_id"]), app_id=m["app_id"], cell=m["cell"],
            allowed_levers=[T.Field(x) for x in m.get("allowed_levers") or []], mode=T.Mode.parse(m.get("mode", "SHADOW")),
            owner_handle=m.get("owner_handle"), name_hint=m.get("name_hint"),
            replaces=[str(x) for x in m.get("replaces") or []], pre_autopilot=dict(m.get("pre_autopilot") or {}))
    return T.ControlFile(product=raw["product"], mode=T.Mode.parse(raw["mode"]), currency=raw["currency"],
                         time_zone=raw.get("time_zone"), accounts=[a["customer_id"] for a in raw["accounts"]],
                         cells=cells, campaigns=camps, approver_tiers=raw["approver_tiers"],
                         recipients=raw["recipients"], no_campaign_quality_policy=raw.get("no_campaign_quality_policy", "T1"),
                         quality_sources=raw.get("quality_sources"), blackouts=raw.get("blackouts") or [],
                         activation=T.ActivationBlock(**raw.get("activation") or {}))


def _ctx(*, ga4: bool) -> T.ProductCtx:
    return T.ProductCtx(code=fakes.FAKE_CODE, name="Synthetic ZZ", accounts=[fakes.FAKE_ACCOUNT],
                        app_ids={fakes.FAKE_APP: T.Platform.ANDROID, fakes.FAKE_APP_IOS: T.Platform.IOS},
                        autopilot_enabled=True, quality_level=T.QualityLevel.CAMPAIGN if ga4 else T.QualityLevel.CELL,
                        ga4_dataset="fake_dataset" if ga4 else None, markets=["M1", "M2"])


def _quality_rows(path: Path) -> list[T.QualityRow]:
    out = []
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            out.append(T.QualityRow(
                cohort_date=date.fromisoformat(r["cohort_date"]), traffic_group=r["traffic_group"],
                campaign_id=r["campaign_id"], ad_group=r["ad_group"], country=r["country"], platform=r["platform"],
                app_version=r["app_version"], n=int(r["n"]), r1_users=int(r["r1_users"]), r3_users=int(r["r3_users"]),
                r7_users=int(r["r7_users"]), onboarding_users=int(r["onboarding_users"]),
                bounce_users=int(r["bounce_users"]), app_remove_d0_users=int(r["app_remove_d0_users"]),
                d0_active_events_median=float(r["d0_active_events_median"]),
                d0_engagement_ms_median=float(r["d0_engagement_ms_median"]),
                d0_sessions_median=float(r["d0_sessions_median"]), active_rule=r["active_rule"],
                extracted_at=r["extracted_at"]))
    return out


def _csv_sum(path: Path, cid: str, col: str) -> float:
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return sum(float(r[col] or 0) for r in csv.DictReader(fh) if r["campaign.id"] == cid)


def _check(res: T.IntegrityResult, cid: T.IntegrityCheckId) -> T.CheckResult:
    return next(c for c in res.checks if c.check == cid)


def _ga4_staleness(h, ctx, ctrl, pol, bundle, qrows) -> None:
    """Luật cũ/mới của bảng GA4 tuần (week_staleness_days = 5): T2–T5 đòi tuần TRƯỚC NỮA (thứ Năm lượt 10:00 chạy
    trước lượt kéo tuần 13:30), từ thứ Sáu đòi tuần vừa rồi; thiếu/thủng tuần bắt buộc → trượt, chỉ cho GIẢM."""
    ga4 = (T.IntegrityCheckId.GA4_RATIO, T.IntegrityCheckId.GA4_TABLES)

    def gate(as_of, rows):
        r = facts.integrity_gate(ctx, ctrl, pol, bundle, as_of=as_of, quality_rows=rows)
        cs = {c.check: c for c in r.checks}
        return r, cs

    def ok_on(as_of, rows):
        _r, cs = gate(as_of, rows)
        return all(cs[k].ok for k in ga4), cs[T.IntegrityCheckId.GA4_TABLES].numbers.get("week")

    upto_25 = [q for q in qrows if q.cohort_date <= date(2026, 10, 25)]     # chưa kéo tuần 26/10–01/11
    upto_18 = [q for q in qrows if q.cohort_date <= date(2026, 10, 18)]     # chưa kéo cả tuần 19/10–25/10
    for d, name in ((date(2026, 11, 2), "T2"), (date(2026, 11, 4), "T4"), (date(2026, 11, 5), "T5")):
        ok, wk = ok_on(d, upto_25)
        h.check(f"GA4 tuần — {name} {d:%d/%m}: tuần bắt buộc 19/10, chưa có 26/10 vẫn qua", ok
                and wk == date(2026, 10, 19), str(wk))
        ok, _ = ok_on(d, upto_18)
        h.check(f"GA4 tuần — {name} {d:%d/%m}: thiếu tuần 19/10 → trượt", not ok)
    ok, wk = ok_on(date(2026, 11, 5), qrows)
    h.check("GA4 tuần — T5 sau lượt kéo 13:30: chấm tuần mới 26/10", ok and wk == date(2026, 10, 26), str(wk))
    r, cs = gate(date(2026, 11, 6), upto_25)
    h.check("GA4 tuần — T6 06/11: thiếu tuần 26/10 → GA4_RATIO + GA4_TABLES trượt, chỉ GIẢM",
            not cs[ga4[0]].ok and not cs[ga4[1]].ok and r.allowed_directions == [T.Direction.DOWN]
            and "26/10–01/11" in cs[ga4[1]].detail, cs[ga4[1]].detail)
    ok, wk = ok_on(date(2026, 11, 6), qrows)
    h.check("GA4 tuần — T6 06/11: có tuần 26/10 → qua", ok and wk == date(2026, 10, 26), str(wk))
    holed = [q for q in qrows if q.cohort_date != date(2026, 11, 1)]
    ok, _ = ok_on(date(2026, 11, 6), holed)
    h.check("GA4 tuần — tuần bắt buộc thủng 1 ngày (CN) → trượt", not ok)
    ok, _ = ok_on(date(2026, 11, 13), qrows)
    h.check("GA4 tuần — T6 13/11: tuần 26/10 đã cũ (cần 02/11) → trượt", not ok)
    # GA4_RATIO tính trên CÙNG tuần T2–CN (Google install của tuần đó)
    _r, cs = gate(date(2026, 11, 6), qrows)
    rat = cs[ga4[0]].numbers.get("ratio") or {}
    g501 = sum(d.installs for d in bundle.days if d.campaign_id == "501"
               and date(2026, 10, 26) <= d.date <= date(2026, 11, 1))
    n501 = sum(q.n for q in qrows if q.traffic_group == "uac" and q.campaign_id == "501"
               and date(2026, 10, 26) <= q.cohort_date <= date(2026, 11, 1))
    h.check("GA4_RATIO = Σn GA4 ÷ install Google cùng tuần T2–CN", g501 > 0
            and abs(rat.get("501", -1) - round(n501 / g501, 4)) < 1e-9, f"{rat.get('501')} vs {n501}/{g501}")


def _only_fail(h: Harness, name: str, res: T.IntegrityResult, cid: T.IntegrityCheckId) -> None:
    failed = [c.check.value for c in res.checks if not c.ok]
    h.check(name, failed == [cid.value] and not res.passed and res.allowed_directions == [T.Direction.DOWN],
            f"trượt {failed}, passed={res.passed}")


def _cd(day: date, *, cid: str = "1", cost: float = 1000.0, inst: float = 100.0, tcpa: float = 10.5,
        budget: float = 1100.0, cell: str = fakes.CELL_M1, managed: bool = True, **kw: Any) -> T.CampaignDay:
    base = dict(date=day, customer_id=fakes.FAKE_ACCOUNT, campaign_id=cid, campaign_name=f"c{cid}",
                app_id=fakes.FAKE_APP, platform=T.Platform.ANDROID, cell=cell if managed else None, managed=managed,
                cost=cost, impressions=inst * 100, clicks=inst * 3, conversions=inst, installs=inst, install_share=1.0,
                status="ENABLED", bidding_strategy_type="TARGET_CPA", bidding_system_status="ENABLED",
                tcpa=tcpa, budget=budget, currency=fakes.FAKE_CURRENCY)
    base.update(kw)
    return T.CampaignDay(**base)


def _close(a: Any, b: float, tol: float = 1e-6) -> bool:
    return a is not None and abs(float(a) - b) <= tol * max(1.0, abs(b))


# ============================================================================ stats: đáp án tính tay
def _stats_known(h: Harness) -> None:
    h.check("cpi = chi ÷ install", _close(S.cpi(100, 10), 10.0))
    h.check("cpi install 0 → None", S.cpi(100, 0) is None)
    h.check("φ chuỗi hằng → sàn 1", S.dispersion_phi([10, 10, 10, 10]) == 1.0)
    h.check("φ [0,20,0,20] = 40/3", _close(S.dispersion_phi([0, 20, 0, 20]), 40.0 / 3.0))
    h.check("φ có kỳ vọng (Pearson χ² quanh kỳ vọng)", _close(S.dispersion_phi([12, 8], expected=[10, 10], floor=0.0), 0.8)
            and S.dispersion_phi([12, 8], expected=[10, 10]) == 1.0)
    ci = S.cpi_ci(1000, 100, 4.0, 1.28)
    h.check("CI80 = CPI·exp(±1,28·√(φ/n))", _close(ci.value, 10.0) and _close(ci.lo, 10 * math.exp(-0.256))
            and _close(ci.hi, 10 * math.exp(0.256)), str(ci))
    h.check("CI n=0 → rỗng", S.cpi_ci(10, 0, 1.0) == T.CI(None, None, None))
    h.check("z nhị thức", _close(S.binom_z(0.25, 0.30, 1000), -0.05 / math.sqrt(0.21 / 1000)))
    h.check("z có τ²", _close(S.binom_z(0.25, 0.30, 1000, 0.0001), -0.05 / math.sqrt(0.00021 + 0.0001)))
    h.check("z p0 ngoài (0,1) → None", S.binom_z(0.2, 0.0, 100) is None and S.binom_z(0.2, 0.3, 0) is None)
    h.check("τ² tuần đều → 0", S.between_week_var([0.3, 0.3, 0.3], [500, 500, 500]) == 0.0)
    h.check("τ² hai tuần lệch", _close(S.between_week_var([0.2, 0.4], [10**6, 10**6]), 0.02 - 0.21 / 10**6))
    h.check("Holm dừng ở bậc đầu không đạt",
            S.holm({"a": 0.01, "b": 0.04, "c": 0.03}) == {"a": True, "b": False, "c": False})
    h.check("Holm bác bỏ cả hai", S.holm({"a": 0.01, "b": 0.02}) == {"a": True, "b": True})
    h.check("norm_sf(1,96) ≈ 0,025", abs(S.norm_sf(1.96) - 0.025) < 1e-3)
    cs = S.cusum([-2.0] * 5)
    h.check("CUSUM báo ở bước 3 (S = 1,5/3/4,5)", cs["alarm"] and cs["at"] == 2 and _close(cs["max"], 7.5), str(cs))
    h.check("CUSUM phần dư 0 → im", not S.cusum([0.0] * 30)["alarm"])
    h.check("CUSUM phần dư dương → im (một phía giảm)", not S.cusum([3.0] * 30)["alarm"])
    h.check("z bền MAD", _close(S.robust_z(10, [1, 2, 3, 4, 5]), 7 / 1.4826))
    h.check("z bền MAD = 0 → None", S.robust_z(5, [3, 3, 3, 3]) is None and S.robust_z(5, [1, 2]) is None)
    h.check("ε ép −5% mất 8% → 1,6", _close(S.elasticity(-8, -5), 1.6))
    h.check("ε tăng +10% thêm 20% → 2", _close(S.elasticity(20, 10), 2.0))
    h.check("ε ΔtCPA 0 → None", S.elasticity(5, 0) is None and S.elasticity(None, 5) is None)
    h.check("mCPI kỳ vọng R5 (CPI 10, +10%, ε 2) = 16", _close(S.expected_mcpi_tcpa(10, 0.10, 2.0), 16.0))
    h.check("mCPI kỳ vọng ε 0 → ∞", math.isinf(S.expected_mcpi_tcpa(10, 0.1, 0.0)))
    m = S.mcpi(700, 70, 1400, 140, days_pre=7, days_post=7)
    sd = math.sqrt(210 / 49)
    h.check("mCPI không đối chứng = 10, CI delta", _close(m.value, 10.0) and _close(m.z_conv, 10 / sd)
            and _close(m.lo80, 10 - 1.28 * sd) and _close(m.hi80, 10 + 1.28 * sd) and m.usable
            and m.method == "pre_trend", str(m))
    m2 = S.mcpi(700, 70, 1400, 140, days_pre=7, days_post=7, ctrl_conv_ratio=1.5)
    h.check("mCPI trừ đối chứng = 20, z ≈ 2,03", _close(m2.value, 20.0) and m2.usable and m2.method == "control"
            and _close(m2.z_conv, 5 / math.sqrt((140 + 2.25 * 70) / 49)), str(m2))
    m3 = S.mcpi(700, 70, 1400, 140, days_pre=7, days_post=7, ctrl_conv_ratio=1.9)
    h.check("mCPI Δconv không ý nghĩa → không dùng", m3.value is not None and not m3.usable, str(m3))
    m4 = S.mcpi(700, 70, 1400, 50, days_pre=7, days_post=7)
    h.check("mCPI tăng chi mà mất volume → không dùng", not m4.usable and m4.value is not None and m4.value < 0)
    h.check("mCPI Δconv = 0 → None", S.mcpi(700, 70, 1400, 70, days_pre=7, days_post=7).value is None)
    h.check("MDE 100/ngày × 7 ngày, φ 1", _close(S.mde_rel(100, 7, 1.0), math.exp(2.12 * math.sqrt(2 / 700)) - 1))
    h.check("MDE 0 install → None", S.mde_rel(0, 7, 1.0) is None)
    h.check("CPR3 = chi ÷ (install × R3)", _close(S.cpr3(1000, 100, 0.2), 50.0) and S.cpr3(1, 0, 0.2) is None)
    h.check("phong bì giữa tháng", _close(S.envelope_day(60000, 20000, 25, 30), 1600.0))
    h.check("phong bì chặn dồn đầu tháng (1,10 × trần/ngày)", _close(S.envelope_day(60000, 0, 20, 30), 2200.0))
    h.check("phong bì có trần ngày", _close(S.envelope_day(60000, 0, 20, 30, daily_ceiling=1500), 1500.0))
    h.check("phong bì hết tiền → 0", S.envelope_day(60000, 70000, 10, 30) == 0.0)
    h.check("nhịp volume", _close(S.volume_pace(1000, 60000, 10, 0.5), 1000 / 3000))
    h.check("b = CPI14 ÷ tCPA", _close(S.binding_ratio(9.0, 10.0), 0.9))
    h.check("ngưỡng binding/slack",
            S.binding_state(0.92) == T.BindingState.BINDING and S.binding_state(0.87) == T.BindingState.SLACK
            and S.binding_state(0.90) == T.BindingState.MIDDLE and S.binding_state(None) == T.BindingState.UNKNOWN)
    h.check("U7", _close(S.u7(7000, [1100] * 7), 7000 / 7700) and S.u7(7000, [1100, None]) is None)
    h.check("chi kỳ vọng có bước tCPA chờ (chặn ở ngân sách)", _close(S.expected_spend(1000, 800, x=0.1, eps=2.0), 1000.0))
    h.check("chi kỳ vọng (1+x)^(1+ε)", _close(S.expected_spend(2000, 800, x=0.1, eps=2.0), 800 * 1.1 ** 3))
    h.check("chi kỳ vọng không bước = min(ngân sách, chi TB)", _close(S.expected_spend(700, 800), 700.0))
    h.check("φ gộp", _close(S.pooled_phi([(2.0, 100), (4.0, 300)]), 3.5))


def _stats_props(h: Harness) -> None:
    rng = random.Random(11)
    ok_contains, ok_mono_n, ok_mono_phi, ok_mcpi = True, True, True, True
    for _ in range(300):
        cost, n, phi = rng.uniform(10, 1e6), rng.randint(1, 5000), rng.uniform(1, 8)
        ci = S.cpi_ci(cost, n, phi)
        ok_contains &= ci.lo <= ci.value <= ci.hi
        wider = S.cpi_ci(cost * 2, n * 2, phi)
        ok_mono_n &= (wider.hi / wider.lo) <= (ci.hi / ci.lo) + 1e-12
        ok_mono_phi &= (S.cpi_ci(cost, n, phi * 1.5).hi or 0) >= ci.hi
        m = S.mcpi(rng.uniform(100, 1e4), rng.randint(5, 500), rng.uniform(100, 1e4), rng.randint(5, 500),
                   days_pre=7, days_post=7, ctrl_conv_ratio=rng.choice([None, rng.uniform(0.7, 1.3)]),
                   phi=rng.uniform(1, 5))
        if m.value is not None:
            ok_mcpi &= m.lo80 <= m.value <= m.hi80
    h.check("tính chất: CI80 luôn chứa CPI", ok_contains)
    h.check("tính chất: nhiều install hơn → CI hẹp hơn", ok_mono_n)
    h.check("tính chất: φ lớn hơn → CI rộng hơn", ok_mono_phi)
    h.check("tính chất: CI mCPI chứa điểm", ok_mcpi)
    xs = [S.expected_mcpi_tcpa(10, x / 100, 2.0) for x in range(1, 30)]
    h.check("tính chất: mCPI kỳ vọng tăng theo bước tCPA", all(a < b for a, b in zip(xs, xs[1:])))
    mdes = [S.mde_rel(ipd, 7, 2.0) for ipd in (10, 50, 100, 500)]
    h.check("tính chất: MDE giảm khi volume tăng", all(a > b for a, b in zip(mdes, mdes[1:])))
    zs = [abs(S.binom_z(0.25, 0.30, 1000, t)) for t in (0, 1e-5, 1e-4, 1e-3)]
    h.check("tính chất: τ² lớn hơn → |z| nhỏ hơn", all(a > b for a, b in zip(zs, zs[1:])))


def _regime(h: Harness) -> None:
    pol = _policy()
    R = T.CellRegime
    h.check("B 0,80 → SCALE", S.regime(0.80, None, policy=pol) == R.SCALE)
    h.check("B 0,90 → NEUTRAL", S.regime(0.90, None, policy=pol) == R.NEUTRAL)
    h.check("B 0,96 → CPI_DOWN", S.regime(0.96, None, policy=pol) == R.CPI_DOWN)
    h.check("REPAIR đè khi CPI7_lo80 ô > KPI", S.regime(0.5, R.SCALE, cpi7_lo80=11, kpi=10, policy=pol) == R.REPAIR)
    h.check("trễ: đang SCALE, B 0,86 vẫn SCALE", S.regime(0.86, R.SCALE, policy=pol) == R.SCALE)
    h.check("trễ: đang SCALE, B 0,89 → NEUTRAL", S.regime(0.89, R.SCALE, policy=pol) == R.NEUTRAL)
    h.check("trễ: đang NEUTRAL, B 0,84 vẫn NEUTRAL", S.regime(0.84, R.NEUTRAL, policy=pol) == R.NEUTRAL)
    h.check("trễ: đang NEUTRAL, B 0,81 → SCALE", S.regime(0.81, R.NEUTRAL, policy=pol) == R.SCALE)
    h.check("trễ: đang CPI_DOWN, B 0,93 vẫn CPI_DOWN", S.regime(0.93, R.CPI_DOWN, policy=pol) == R.CPI_DOWN)
    h.check("hết phong bì (B None, phong bì 0) → CPI_DOWN", S.regime(None, R.SCALE, envelope=0.0) == R.CPI_DOWN)
    for lo, hi, name in ((0.84, 0.86, "quanh 0,85"), (0.94, 0.96, "quanh 0,95")):
        prev, flips = None, 0
        seq = [lo, hi] * 15
        for b in seq:
            cur = S.regime(b, prev, policy=pol)
            if prev is not None and cur != prev:
                flips += 1
            prev = cur
        h.check(f"dải trễ không dao động {name}", flips == 0, f"đổi {flips} lần")


def _campaign_cell(h: Harness) -> None:
    pol = _policy()
    days = [_cd(AS_OF - timedelta(days=i)) for i in range(1, 41)]
    m = S.campaign_metrics(days, as_of=AS_OF, policy=pol, platform=T.Platform.ANDROID)
    h.check("cửa sổ kết thúc D-2 (Android)", m.window_end == AS_OF - timedelta(days=2))
    h.check("CPI7 = 10, install7 = 700, φ sàn 1", _close(m.cpi7.value, 10.0) and m.installs7 == 700 and m.phi == 1.0)
    h.check("CI80 camp = công thức", _close(m.cpi7.lo, 10 * math.exp(-1.28 * math.sqrt(1 / 700))))
    h.check("b = 10/10,5 → BINDING", _close(m.binding_b, 10 / 10.5) and m.binding == T.BindingState.BINDING)
    h.check("U7 = 7000/7700 ≥ 0,90 → LIMITED", _close(m.u7, 7000 / 7700) and m.budget_state == T.BudgetState.LIMITED)
    h.check("ε prior 2, nguồn prior", m.eps_hat == 2.0 and m.eps_source == "prior")
    h.check("chi kỳ vọng = min(ngân sách, chi TB 7)", _close(m.expected_spend, 1000.0))
    h.check("install/ngày 100, MDE có", _close(m.installs_per_day, 100.0) and m.mde_rel is not None)
    mi = S.campaign_metrics(days, as_of=AS_OF, policy=pol, platform=T.Platform.IOS)
    h.check("cửa sổ iOS D-4", mi.window_end == AS_OF - timedelta(days=4))
    mem = T.CampaignMemory(campaign_id="1", eps_samples=[1.0, 3.0, 2.5])
    h.check("ε từ bộ nhớ camp (trung vị)", S.campaign_metrics(days, as_of=AS_OF, policy=pol, platform=T.Platform.ANDROID,
                                                              memory=mem).eps_source == "campaign")
    h.check("ε gộp khi camp chưa có mẫu", S.campaign_metrics(days, as_of=AS_OF, policy=pol, platform=T.Platform.ANDROID,
                                                            pooled_eps=1.7).eps_hat == 1.7)
    # bước tCPA chờ hiệu lực: tCPA 10 → 11 ba ngày cuối
    d2 = [_cd(AS_OF - timedelta(days=i), tcpa=11.0 if i <= 3 else 10.0, budget=5000) for i in range(1, 41)]
    m2 = S.campaign_metrics(d2, as_of=AS_OF, policy=pol, platform=T.Platform.ANDROID)
    h.check("chi kỳ vọng nhân (1+x)^(1+ε) khi có bước tCPA", _close(m2.expected_spend, 1000 * 1.1 ** 3), str(m2.expected_spend))
    # learning
    d3 = [_cd(AS_OF - timedelta(days=i), bidding_system_status="LEARNING_NEW" if i <= 4 else "ENABLED")
          for i in range(1, 41)]
    m3 = S.campaign_metrics(d3, as_of=AS_OF, policy=pol, platform=T.Platform.ANDROID)
    h.check("learning + số ngày learning", m3.learning and m3.learning_days == 4)
    # φ đo được với chuỗi phân tán
    rng = random.Random(3)
    d4 = [_cd(AS_OF - timedelta(days=i), inst=float(rng.choice([40, 160]))) for i in range(1, 41)]
    m4 = S.campaign_metrics(d4, as_of=AS_OF, policy=pol, platform=T.Platform.ANDROID)
    h.check("φ > 1 với chuỗi quá phân tán", m4.phi > 5, str(m4.phi))
    h.check("không dữ liệu → None, không ném", S.campaign_metrics([], as_of=AS_OF, policy=pol,
                                                                   platform=T.Platform.ANDROID).cpi7.value is None)

    # ô: tháng 11 (30 ngày), as_of 06/11 → đã qua 5 ngày, còn 25
    cell = _control(fakes.sample_control()).cells[fakes.CELL_M1]
    plan = cell.month_plan("2026-11")
    month_days = [_cd(date(2026, 11, d)) for d in range(1, 6)]
    unm = [_cd(AS_OF - timedelta(days=i), cid="9", cost=300.0, inst=30.0, managed=False) for i in range(1, 8)]
    cm = S.cell_metrics(cell, plan, {"1": m}, unm, month_days, as_of=AS_OF, policy=pol)
    env = min((60000 - 6500) / 25, 1.1 * 60000 / 30)
    h.check("chi MTD gồm tải cố định trong tháng", _close(cm.spend_mtd, 6500.0), str(cm.spend_mtd))
    h.check("phong bì ngày ô", _close(cm.envelope_day, env), str(cm.envelope_day))
    h.check("tải cố định = chi 7 ngày camp người ÷ 7", _close(cm.unmanaged_load, 300.0))
    h.check("B = (chi kỳ vọng + tải cố định) ÷ phong bì", _close(cm.b_ratio, (1000 + 300) / env))
    h.check("nhịp volume trên ngày đã chín", _close(cm.pace, 520 / (60000 / 10 * 4 / 30)), str(cm.pace))
    h.check("dự phóng tháng", _close(cm.projected_month_spend, 6500 + 1300 * 25))
    h.check("ô có CPI7_lo80/CPI14_hi80", cm.cpi7_lo80 is not None and cm.cpi14_hi80 is not None and cm.valid)
    cm0 = S.cell_metrics(cell, None, {"1": m}, unm, month_days, as_of=AS_OF, policy=pol)
    h.check("thiếu kế hoạch tháng → ô INVALID", not cm0.valid and cm0.b_ratio is None and cm0.invalid_reason)


# ============================================================================ facts: dòng thời gian + lineage
def _timeline_pure(h: Harness) -> None:
    tz = timezone(timedelta(hours=7))
    d1, d2, d3 = date(2026, 11, 1), date(2026, 11, 2), date(2026, 11, 3)

    def snap(cid, tcpa):
        return {"campaign.id": cid, "campaign.targetCpa.targetCpaMicros": tcpa, "campaignBudget.amountMicros": 500,
                "campaign.status": "ENABLED", "label_names": "", "campaign.appCampaignSetting.biddingStrategyGoalType": "G",
                "campaign.biddingStrategyType": "TARGET_CPA"}
    snaps = {d1: [snap("1", 10)], d2: [snap("1", 10)], d3: [snap("1", 12)]}
    ev = T.ChangeEventRow(ts=datetime.combine(d2, time(14), tzinfo=tz), customer_id=fakes.FAKE_ACCOUNT, campaign_id="1",
                          resource_type="CAMPAIGN", operation="UPDATE", client_type="GOOGLE_ADS_WEB_CLIENT",
                          user_hash="h", is_bot=False, changed_fields="target_cpa.target_cpa_micros", old_tcpa=10.0,
                          new_tcpa=12.0, change_event="ce1")
    tl = facts.settings_timeline(snaps, [ev], None, [], account_tz="Etc/GMT-7")
    h.check("dòng thời gian: một mốc change_event người, snapshot không đếm trùng",
            len(tl) == 1 and tl[0].source == "change_event" and tl[0].actor_kind == "human" and tl[0].after == 12.0,
            str([(x.source, x.field, x.after) for x in tl]))
    vals = [facts.value_on_day("target_cpa", "1", d, snaps, tl, tz) for d in (d1, d2, d3)]
    h.check("giá trị theo ngày (cuối ngày) 10 → 12 → 12", vals == [10.0, 12.0, 12.0], str(vals))
    tl2 = facts.settings_timeline(snaps, [], None, [], account_tz="Etc/GMT-7")
    h.check("chênh snapshot không ai giải thích → mốc 'unknown'",
            len(tl2) == 1 and tl2[0].source == "snapshot" and tl2[0].actor_kind == "unknown")
    bot_ev = dataclasses.replace(ev, is_bot=True, client_type="GOOGLE_ADS_API")
    led = [{"event": "EXECUTED", "ts": datetime.combine(d2, time(7), tzinfo=timezone.utc).isoformat(),
            "campaign_id": "1", "field": "target_cpa", "before": 10.0, "after": 12.0}]
    tl3 = facts.settings_timeline(snaps, [bot_ev], led, [fakes.FAKE_BOT], account_tz="Etc/GMT-7")
    h.check("sổ trùng change_event của bot → không nhân đôi", len(tl3) == 1 and tl3[0].actor_kind == "bot")
    tl4 = facts.settings_timeline(snaps, [], led, [fakes.FAKE_BOT], account_tz="Etc/GMT-7")
    h.check("sổ (bot) là mốc khi chưa có change_event", len(tl4) == 1 and tl4[0].source == "ledger"
            and tl4[0].ts.utcoffset() == timedelta(hours=7))
    rawc = fakes.sample_control()
    rawc["campaigns"][1]["replaces"] = ["499"]
    lin = facts.lineage(_control(rawc))
    h.check("lineage replaces", lin.get("502") == "499" and lin.get("499") == "499" and lin.get("501") == "501", str(lin))
    rawc["campaigns"][0]["replaces"] = ["502"]
    rawc["campaigns"][1]["replaces"] = ["501"]
    h.raises("lineage vòng lặp → ConfigError", T.ConfigError, facts.lineage, _control(rawc))


# ============================================================================ facts trên gốc giả
def _facts_root(h: Harness, tmp: Path) -> None:
    pol = _policy()
    with fakes.fake_root(tmp / "r1") as fr:
        sc = fakes.make_scenario(fr)
        ctrl = _control(fakes.sample_control())
        ctx = _ctx(ga4=True)
        # file nhiễu: _adhoc + tên mang mã sản phẩm khác — không được đọc
        adhoc = fr.gads_dir() / "_adhoc" / sc.files["campaign_daily"][0].name
        adhoc.parent.mkdir(parents=True, exist_ok=True)
        adhoc.write_text(sc.files["campaign_daily"][0].read_text(encoding="utf-8-sig"), encoding="utf-8")
        ca_hdr = ["conversionAction.resourceName", "conversionAction.status", "conversionAction.type",
                  "conversionAction.category", "conversionAction.countingType", "conversionAction.id",
                  "conversionAction.name", "conversionAction.clickThroughLookbackWindowDays"]
        ca_rows = [{"conversionAction.resourceName": fakes.INSTALL_ACTION, "conversionAction.status": "ENABLED",
                    "conversionAction.type": "GOOGLE_PLAY_DOWNLOAD", "conversionAction.category": "DOWNLOAD",
                    "conversionAction.countingType": "ONE_PER_CLICK", "conversionAction.id": "7001",
                    "conversionAction.name": "installs", "conversionAction.clickThroughLookbackWindowDays": 30},
                   {"conversionAction.resourceName": fakes.INAPP_ACTION, "conversionAction.status": "ENABLED",
                    "conversionAction.type": "FIREBASE_ANDROID_CUSTOM", "conversionAction.category": "DEFAULT",
                    "conversionAction.countingType": "MANY_PER_CLICK", "conversionAction.id": "7002",
                    "conversionAction.name": "d1_return", "conversionAction.clickThroughLookbackWindowDays": 90}]
        ca_file = fakes.gads_file(fr, "conversion_action", AS_OF.isoformat())   # bản `--by-app` của chính ngày
        fakes._write_csv(ca_file, ca_rows, ca_hdr)
        # geo_daily: nước mục tiêu AQ (2010), ngoài mục tiêu AF (2004)
        geo_rows = []
        for i in range(1, 8):
            dd = (AS_OF - timedelta(days=i)).isoformat()
            for crit, cost in (("2010", 90.0), ("2004", 10.0)):
                geo_rows.append({"campaign.resourceName": f"customers/{fakes.FAKE_ACCOUNT}/campaigns/501",
                                 "campaign.name": "x", "campaign.id": "501", "metrics.costMicros": cost,
                                 "metrics.impressions": 1, "segments.date": dd,
                                 "geographicView.resourceName": f"customers/{fakes.FAKE_ACCOUNT}/geographicViews/"
                                                                f"{crit}~LOCATION_OF_PRESENCE",
                                 "geographicView.countryCriterionId": crit, "app_id": fakes.FAKE_APP})
        fakes._write_csv(fakes.gads_file(fr, "geo_daily", f"{AS_OF - timedelta(days=7)}_{AS_OF - timedelta(days=1)}"),
                         geo_rows)
        bundle = facts.load_facts(ctx, ctrl, pol, as_of=AS_OF, bot_identities=[fakes.FAKE_BOT])
        h0 = facts.conv_action_hash(bundle)
        h.check("băm conv_action giữ nguyên khi bundle bị sao chép", facts.conv_action_hash(
            dataclasses.replace(bundle)) == h0 and bundle.sources["conversion_action"])
        ca_rows[0]["conversionAction.countingType"] = "MANY_PER_CLICK"
        fakes._write_csv(ca_file, ca_rows, ca_hdr)
        h.check("đổi counting của action install → băm đổi", facts.conv_action_hash(
            facts.load_facts(ctx, ctrl, pol, as_of=AS_OF)) != h0)
        ca_rows[0]["conversionAction.countingType"] = "ONE_PER_CLICK"
        fakes._write_csv(ca_file, ca_rows, ca_hdr)
        ctrl_geo = copy.deepcopy(ctrl)
        ctrl_geo.cells[fakes.CELL_M1].countries = ["AQ"]
        geo = facts.load_geo(ctx, ctrl_geo, as_of=AS_OF, days=7)
        h.check("geo: chi ngoài nước mục tiêu 10%", "501" in geo and _close(geo["501"]["offgeo_share"], 0.10),
                str(geo.get("501")))
        cids = {d.campaign_id for d in bundle.days}
        h.check("lọc camp app sản phẩm khác (601)", "601" not in cids and {"501", "502", "503", "509"} <= cids, str(cids))
        d509 = [d for d in bundle.days if d.campaign_id == "509"]
        h.check("camp người quản (509) = tải cố định", d509 and all(not d.managed and d.cell is None for d in d509))
        d501 = [d for d in bundle.days if d.campaign_id == "501"]
        h.check("camp được quản gắn ô", all(d.managed and d.cell == fakes.CELL_M1 for d in d501))
        csv_cost = _csv_sum(sc.files["campaign_daily"][0], "501", "metrics.costMicros")
        h.check("metrics.costMicros KHÔNG chia lại (khớp CSV)", _close(sum(d.cost for d in d501), csv_cost)
                and csv_cost > 1e4, f"{sum(d.cost for d in d501)} vs {csv_cost}")
        h.check("không đọc _adhoc (chỉ một bản số)", len(bundle.sources["campaign_daily"]) == 1
                and "_adhoc" not in bundle.sources["campaign_daily"][0])
        inst_csv = 0.0
        with open(sc.files["campaign_conv_action_daily"][0], encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                if r["campaign.id"] == "501" and r["segments.conversionActionCategory"] == "DOWNLOAD":
                    inst_csv += float(r["metrics.conversions"])
        h.check("installs = chỉ action DOWNLOAD", _close(sum(d.installs for d in d501), inst_csv))
        shares = [d.install_share for d in d501 if d.install_share]
        h.check("install_share ≈ 0,995", shares and all(0.98 < s <= 1.0 for s in shares), str(shares[:3]))
        h.check("tCPA/ngân sách theo snapshot (đơn vị tiền)", d501[-1].tcpa == 9.5 and d501[-1].budget == 1500.0)
        h.check("snapshot hôm nay + dữ liệu tới D-1", bundle.settings_snapshot_date == AS_OF
                and bundle.data_through == AS_OF - timedelta(days=1))
        by_date = {d.date: d for d in d501}
        h.check("ngày chín: D-2 chín, D-1 chưa", by_date[AS_OF - timedelta(days=2)].settled
                and not by_date[AS_OF - timedelta(days=1)].settled)
        tl503 = [x for x in bundle.timeline if x.campaign_id == "503" and x.field == "daily_budget"]
        h.check("dòng thời gian: người đổi ngân sách 503", tl503 and tl503[0].actor_kind == "human"
                and tl503[0].after == 400.0 and tl503[0].user_hash and "@" not in json.dumps(T.to_jsonable(tl503)))
        h.check("cờ human_change đúng ngày", any(d.human_change and d.date == AS_OF - timedelta(days=5)
                                                  for d in bundle.days if d.campaign_id == "503"))
        h.check("change_event không giữ email", all("@" not in e.user_hash for e in bundle.change_events)
                and bundle.change_events and len(bundle.change_events[0].user_hash) == 64)
        h.check("network cấp camp có installs", any(n.installs for n in facts.network_days(bundle, "501")))
        h.check("bundle JSON hoá được", bool(T.canonical_json(bundle)))
        h.check("find_files khớp đúng mã + tài khoản", len(facts.find_files("ZZ", "campaign_settings",
                                                                             [fakes.FAKE_ACCOUNT])) == 14)
        # chỉ số trên dữ liệu thật của kịch bản
        m501 = S.campaign_metrics(facts.campaign_days(bundle, "501", settled_only=False), as_of=AS_OF, policy=pol,
                                  platform=T.Platform.ANDROID)
        m502 = S.campaign_metrics(facts.campaign_days(bundle, "502", settled_only=False), as_of=AS_OF, policy=pol,
                                  platform=T.Platform.ANDROID)
        h.check("501 binding (CPI≈9, tCPA 9,5)", m501.binding == T.BindingState.BINDING, str(m501.binding_b))
        h.check("502 giới hạn ngân sách (U7 ≥ 0,90)", m502.budget_state == T.BudgetState.LIMITED, str(m502.u7))

        # ---------- cổng toàn vẹn: bản sạch qua đủ 10 phép
        qrows = _quality_rows(sc.files["uac_quality"][0])
        res = facts.integrity_gate(ctx, ctrl, pol, bundle, as_of=AS_OF, quality_rows=qrows)
        h.check("cổng toàn vẹn: đủ 10 phép", {c.check for c in res.checks} == set(T.IntegrityCheckId))
        h.check("cổng toàn vẹn sạch → qua", res.passed and T.Direction.UP in res.allowed_directions,
                str([(c.check.value, c.detail) for c in res.checks if not c.ok]))
        # từng fixture trượt đúng chỗ
        _only_fail(h, "fixture CURRENCY", facts.integrity_gate(ctx, ctrl, pol, bundle, as_of=AS_OF, quality_rows=qrows,
                                                                live_currency="ABC"), T.IntegrityCheckId.CURRENCY)
        r = facts.integrity_gate(ctx, ctrl, pol, bundle, as_of=AS_OF, quality_rows=qrows, prev_conv_action_hash="0" * 64)
        _only_fail(h, "fixture CONV_ACTION_HASH", r, T.IntegrityCheckId.CONV_ACTION_HASH)
        h.check("conv_action đổi → cờ conv_action_changed", r.conv_action_changed)
        same = facts.integrity_gate(ctx, ctrl, pol, bundle, as_of=AS_OF, quality_rows=qrows,
                                    prev_conv_action_hash=facts.conv_action_hash(bundle))
        h.check("băm conv_action ổn định giữa hai lượt", same.passed)
        # GA4_RATIO theo chế độ (LuongTD 12/11/2026): tuyệt đối = dải chặn; tương quan (mặc định) = chỉ chặn khi tỉ lệ sụt
        # so với nền của chính camp. Tuần chấm của thứ Sáu 06/11 = T2 26/10–CN 01/11.
        wk = date(2026, 10, 26)
        half = [dataclasses.replace(q, n=q.n // 2) if q.traffic_group == "uac" else q for q in qrows]
        pol_abs = _policy()
        pol_abs.params["integrity"]["ga4_ratio_mode"] = "absolute"
        _only_fail(h, "fixture GA4_RATIO (tuyệt đối: tỉ lệ ½ ngoài dải)",
                   facts.integrity_gate(ctx, ctrl, pol_abs, bundle, as_of=AS_OF, quality_rows=half),
                   T.IntegrityCheckId.GA4_RATIO)
        h.check("GA4_RATIO tương quan: tỉ lệ ½ ổn định mọi tuần → qua",
                _check(facts.integrity_gate(ctx, ctrl, pol, bundle, as_of=AS_OF, quality_rows=half),
                       T.IntegrityCheckId.GA4_RATIO).ok)
        sunk = [dataclasses.replace(q, n=max(1, int(q.n * 0.3)))
                if q.traffic_group == "uac" and q.campaign_id == "502" and wk <= q.cohort_date <= wk + timedelta(days=6)
                else q for q in qrows]
        _only_fail(h, "fixture GA4_RATIO (tương quan: camp 502 sụt dưới 0,5 × nền của chính nó)",
                   facts.integrity_gate(ctx, ctrl, pol, bundle, as_of=AS_OF, quality_rows=sunk),
                   T.IntegrityCheckId.GA4_RATIO)
        # GA4 kéo theo TUẦN: mỏng tuần chấm (organic) → chỉ GA4_TABLES
        thin = [dataclasses.replace(q, n=max(1, q.n // 5))
                if q.traffic_group != "uac" and wk <= q.cohort_date <= wk + timedelta(days=6) else q for q in qrows]
        _only_fail(h, "fixture GA4_TABLES", facts.integrity_gate(ctx, ctrl, pol, bundle, as_of=AS_OF, quality_rows=thin),
                   T.IntegrityCheckId.GA4_TABLES)
        _ga4_staleness(h, ctx, ctrl, pol, bundle, qrows)
        nosnap = dataclasses.replace(bundle, settings_snapshot_date=AS_OF - timedelta(days=1))
        _only_fail(h, "fixture SETTINGS_TODAY", facts.integrity_gate(ctx, ctrl, pol, nosnap, as_of=AS_OF,
                                                                      quality_rows=qrows), T.IntegrityCheckId.SETTINGS_TODAY)
        # sản phẩm không GA4: CELL_USER_ADS qua khi `User Ads` khớp, trượt khi lệch > 5%
        ctx_n = _ctx(ga4=False)
        w_end = AS_OF - timedelta(days=2)
        w_start = w_end - timedelta(days=6)
        g = {c: sum(d.installs for d in bundle.days if d.managed and d.cell == c and w_start <= d.date <= w_end)
             for c in ctrl.cells}
        bm = Path(fr.product_dir()) / "Raw Data" / "Business Metrics" / "2026"
        bm.mkdir(parents=True, exist_ok=True)
        import product
        import registry
        tok = {k.lower(): v for k, v in registry.platform_source_map().items()}
        for c, cell in ctrl.cells.items():
            per_day = g[c] / 7.0
            name = f"{product.file_prefix(ctx_n.code)}busMetrics_{cell.market}_{tok[cell.platform.value.lower()]}_2026.csv"
            with open(bm / name, "w", encoding="utf-8", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(["Date", "User Ads", "User Organic"])
                for i in range(7):
                    w.writerow([(w_start + timedelta(days=i)).isoformat(), per_day, 10])
        rn = facts.integrity_gate(ctx_n, ctrl, pol, bundle, as_of=AS_OF)
        h.check("không GA4: `User Ads` BusMetrics khớp → qua", rn.passed,
                str([(c.check.value, c.detail) for c in rn.checks if not c.ok]))
        _only_fail(h, "fixture CELL_USER_ADS", facts.integrity_gate(ctx_n, ctrl, pol, bundle, as_of=AS_OF,
                                                                     user_ads={c: v * 1.2 for c, v in g.items()}),
                   T.IntegrityCheckId.CELL_USER_ADS)
        # độ phủ / change_event cắt cụt (ghi lại sổ độ phủ rồi nạp lại)
        fakes.write_coverage(fr, "ZZ", sc.start, sc.end, AS_OF, complete=False)
        b2 = facts.load_facts(ctx, ctrl, pol, as_of=AS_OF, bot_identities=[fakes.FAKE_BOT])
        _only_fail(h, "fixture DAILY_COVERAGE", facts.integrity_gate(ctx, ctrl, pol, b2, as_of=AS_OF, quality_rows=qrows),
                   T.IntegrityCheckId.DAILY_COVERAGE)
        fakes.write_coverage(fr, "ZZ", sc.start, sc.end, AS_OF, truncated=["CAMPAIGN_BUDGET"])
        b3 = facts.load_facts(ctx, ctrl, pol, as_of=AS_OF, bot_identities=[fakes.FAKE_BOT])
        _only_fail(h, "fixture CHANGE_EVENTS_TODAY", facts.integrity_gate(ctx, ctrl, pol, b3, as_of=AS_OF,
                                                                           quality_rows=qrows),
                   T.IntegrityCheckId.CHANGE_EVENTS_TODAY)
        fakes.write_coverage(fr, "ZZ", sc.start, sc.end, AS_OF)
        # xoá snapshot hôm nay trên đĩa → SETTINGS_TODAY trượt qua đường đọc file
        today = fakes.gads_file(fr, "campaign_settings", AS_OF.isoformat())
        today.unlink()
        b4 = facts.load_facts(ctx, ctrl, pol, as_of=AS_OF, bot_identities=[fakes.FAKE_BOT])
        h.check("thiếu file snapshot hôm nay → SETTINGS_TODAY trượt",
                not _check(facts.integrity_gate(ctx, ctrl, pol, b4, as_of=AS_OF, quality_rows=qrows),
                           T.IntegrityCheckId.SETTINGS_TODAY).ok)
        # file chồng ngày: bản kéo lại (cùng ngày cuối, ghi sau) thắng cho 3 ngày cuối, không cộng trùng
        main_f = sc.files["campaign_daily"][0]
        with open(main_f, encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.DictReader(fh))
        tail_start = sc.end - timedelta(days=2)
        tail = [dict(r, **{"metrics.costMicros": float(r["metrics.costMicros"]) * 2}) for r in rows
                if date.fromisoformat(r["segments.date"]) >= tail_start]
        newer = fakes.gads_file(fr, "campaign_daily", f"{tail_start}_{sc.end}")
        fakes._write_csv(newer, tail, list(rows[0].keys()))
        os.utime(newer, (_time.time() + 60, _time.time() + 60))
        b5 = facts.load_facts(ctx, ctrl, pol, as_of=AS_OF, bot_identities=[fakes.FAKE_BOT])
        exp = sum(float(r["metrics.costMicros"]) * (2 if date.fromisoformat(r["segments.date"]) >= tail_start else 1)
                  for r in rows if r["campaign.id"] == "501")
        h.check("file kéo lại mới hơn thắng ngày nó phủ, không cộng trùng",
                _close(sum(d.cost for d in b5.days if d.campaign_id == "501"), exp))
        # KHÔNG MƯỢN: sản phẩm YY không có file của chính nó → DataError, không đọc nhà ZZ
        ctx_yy = T.ProductCtx(code="YY", name="Synthetic YY", accounts=[fakes.FAKE_ACCOUNT],
                              app_ids={fakes.FAKE_OTHER_APP: T.Platform.ANDROID})
        ctrl_yy = dataclasses.replace(ctrl, product="YY", campaigns={})
        h.raises("KHÔNG MƯỢN: YY thiếu campaign_daily → DataError", T.DataError, facts.load_facts, ctx_yy, ctrl_yy, pol,
                 as_of=AS_OF)

    # ---------- gốc 2: install action < 98% + chuỗi replaces
    with fakes.fake_root(tmp / "r2") as fr:
        specs = fakes.default_campaign_specs()
        specs[0].install_share = 0.90
        specs.append(fakes.CampaignSpec("499", "ZZ_M1_and_499_old", cell=None, installs_per_day=10, cpi=9.0, budget=200))
        sc = fakes.make_scenario(fr, specs=specs, with_productperf=False)
        rawc = fakes.sample_control()
        rawc["campaigns"][1]["replaces"] = ["499"]
        ctrl = _control(rawc)
        ctx = _ctx(ga4=True)
        b = facts.load_facts(ctx, ctrl, pol, as_of=AS_OF, bot_identities=[fakes.FAKE_BOT])
        qrows = _quality_rows(sc.files["uac_quality"][0])
        r = facts.integrity_gate(ctx, ctrl, pol, b, as_of=AS_OF, quality_rows=qrows)
        ia = _check(r, T.IntegrityCheckId.INSTALL_ACTION)
        h.check("fixture INSTALL_ACTION: 501 install 90% → trượt", not ia.ok and "501" in ia.detail and not r.passed,
                ia.detail)
        d = AS_OF - timedelta(days=3)
        merged = [x for x in facts.campaign_days(b, "502") if x.date == d]
        raw = [x for x in b.days if x.date == d and x.campaign_id in ("499", "502")]
        h.check("campaign_days nối chuỗi replaces (cộng 499 + 502 theo ngày)",
                len(merged) == 1 and _close(merged[0].cost, sum(x.cost for x in raw)) and merged[0].campaign_id == "502")
        h.check("lineage_root gắn vào dòng", all(x.lineage_root == "499" for x in b.days if x.campaign_id in ("499", "502")))
        h.check("không nối chuỗi khi follow_lineage=False",
                all(x.campaign_id == "502" for x in facts.campaign_days(b, "502", follow_lineage=False)))

    # ---------- gốc 3: cả app 0 conversion mà vẫn chi
    with fakes.fake_root(tmp / "r3") as fr:
        specs = fakes.default_campaign_specs()
        for s in specs:
            if s.app_id == fakes.FAKE_APP:
                s.zero_conv_last_days = 1
        sc = fakes.make_scenario(fr, specs=specs, with_productperf=False)
        ctrl = _control(fakes.sample_control())
        ctx = _ctx(ga4=True)
        b = facts.load_facts(ctx, ctrl, pol, as_of=AS_OF, bot_identities=[fakes.FAKE_BOT])
        r = facts.integrity_gate(ctx, ctrl, pol, b, as_of=AS_OF, quality_rows=_quality_rows(sc.files["uac_quality"][0]))
        _only_fail(h, "fixture APP_ZERO_CONV", r, T.IntegrityCheckId.APP_ZERO_CONV)
        h.check("app 0 conversion → cờ app_zero_conv", r.app_zero_conv)


def _budget_v3(h: Harness) -> None:
    """SPEC v3 §B.3: U7 chỉ đếm ngày có dữ liệu; chuỗi ngày + bước ngân sách; phản ứng chi; tiền lệ CPI biên (bỏ bước
    của bot, lần không mua thêm được tính vô hạn); trần mềm từ lịch sử; CPI biên ngầm định; giữ chỗ phong bì test."""
    pol = _policy()
    # U7: 7 ngày lịch nhưng 2 ngày cuối chưa về dữ liệu → chỉ 5 ngày vào cả tử lẫn mẫu (bản cũ: 5000 ÷ 7700)
    rows = [_cd(AS_OF - timedelta(days=i)) for i in range(3, 41)]
    m = S.campaign_metrics(rows, as_of=AS_OF, policy=pol, platform=T.Platform.ANDROID)
    h.check("U7 chỉ đếm ngày có dữ liệu (5000 ÷ 5500, không ÷ 7700) — sửa lỗi U7", _close(m.u7, 5000 / 5500)
            and m.extra.get("u7_days") == 5 and m.budget_state == T.BudgetState.LIMITED, str((m.u7, m.extra.get("u7_days"))))
    rows_nb = [_cd(AS_OF - timedelta(days=i), budget=None) for i in range(1, 10)]
    h.check("U7: ngày thiếu ngân sách không vào mẫu → không có U7",
            S.campaign_metrics(rows_nb, as_of=AS_OF, policy=pol, platform=T.Platform.ANDROID).u7 is None)
    # chuỗi ngày + bước ngân sách (mọi người đổi)
    end = AS_OF - timedelta(days=1)
    d = [_cd(end - timedelta(days=i), cost=900.0, inst=90.0, budget=1000.0 if i >= 5 else 1200.0) for i in range(30)]
    pts = S.budget_points(d, until=end)
    h.check("budget_points gộp theo ngày, tới hết `until`", len(pts) == 30 and pts[-1].day == end
            and _close(pts[-1].budget, 1200.0) and _close(pts[0].conversions, 90.0))
    st = S.budget_steps(pts)
    h.check("budget_steps: ngày đầu của mức mới + trước / sau", st == [(end - timedelta(days=4), 1000.0, 1200.0)], str(st))
    d2 = ([_cd(end - timedelta(days=i), cost=980.0, budget=1000.0) for i in range(10, 4, -1)]
          + [_cd(end - timedelta(days=i), cost=1000.0, budget=1100.0) for i in range(4, -1, -1)])
    rs = S.spend_responses(S.budget_points(d2, until=end), now=AS_OF, window_days=3, block_days=14)
    h.check("spend_responses: (1000 − 980) ÷ (1100 − 1000) = 0,2", len(rs) == 1 and _close(rs[0][1], 0.2), str(rs))
    # tiền lệ: 3 lần người tăng (CPI biên ÷ trước 2, 3, 4) + 1 bước bot bị loại; lần chi tăng mà install không tăng
    cfg = {"precedent_min_events": 3, "marginal_cpi_max_x_kpi": 1.0}
    by: dict[date, T.CampaignDay] = {}
    for i in range(200, 0, -1):
        dd = AS_OF - timedelta(days=i)
        by[dd] = _cd(dd, cost=1000.0, inst=100.0, budget=1000.0)
    evs = [(AS_OF - timedelta(days=150), 2.0), (AS_OF - timedelta(days=110), 3.0), (AS_OF - timedelta(days=70), 4.0),
           (AS_OF - timedelta(days=30), None)]
    for e, r in evs:
        for j in range(0, 16):
            inst = 100.0 + (300.0 / (r * 10.0) if r else -2.0)
            by[e + timedelta(days=j)] = _cd(e + timedelta(days=j), cost=1300.0, inst=inst if j else 100.0, budget=1500.0)
    bot = AS_OF - timedelta(days=190)
    for j in range(0, 5):
        by[bot + timedelta(days=j)] = _cd(bot + timedelta(days=j), cost=1000.0, inst=100.0, budget=1100.0)
    pts = S.budget_points([by[x] for x in sorted(by)], until=end)
    ev = S.precedent_events(pts, as_of=AS_OF, end=AS_OF - timedelta(days=2), bot_days=[bot], window_days=365, phi=1.0)
    ratios = sorted(round(e["ratio"], 6) for e in ev if e.get("ratio"))
    h.check("precedent_events: 3 lần đo + 1 lần không mua thêm được, bước bot bị loại",
            ratios == [2.0, 3.0, 4.0] and sum(1 for e in ev if e["no_gain"]) == 1 and len(ev) == 4, str(ev))
    g = S.precedent_gate(ev, cpi7=10.0, kpi=25.0, cfg=cfg)
    h.check("precedent_gate: lần không mua thêm được tính vô hạn → trung vị (3 + 4) ÷ 2 = 3,5 → 35 > 25 chặn",
            _close(g["m_camp"], 3.5) and g["block"] and g["n"] == 4 and g["n_no_gain"] == 1, str(g))
    g2 = S.precedent_gate([e for e in ev if not e["no_gain"]], cpi7=10.0, kpi=35.0, cfg=cfg)
    h.check("precedent_gate không có lần vô hạn = budget_ladder.precedent_gate (trung vị 3, 30 ≤ 35 không chặn)",
            _close(g2["m_camp"], 3.0) and not g2["block"], str(g2))
    g3 = S.precedent_gate(ev[:1], cpi7=10.0, kpi=35.0, cfg=cfg, portfolio_x=1.61)
    h.check("precedent_gate dưới 3 lần đo → không áp cổng, ước theo hệ số danh mục", g3["m_camp"] is None
            and not g3["block"] and _close(g3["portfolio_mcpi"], 16.1), str(g3))
    # trần mềm từ lịch sử: lần trong 90 ngày, |z| ≥ 2, CPI biên > KPI (lần không mua thêm được cũng tính khi |z| ≥ 2)
    sev = [{"day": (AS_OF - timedelta(days=40)).isoformat(), "z": 2.5, "mcpi": 40.0, "budget_before": 1000.0},
           {"day": (AS_OF - timedelta(days=120)).isoformat(), "z": 3.0, "mcpi": 40.0, "budget_before": 800.0},
           {"day": (AS_OF - timedelta(days=20)).isoformat(), "z": 1.0, "mcpi": 50.0, "budget_before": 700.0},
           {"day": (AS_OF - timedelta(days=10)).isoformat(), "z": -2.5, "mcpi": None, "budget_before": 950.0},
           {"day": (AS_OF - timedelta(days=5)).isoformat(), "z": 4.0, "mcpi": 20.0, "budget_before": 600.0}]
    seed = S.saturation_seed(sev, kpi=25.0, as_of=AS_OF, window_days=90, min_z=2.0)
    h.check("saturation_seed: lần trong 90 ngày, |z| ≥ 2, CPI biên > KPI (kể cả không mua thêm được) → trần = mức "
            "thấp nhất trước các lần đó (950)", seed is not None and _close(seed["cap"], 950.0) and seed["n"] == 2,
            str(seed))
    hi_kpi = S.saturation_seed(sev, kpi=1e9, as_of=AS_OF, window_days=90)
    h.check("saturation_seed: KPI rất cao → chỉ còn lần chi tăng mà install giảm rõ rệt (CPI biên vô hạn)",
            hi_kpi is not None and hi_kpi["days"] == [(AS_OF - timedelta(days=10)).isoformat()], str(hi_kpi))
    h.check("saturation_seed: không lần nào |z| ≥ 2 → không có trần",
            S.saturation_seed([dict(e, z=1.0) for e in sev], kpi=25.0, as_of=AS_OF, window_days=90) is None)
    # CPI biên ngầm định của thang + nhãn dưới ngưỡng đo được
    imp = S.implied_mcpi_window(pts, start=AS_OF - timedelta(days=110), end=AS_OF - timedelta(days=2), days=14)
    h.check("implied_mcpi_window = Δchi ÷ Δinstall (300 ÷ 10 = 30), Δinstall 10% ≥ MDE 14v14 → không gắn nhãn",
            _close(imp["value"], 30.0, 1e-4) and imp["label"] == "" and not imp["below_mde"], str(imp))
    flat = [_cd(AS_OF - timedelta(days=i), cost=1000.0 if i > 20 else 1300.0, inst=100.0 if i > 20 else 100.5,
                budget=1000.0 if i > 20 else 1300.0) for i in range(40, 0, -1)]
    imp2 = S.implied_mcpi_window(S.budget_points(flat, until=end), start=AS_OF - timedelta(days=20),
                                 end=AS_OF - timedelta(days=2), days=14)
    h.check("implied_mcpi_window: Δinstall 0,5% < MDE → nhãn 'dưới ngưỡng đo được'",
            imp2["below_mde"] and imp2["label"] == "dưới ngưỡng đo được" and imp2["value"] is not None, str(imp2))
    # giữ chỗ phong bì ngày cho camp test (một lần)
    cm = T.CellMetrics(cell=fakes.CELL_M1, month="2026-11", kpi_cpi=10.0, monthly_budget=30000.0, spend_mtd=5000.0,
                       installs_mtd=500.0, cpi_mtd=10.0, days_elapsed=5, days_in_month=30, envelope_day=1000.0,
                       expected_spend_day=950.0, unmanaged_load=0.0, b_ratio=0.95, pace=1.0, cpi7_lo80=9.0,
                       cpi14_hi80=11.0, projected_month_spend=28750.0)
    ok = S.apply_test_reserve(cm, 200.0, 150.0)
    h.check("apply_test_reserve: phong bì 1000 − 200, B = (950 − 150) ÷ 800, dự phóng + 50 × 25 ngày",
            ok and _close(cm.envelope_day, 800.0) and _close(cm.b_ratio, 1.0) and _close(cm.projected_month_spend, 30000.0),
            str((cm.envelope_day, cm.b_ratio, cm.projected_month_spend)))
    h.check("apply_test_reserve chỉ áp một lần", not S.apply_test_reserve(cm, 200.0, 150.0)
            and _close(cm.envelope_day, 800.0))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("facts_stats")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        h.guarded("stats đáp án tay", lambda: _stats_known(h))
        h.guarded("stats tính chất", lambda: _stats_props(h))
        h.guarded("chế độ ô + dải trễ", lambda: _regime(h))
        h.guarded("chỉ số camp + ô", lambda: _campaign_cell(h))
        h.guarded("ngân sách v3 (U7, tiền lệ, bão hoà, CPI biên ngầm định, giữ chỗ test)", lambda: _budget_v3(h))
        h.guarded("dòng thời gian + lineage", lambda: _timeline_pure(h))
        h.guarded("facts trên gốc giả", lambda: _facts_root(h, tmp))
    return h.result()


if __name__ == "__main__":
    import shutil
    import tempfile
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    base = Path(tempfile.mkdtemp(prefix="uac_facts_stats_"))
    try:
        t0 = _time.monotonic()
        res = run(base)
        for f in res.failures:
            print("  ✗", f)
        print(f"facts_stats {res.passed}/{res.total} ({_time.monotonic() - t0:.1f} s)")
        sys.exit(0 if res.passed == res.total else 1)
    finally:
        shutil.rmtree(base, ignore_errors=True)
