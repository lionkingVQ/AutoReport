"""Selftest nhóm `quality` — chủ: quality (quality.py + scripts/uac_quality_extract.py).

Hợp đồng: contract.md §6. Phải phủ: dịch chuyển tổng hợp (fakes.write_quality_rows shock=…) → VÀNG/ĐỎ đúng
ngưỡng; n nhỏ → THIẾU MẪU; pool < 1.600 → chỉ báo sớm; organic cùng sụt → APP_OR_SEASON; bản app mới →
APP_RELEASE; cửa sổ lịch → tối đa VÀNG; báo động giả ≤ 5% trên dữ liệu không đổi; direction_allowed đủ bảng §4;
cell_quality từ productPerf; SQL của extract dựng offline (không gọi BigQuery).
Quy ước: `run(tmp) -> types.SelftestResult`; sản phẩm giả `fakes.fake_root(tmp / "...")`; bọc `fakes.no_network()`;
< 60 giây.
"""
from __future__ import annotations

import copy
import csv
import dataclasses
import io
import math
import random
import sys
from contextlib import redirect_stderr, redirect_stdout
from datetime import date, timedelta
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402

W_END = date(2026, 11, 1)            # CN — tuần cohort được chấm khi as_of = 06/11/2026
WEEK = W_END - timedelta(days=6)     # T2 26/10
START = WEEK - timedelta(days=7 * 10)
AS_OF = date(2026, 11, 6)
G, A, R = T.QualityState.GREEN, T.QualityState.AMBER, T.QualityState.RED


def _policy() -> T.PolicyBundle:
    from uac_autopilot import fakes
    return T.PolicyBundle(product=fakes.FAKE_CODE, global_=copy.deepcopy(fakes.SAMPLE_POLICY["global"]),
                          params=copy.deepcopy(fakes.SAMPLE_POLICY["_default"]), sha="")


def _binom(rng: random.Random, n: int, p: float) -> int:
    if n <= 0:
        return 0
    return max(0, min(n, int(round(rng.gauss(n * p, math.sqrt(max(n * p * (1 - p), 1e-9)))))))


def gen(cid: str, *, n_day: int, start: date = START, end: date = W_END, r1: float = 0.30, r3: float = 0.18,
        onb: float = 0.60, factor: float = 1.0, shock_from: date | None = None, onb_factor: float = 1.0,
        ses_factor: float = 1.0, group: str = "uac", country: str = "M1", platform: str = "ANDROID",
        version: str = "1.0.0", ad_group: str = "agA", seed: int = 1, extracted: date | None = None
        ) -> list[T.QualityRow]:
    """Cohort giả theo ngày (một dòng/ngày). Từ `shock_from`: R1/R3 × factor, onboarding × onb_factor,
    trung vị phiên D0 × ses_factor."""
    rng = random.Random(f"{cid}|{ad_group}|{version}|{country}|{group}|{seed}")
    ext = (extracted or (end + timedelta(days=5))).isoformat() + "T13:20:00+00:00"
    out = []
    d = start
    while d <= end:
        on = shock_from is not None and d >= shock_from
        f = factor if on else 1.0
        out.append(T.QualityRow(
            cohort_date=d, traffic_group=group, campaign_id=cid if group == "uac" else "", ad_group=ad_group,
            country=country, platform=platform, app_version=version, n=n_day,
            r1_users=_binom(rng, n_day, r1 * f), r3_users=_binom(rng, n_day, r3 * f),
            r7_users=_binom(rng, n_day, r3 * f * 0.7),
            onboarding_users=_binom(rng, n_day, onb * (onb_factor if on else 1.0)),
            bounce_users=_binom(rng, n_day, 0.10), app_remove_d0_users=_binom(rng, n_day, 0.05),
            d0_active_events_median=14.0, d0_engagement_ms_median=180000.0,
            d0_sessions_median=2.0 * (ses_factor if on else 1.0), active_rule="fake0001", extracted_at=ext))
        d += timedelta(days=1)
    return out


def organic(n_day: int = 400, **kw) -> list[T.QualityRow]:
    return gen("", n_day=n_day, group="organic_play", r1=0.33, r3=0.20, seed=99, **kw)


def run(tmp: Path) -> T.SelftestResult:
    from uac_autopilot import fakes
    from uac_autopilot._selftests import Harness
    h = Harness("quality")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        from uac_autopilot import quality as Q
        pol = _policy()
        org = organic()

        def assess(rows, cid, **kw):
            return Q.assess_campaign(rows, cid, week_start=WEEK, policy=pol, organic=kw.pop("organic", org), **kw)

        # ---------------------------------------------------------------- tuần + chín
        h.check("eval_week(06/11) = T2 26/10", Q.eval_week(AS_OF) == WEEK, str(Q.eval_week(AS_OF)))
        h.check("eval_week(05/11) = 26/10", Q.eval_week(date(2026, 11, 5)) == WEEK)
        h.check("eval_week(04/11) = 19/10", Q.eval_week(date(2026, 11, 4)) == WEEK - timedelta(days=7))
        # nhịp TUẦN: tuần chấm = tuần sẵn sàng nếu đã kéo đủ 7 ngày, ngược lại tuần bắt buộc (CN + 5 mặc định)
        full = gen("501", n_day=300)
        before = [r for r in full if r.cohort_date < WEEK]          # lượt QUALITY thứ Năm chưa chạy
        prev = WEEK - timedelta(days=7)
        h.check("tuần chấm T2 02/11 = 19/10 (T2–T4 chấm tuần trước nữa)",
                Q.verdict_week(date(2026, 11, 2), full, pol) == (prev, prev, True))
        h.check("tuần chấm T4 04/11 = 19/10", Q.verdict_week(date(2026, 11, 4), full, pol) == (prev, prev, True))
        h.check("tuần chấm T5 05/11 trước lượt kéo 13:30 = 19/10 (verdict cũ áp tiếp)",
                Q.verdict_week(date(2026, 11, 5), before, pol) == (prev, prev, True))
        h.check("tuần chấm T5 05/11 sau lượt kéo = 26/10", Q.verdict_week(date(2026, 11, 5), full, pol)
                == (WEEK, prev, True))
        h.check("tuần chấm T6 06/11 chưa kéo 26/10 → tuần bắt buộc 26/10, thiếu",
                Q.verdict_week(AS_OF, before, pol) == (WEEK, WEEK, False))
        h.check("tuần chấm T3 tuần sau (10/11) vẫn = 26/10 (áp cả tuần tới lượt kéo kế)",
                Q.verdict_week(date(2026, 11, 10), full, pol) == (WEEK, WEEK, True))
        h.check("tuần thủng 1 ngày = chưa đủ", not T.quality_week_complete(
            [r for r in full if r.cohort_date != W_END], WEEK))

        # ---------------------------------------------------------------- dịch chuyển tổng hợp theo cỡ
        sizes = {1.00: G, 0.95: G, 0.85: A, 0.70: R}
        for f, want in sizes.items():
            v = assess(gen("501", n_day=300, factor=f, shock_from=WEEK), "501")
            h.check(f"R1 × {f:.2f} (n≈2.100/tuần) → {want.value}", v.state is want,
                    f"{v.state.value} r1={v.metrics.get('r1', {}).get('rel')} z={v.metrics.get('r1', {}).get('z')}")
        v = assess(gen("501", n_day=300, factor=0.70, shock_from=WEEK), "501")
        h.check("ĐỎ có z ≤ −3 và rel ≤ −20%", v.metrics["r1"]["z"] <= -3 and v.metrics["r1"]["rel"] <= -0.20)
        h.check("tuần chấm + n ghi trong verdict", v.week == WEEK.isoformat() and v.n == 2100)
        h.check("metrics R1 có p, p0, tau2, z_diff organic",
                all(k in v.metrics["r1"] for k in ("p", "p0", "tau2", "z_diff")))
        h.check("bằng chứng tầng T2", v.evidence_tier == "T2")
        v2 = assess(gen("501", n_day=500, factor=0.82, shock_from=WEEK - timedelta(days=7)), "501")
        h.check("VÀNG 2 tuần liền → ĐỎ", v2.state is R and any("2 tuần liền" in x for x in v2.reasons),
                f"{v2.state.value} {v2.reasons[-2:]}")
        # hồi quy F09: VÀNG 2 tuần chỉ do chỉ số phụ (phiên D0 −40%) không leo ĐỎ, đánh cờ aux_only
        v3 = assess(gen("501", n_day=500, ses_factor=0.6, shock_from=WEEK - timedelta(days=7)), "501")
        h.check("VÀNG chỉ do chỉ số phụ 2 tuần → vẫn VÀNG (không leo ĐỎ), cờ aux_only",
                v3.state is A and (v3.metrics.get("flags") or {}).get("aux_only") is True,
                f"{v3.state.value} {v3.metrics.get('flags')} {v3.reasons[-3:]}")

        # ---------------------------------------------------------------- n nhỏ / pool / nền
        v = assess(gen("502", n_day=60, factor=0.4, shock_from=WEEK), "502")
        h.check("n < 500 → THIẾU MẪU dù sụt 60%", v.state is T.QualityState.INSUFFICIENT and v.n == 420, v.state.value)
        v = assess(gen("503", n_day=150, factor=0.7, shock_from=WEEK - timedelta(days=7)), "503")
        h.check("pool 14 ngày ≥ 1.600 → cổng R1 bật trên 2 tuần",
                v.metrics["unit"]["gate"] and len(v.metrics["unit"]["sample_weeks"]) == 2 and v.state in (A, R),
                f"{v.state.value} {v.metrics['unit']}")
        v = assess(gen("504", n_day=90, factor=0.6, shock_from=WEEK - timedelta(days=7)), "504")
        h.check("pool < 1.600 → R1/R3 không gán trạng thái, chỉ báo sớm",
                v.state is G and v.metrics["unit"]["gate"] is False and v.metrics["r1"].get("gate") is False,
                f"{v.state.value}")
        v = assess(gen("504", n_day=90, onb_factor=0.3, shock_from=WEEK), "504")
        h.check("chỉ báo sớm: onboarding sập (D10) → ĐỎ khi pool chưa đủ",
                v.state is R and v.metrics["onboarding"].get("d10"), f"{v.state.value}")
        v = assess(gen("505", n_day=300, ses_factor=0.5, shock_from=WEEK), "505")
        h.check("phiên D0 giảm 50% → chỉ VÀNG (z bền)", v.state is A and v.metrics["d0_sessions"]["state"] == "AMBER",
                v.state.value)
        v = assess(gen("506", n_day=300, start=WEEK - timedelta(days=14)), "506")
        h.check("nền < 4 tuần → CHƯA CÓ NỀN", v.state is T.QualityState.NO_BASELINE, v.state.value)
        old = gen("776", n_day=300, end=WEEK - timedelta(days=1))
        new = gen("777", n_day=300, start=WEEK)
        h.check("camp thay thế: không chuỗi → CHƯA CÓ NỀN",
                assess(old + new, "777").state is T.QualityState.NO_BASELINE)
        h.check("camp thay thế: nền lấy từ camp cũ (lineage_ids)",
                assess(old + new, "777", lineage_ids=["776"]).state is G)
        v = assess(gen("501", n_day=300), "501", anchor_end=WEEK - timedelta(days=14))
        h.check("mốc đông cứng trước autopilot được tính", v.metrics["r1"].get("p_anchor") is not None)
        v = assess(gen("508", n_day=300, platform="IOS"), "508", organic=[])
        h.check("iOS → cờ chỉ đề xuất", v.metrics["flags"].get("ios_proposal_only") is True)

        # ---------------------------------------------------------------- mùa vụ
        v = assess(gen("501", n_day=300, factor=0.70, shock_from=WEEK), "501", season_capped=True)
        h.check("cửa sổ lịch: ĐỎ → tối đa VÀNG", v.state is A and v.season_capped, v.state.value)

        # ---------------------------------------------------------------- quy nguyên nhân
        rows = gen("501", n_day=300, factor=0.7, shock_from=WEEK)
        org_shock = organic(factor=0.7, shock_from=WEEK)
        v = Q.attribute(assess(rows, "501", organic=org_shock), rows, org_shock, policy=pol)
        h.check("organic cùng thị trường cùng sụt → APP_OR_SEASON", v.cause is T.QualityCause.APP_OR_SEASON,
                f"{v.cause.value} {v.metrics.get('attribution')}")
        rel_rows = (gen("501", n_day=300, end=WEEK - timedelta(days=1))
                    + gen("501", n_day=240, start=WEEK, version="2.0.0", factor=0.6, shock_from=WEEK, seed=2)
                    + gen("501", n_day=60, start=WEEK, seed=3))
        v = assess(rel_rows, "501")
        v = Q.attribute(v, rel_rows, org, policy=pol)
        h.check("sụt tập trung ở bản app mới (> 50% cohort) → APP_RELEASE", v.cause is T.QualityCause.APP_RELEASE,
                f"{v.state.value} {v.cause.value} {v.metrics.get('attribution')}")
        tq_rows = (gen("501", n_day=300, end=WEEK - timedelta(days=1))
                   + gen("501", n_day=150, start=WEEK, seed=4)
                   + gen("501", n_day=150, start=WEEK, ad_group="agB", factor=0.4, shock_from=WEEK, seed=5))
        v = Q.attribute(assess(tq_rows, "501"), tq_rows, org, policy=pol)
        h.check("còn lại → TRAFFIC_QUALITY", v.cause is T.QualityCause.TRAFFIC_QUALITY, v.cause.value)
        ss = v.shift_share.get("metrics", {}).get("r1", {})
        h.check("shift-share: tỉ lệ + cơ cấu + tương tác = tổng",
                ss.get("available") and abs(ss["rate"] + ss["mix"] + ss["interaction"] - ss["total"]) < 1e-6
                and ss["total"] < 0, str({k: ss.get(k) for k in ("rate", "mix", "interaction", "total")}))
        h.check("shift-share: cờ ad group vừa bật", "agB" in v.shift_share.get("new_segments", []))
        mc_rows = (gen("501", n_day=200, country="M1", seed=6) + gen("501", n_day=100, country="M2", seed=7)
                   + gen("501", n_day=100, country="M2", ad_group="agC", start=WEEK, factor=0.5, shock_from=WEEK,
                         seed=8))
        ss2 = Q.shift_share(mc_rows, "501", WEEK, 8)
        m2 = ss2["metrics"]["r1"]
        h.check("shift-share đa quốc gia: chia ad group × nước, tổng khớp",
                ss2["by"] == ["ad_group", "country"]
                and abs(m2["rate"] + m2["mix"] + m2["interaction"] - m2["total"]) < 1e-6)
        h.check("XANH không quy nguyên nhân",
                Q.attribute(assess(gen("501", n_day=300), "501"), [], org, policy=pol).cause is T.QualityCause.NONE)

        # ---------------------------------------------------------------- direction_allowed (bảng §4)
        def V(state, cause=T.QualityCause.NONE):
            return T.QualityVerdict(campaign_id="1", cell=None, level=T.QualityLevel.CAMPAIGN, state=state, cause=cause)
        UP, DOWN, NONE = T.Direction.UP, T.Direction.DOWN, T.Direction.NONE
        da = Q.direction_allowed
        table = [
            ("XANH tăng", V(G), UP, False, False, True), ("XANH ép", V(G), DOWN, True, False, True),
            ("VÀNG tăng", V(A), UP, False, False, False), ("VÀNG giảm", V(A), DOWN, False, False, True),
            ("VÀNG ép", V(A), DOWN, True, False, True),
            ("ĐỎ traffic tăng", V(R, T.QualityCause.TRAFFIC_QUALITY), UP, False, False, False),
            ("ĐỎ traffic ép", V(R, T.QualityCause.TRAFFIC_QUALITY), DOWN, True, False, False),
            ("ĐỎ traffic phanh", V(R, T.QualityCause.TRAFFIC_QUALITY), DOWN, False, False, True),
            ("ĐỎ traffic hoàn chiều giảm", V(R, T.QualityCause.TRAFFIC_QUALITY), DOWN, True, True, True),
            ("ĐỎ chưa quy = như traffic", V(R), DOWN, True, False, False),
            ("ĐỎ app/mùa tăng", V(R, T.QualityCause.APP_OR_SEASON), UP, False, False, False),
            ("ĐỎ app/mùa ép", V(R, T.QualityCause.APP_OR_SEASON), DOWN, True, False, True),
            ("ĐỎ bản app ép", V(R, T.QualityCause.APP_RELEASE), DOWN, True, False, True),
            ("THIẾU MẪU tăng", V(T.QualityState.INSUFFICIENT), UP, False, False, False),
            ("THIẾU MẪU giảm", V(T.QualityState.INSUFFICIENT), DOWN, False, False, True),
            ("MẤT DỮ LIỆU tăng", V(T.QualityState.DATA_MISSING), UP, False, False, False),
            ("CHƯA CÓ NỀN tăng", V(T.QualityState.NO_BASELINE), UP, False, False, False),
            ("CHƯA CÓ NỀN phanh", V(T.QualityState.NO_BASELINE), DOWN, False, False, True),
            ("None tăng", None, UP, False, False, False), ("None giảm", None, DOWN, False, False, True),
            ("CHƯA ĐO CẤP CAMP tăng (mức tự quyết ở classify)", V(T.QualityState.NOT_MEASURED), UP, False, False, True),
            ("chiều NONE luôn qua", V(R, T.QualityCause.TRAFFIC_QUALITY), NONE, True, False, True),
        ]
        bad = [n for n, vv, d, p, rb, want in table if da(vv, d, is_pressure=p, is_rollback_down=rb) is not want]
        h.check(f"direction_allowed đủ {len(table)} ô bảng §4", not bad, ", ".join(bad))

        # ---------------------------------------------------------------- hiệu chỉnh: báo động giả
        calm = []
        cstart = W_END - timedelta(days=7 * 22 - 1)
        for i, n_day in enumerate((120, 180, 250, 300, 400, 600)):
            calm += gen(str(600 + i), n_day=n_day, start=cstart, seed=10 + i)
        cal = Q.calibrate(calm + organic(start=cstart), pol, days=90)
        h.check("hiệu chỉnh 90 ngày không đổi: báo động giả ≤ 5%/camp-tuần",
                cal["ok"] and cal["campaign_weeks"] >= 60, f"{cal['false_alarm_rate']} trên {cal['campaign_weeks']}")
        cal2 = Q.calibrate(gen("700", n_day=300, start=cstart, factor=0.7, shock_from=WEEK - timedelta(days=21)),
                           pol, days=90)
        h.check("hiệu chỉnh nhận ra báo động khi có sụt thật", cal2["alarms"] >= 2, str(cal2.get("by_campaign")))

        # ---------------------------------------------------------------- đọc file + năng lực + cấp ô + toàn sản phẩm
        def in_root():
            with fakes.fake_root(tmp / "q") as fr:
                from uac_autopilot import config as C
                ctx = C.product_ctx(fakes.FAKE_CODE)
                control = C.load_control(fakes.FAKE_CODE, ctx)
                code = fakes.FAKE_CODE
                # --- load + dedupe (khuôn fakes, có shock)
                specs = [fakes.CampaignSpec("501", "a", installs_per_day=310), fakes.CampaignSpec("502", "b",
                                                                                                    installs_per_day=40)]
                p = fakes.write_quality_rows(fr, code, specs, START, W_END, shock={"501": 0.7})
                rows = Q.load_quality_rows(code, START, W_END)
                h.check("load_quality_rows đọc đủ dòng", len(rows) == 77 * 3, str(len(rows)))
                v = Q.assess_campaign(rows, "501", week_start=WEEK, policy=pol,
                                      organic=[r for r in rows if r.traffic_group == "organic_play"])
                h.check("fakes.write_quality_rows shock 0,7 → ĐỎ", v.state is R, v.state.value)
                v = Q.assess_campaign(rows, "502", week_start=WEEK, policy=pol, organic=[])
                h.check("camp 40 install/ngày → THIẾU MẪU", v.state is T.QualityState.INSUFFICIENT)
                dup = p.parent / f"{code}_uac_quality_{W_END}_{W_END}.csv"
                with open(p, encoding="utf-8-sig", newline="") as fh:
                    rd = list(csv.DictReader(fh))
                last = [dict(r) for r in rd if r["cohort_date"] == W_END.isoformat()]
                for r in last:
                    r["extracted_at"], r["r1_users"] = "2026-11-07T13:20:00", ""
                with open(dup, "w", encoding="utf-8-sig", newline="") as fh:
                    w = csv.DictWriter(fh, fieldnames=list(T.QUALITY_COLUMNS))
                    w.writeheader()
                    w.writerows(last)
                rows2 = Q.load_quality_rows(code, START, W_END)
                lw = [r for r in rows2 if r.cohort_date == W_END]
                h.check("khử trùng theo khoá: dòng trích sau thắng, ô trống = None",
                        len(rows2) == len(rows) and all(r.r1_users is None for r in lw))
                dup.unlink()
                # --- năng lực
                h.check("capability: không GA4, không productPerf → NONE",
                        Q.capability(ctx, control) is T.QualityLevel.NONE)
                ctx_ga4 = dataclasses.replace(ctx, ga4_dataset="example-proj.analytics_0")
                h.check("capability: có ga4_dataset → CAMPAIGN",
                        Q.capability(ctx_ga4, control) is T.QualityLevel.CAMPAIGN)
                out = Q.assess_all(ctx, control, pol, None, as_of=AS_OF, rows=[])
                h.check("NONE → mọi camp MẤT DỮ LIỆU",
                        all(out[c].state is T.QualityState.DATA_MISSING for c in control.campaigns)
                        and all(f"cell:{c}" in out for c in control.cells))
                # --- cấp ô từ productPerf
                fakes.write_productperf(fr, code, START, W_END + timedelta(days=4))
                h.check("capability: chỉ productPerf → CELL", Q.capability(ctx, control) is T.QualityLevel.CELL)
                cq = Q.cell_quality(code, control, pol, as_of=AS_OF)
                h.check("cell_quality productPerf ổn định → XANH cả 2 ô",
                        all(cq[c].state is G for c in control.cells), str({k: x.state.value for k, x in cq.items()}))
                out = Q.assess_all(ctx, control, pol, None, as_of=AS_OF)
                h.check("sản phẩm cấp ô: camp → CHƯA ĐO CẤP CAMP (ô XANH)",
                        out["501"].state is T.QualityState.NOT_MEASURED and out["501"].level is T.QualityLevel.CELL)
                perf = next((fr.product_dir(code) / "Raw Data" / "Product Performance Metrics").glob("*/*.csv"))
                with open(perf, encoding="utf-8-sig", newline="") as fh:
                    prow = list(csv.DictReader(fh))
                for r in prow:
                    if r["Market"] == "M1" and WEEK.isoformat() <= r["Date"] <= W_END.isoformat():
                        r["R1 Rate1"] = "0.18"
                hdr = list(prow[0].keys())
                for dd in range(77):
                    d = (START + timedelta(days=dd)).isoformat()
                    prow.append({"Date": d, "Market": "_All", "Platform": "Android", "R1 Rate1": "0.99",
                                 "R7 Rate1": "", "New User1": "99999", "Onboarding CR1": ""})
                    prow.append({"Date": d, "Market": "M2", "Platform": "_All", "R1 Rate1": "0.01",
                                 "R7 Rate1": "", "New User1": "99999", "Onboarding CR1": ""})
                with open(perf, "w", encoding="utf-8-sig", newline="") as fh:
                    w = csv.DictWriter(fh, fieldnames=hdr)
                    w.writeheader()
                    w.writerows(prow)
                cq = Q.cell_quality(code, control, pol, as_of=AS_OF)
                h.check("cell_quality: M1 R1 sụt 40% → ĐỎ; dòng tổng giả `_All` bị bỏ (M2 vẫn XANH)",
                        cq[fakes.CELL_M1].state is R and cq[fakes.CELL_M2].state is G
                        and cq[fakes.CELL_M2].n < 5000, str({k: (x.state.value, x.n) for k, x in cq.items()}))
                out = Q.assess_all(ctx, control, pol, None, as_of=AS_OF)
                h.check("sản phẩm cấp ô: ô ĐỎ → camp mang trạng thái ĐỎ (chặn tăng)",
                        out["501"].state is R and not Q.direction_allowed(out["501"], T.Direction.UP, is_pressure=False))
                # --- toàn sản phẩm cấp camp
                rows3 = (gen("501", n_day=300, factor=0.7, shock_from=WEEK) + gen("502", n_day=300, seed=21)
                         + gen("503", n_day=50, seed=22) + organic())
                days = []
                for d0 in range(7 * 11):
                    d = START + timedelta(days=d0)
                    for cid, inst in (("501", 310.0), ("502", 600.0), ("503", 52.0)):
                        days.append(T.CampaignDay(date=d, customer_id=fakes.FAKE_ACCOUNT, campaign_id=cid,
                                                  campaign_name=cid, app_id=fakes.FAKE_APP,
                                                  platform=T.Platform.ANDROID, cell=control.campaigns[cid].cell,
                                                  managed=True, cost=inst * 9, impressions=0, clicks=0,
                                                  conversions=inst, installs=inst, install_share=1.0, settled=True))
                bundle = T.FactsBundle(product=code, as_of=AS_OF, data_through=AS_OF - timedelta(days=2),
                                       account_tz=fakes.FAKE_TZ, currency=fakes.FAKE_CURRENCY, days=days, network=[],
                                       conv_actions=[], settings_latest={}, settings_snapshot_date=None, timeline=[],
                                       change_events=[], lineage={}, coverage={}, sources={})
                att = Q.attach_rate([r for r in rows3 if r.traffic_group == "uac"], bundle)
                h.check("attach_rate = user GA4 ÷ install Google", abs(att["501"] - 300 / 310) < 1e-3
                        and abs(att["502"] - 0.5) < 1e-3, str(att))
                out = Q.assess_all(ctx_ga4, control, pol, bundle, as_of=AS_OF, rows=rows3)
                h.check("assess_all: camp sụt → ĐỎ + TRAFFIC_QUALITY",
                        out["501"].state is R and out["501"].cause is T.QualityCause.TRAFFIC_QUALITY
                        and out["501"].cell == fakes.CELL_M1, f"{out['501'].state.value} {out['501'].cause.value}")
                h.check("assess_all: tỉ lệ gắn camp < 0,85 → dùng cấp ô", out["502"].level is T.QualityLevel.CELL)
                h.check("assess_all: camp nhỏ → THIẾU MẪU", out["503"].state is T.QualityState.INSUFFICIENT)
                h.check("assess_all: có verdict cấp ô", f"cell:{fakes.CELL_M1}" in out
                        and out[f"cell:{fakes.CELL_M1}"].campaign_id is None)
                fw = [T.FreezeWindow(start=WEEK - timedelta(days=3), end=WEEK + timedelta(days=2), scope="M1",
                                     why="Lịch giả")]
                out = Q.assess_all(ctx_ga4, control, pol, bundle, as_of=AS_OF, rows=rows3, freeze_windows=fw)
                h.check("assess_all: cửa sổ lịch đúng thị trường → tối đa VÀNG",
                        out["501"].state is A and out["501"].season_capped, out["501"].state.value)
                out = Q.assess_all(ctx_ga4, control, pol, bundle, as_of=AS_OF, rows=[r for r in rows3
                                                                                        if r.cohort_date < WEEK])
                h.check("assess_all: bảng GA4 thiếu tuần → MẤT DỮ LIỆU",
                        out["501"].state is T.QualityState.DATA_MISSING)
                old_wk = [r for r in rows3 if r.cohort_date < WEEK]
                out = Q.assess_all(ctx_ga4, control, pol, bundle, as_of=date(2026, 11, 5), rows=old_wk)
                h.check("assess_all thứ Năm trước lượt kéo tuần: verdict tuần 19/10 vẫn áp (không MẤT DỮ LIỆU)",
                        out["501"].week == (WEEK - timedelta(days=7)).isoformat()
                        and out["501"].state is not T.QualityState.DATA_MISSING,
                        f"{out['501'].week} {out['501'].state.value}")
                out = Q.assess_all(ctx_ga4, control, pol, bundle, as_of=date(2026, 11, 5), rows=rows3)
                h.check("assess_all thứ Năm sau lượt kéo tuần: chấm tuần 26/10 (camp sụt → ĐỎ)",
                        out["501"].week == WEEK.isoformat() and out["501"].state is R,
                        f"{out['501'].week} {out['501'].state.value}")
                holed = [r for r in rows3 if r.cohort_date != W_END]
                out = Q.assess_all(ctx_ga4, control, pol, bundle, as_of=AS_OF, rows=holed)
                h.check("assess_all: tuần bắt buộc thủng 1 ngày → MẤT DỮ LIỆU (chỉ cho giảm)",
                        out["501"].state is T.QualityState.DATA_MISSING and "7 ngày" in " ".join(out["501"].reasons),
                        f"{out['501'].state.value} {out['501'].reasons}")
                # lịch mùa vụ thật của config (M2: kỳ thi giả 20/11 ± 14 ngày)
                as2 = date(2026, 11, 13)
                wk2 = Q.eval_week(as2)
                wins = C.freeze_windows(control, pol, wk2, wk2 + timedelta(days=6))
                rows4 = (gen("503", n_day=300, end=wk2 + timedelta(days=6), factor=0.7, shock_from=wk2,
                             country="M2", seed=31)
                         + gen("501", n_day=300, end=wk2 + timedelta(days=6), factor=0.7, shock_from=wk2, seed=32))
                out = Q.assess_all(ctx_ga4, control, pol, None, as_of=as2, rows=rows4, freeze_windows=wins)
                h.check("config.freeze_windows (lịch mùa vụ M2) → camp ô M2 tối đa VÀNG, ô M1 vẫn ĐỎ",
                        out["503"].state is A and out["503"].season_capped and out["501"].state is R,
                        f"503={out['503'].state.value} 501={out['501'].state.value} wins={[w.scope for w in wins]}")
                # productPerf thiếu → DATA_MISSING ở cấp ô
                for f in (fr.product_dir(code) / "Raw Data" / "Product Performance Metrics").glob("*/*.csv"):
                    f.unlink()
                cq = Q.cell_quality(code, control, pol, as_of=AS_OF)
                h.check("cell_quality không có file → MẤT DỮ LIỆU",
                        all(x.state is T.QualityState.DATA_MISSING for x in cq.values()))
                # --- extract: SQL offline + đường ghi
                import uac_quality_extract as X
                buf = io.StringIO()
                with redirect_stdout(buf):
                    rc = X.selftest()
                h.check("uac_quality_extract.selftest offline", rc == 0, buf.getvalue()[-300:])
                op = X.out_path(code, START, W_END)
                h.check("extract ghi đúng cây sản phẩm", op.parent == Q.quality_dir(code)
                        and op.name == f"{code}_uac_quality_{START}_{W_END}.csv")
                foreign = Q.quality_dir(code) / f"{code}_uac_quality_{fakes.FAKE_OTHER_CODE}.csv"
                foreign.write_text(",".join(T.QUALITY_COLUMNS) + "\n", encoding="utf-8")
                h.raises("đọc chặn file mang mã sản phẩm khác (KHÔNG MƯỢN)", Exception, Q.load_quality_rows, code,
                         START, W_END)
                foreign.unlink()
                with redirect_stderr(io.StringIO()):
                    rc = X.main(["--product", fakes.FAKE_CODE, "--start", "2026-10-01", "--end", "2026-10-02",
                                 "--dry-run"])
                h.check("extract: sản phẩm chưa khai ga4_dataset → lỗi rõ, không mượn dataset", rc == 2)

        h.guarded("gốc giả ZZ", in_root)
    return h.result()


if __name__ == "__main__":
    import tempfile
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    with tempfile.TemporaryDirectory() as td:
        res = run(Path(td))
    for f in res.failures:
        print(f"  ✗ {f}")
    print(f"quality {res.passed}/{res.total}")
    sys.exit(0 if res.passed == res.total else 1)
