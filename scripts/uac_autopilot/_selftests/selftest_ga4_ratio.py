"""Selftest nhóm `ga4_ratio` — phép GA4_RATIO của cổng toàn vẹn theo chế độ (LuongTD chốt 12/11/2026: "số để đánh giá
user quality theo nguồn chỉ có thể tính tương quan, vì không thể tracking chính xác").

Phủ: chế độ "correlational" (mặc định) qua với tỉ lệ thấp mà ổn định (0,02 và 0,61 như 4E), trượt khi tỉ lệ một camp sụt
dưới ga4_ratio_collapse_x × trung vị các tuần trước của chính nó, qua kèm ghi chú khi chưa có nền; camp dưới
min_installs bỏ qua; thiếu bảng GA4 vẫn trượt; chế độ "absolute" giữ luật cũ (dải chặn); validator: khối sản phẩm chỉ được
correlational → absolute (chặt), ngưỡng sụt chỉ được nâng và ≤ 1; thiếu khoá → luật chặt; tỉ lệ gắn camp thấp tự nó
không chặn lệnh ở chế độ tương quan (ô không có số → dùng chất lượng GA4 của chính camp), vẫn lùi về cấp ô khi ô có số;
báo cáo in dòng tham khảo "chỉ dùng tương quan" + ghi chú ở kết luận chất lượng của camp ngoài dải cũ.
Quy ước: `run(tmp) -> types.SelftestResult`; sản phẩm giả `fakes.fake_root(tmp / "...")`; bọc `fakes.no_network()`;
< 60 giây.
"""
from __future__ import annotations

import copy
import dataclasses
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402

AS_OF = date(2026, 11, 6)            # thứ Sáu → tuần chấm (sẵn sàng = bắt buộc) T2 26/10–CN 01/11
WK = date(2026, 10, 26)
N_WEEKS = 5                          # 4 tuần nền + tuần chấm
FIRST = WK - timedelta(days=7 * (N_WEEKS - 1))
INST_DAY = 200.0                     # install Google/ngày mỗi camp → 1.400/tuần ≥ min_installs 100
GID = T.IntegrityCheckId.GA4_RATIO


def _policy(mode: Optional[str] = None, collapse_x: Optional[float] = None, *, drop_mode: bool = False
            ) -> T.PolicyBundle:
    params = copy.deepcopy(fakes.SAMPLE_POLICY["_default"])
    if mode is not None:
        params["integrity"]["ga4_ratio_mode"] = mode
    if collapse_x is not None:
        params["integrity"]["ga4_ratio_collapse_x"] = collapse_x
    if drop_mode:
        params["integrity"].pop("ga4_ratio_mode", None)
    return T.PolicyBundle(product=fakes.FAKE_CODE, global_=copy.deepcopy(fakes.SAMPLE_POLICY["global"]),
                          params=params, sha="selftest")


def _days(inst: dict[str, float]) -> list[T.CampaignDay]:
    out = []
    d = FIRST
    while d < AS_OF:
        for cid, n in inst.items():
            out.append(T.CampaignDay(date=d, customer_id=fakes.FAKE_ACCOUNT, campaign_id=cid, campaign_name=f"c{cid}",
                                     app_id=fakes.FAKE_APP, platform=T.Platform.ANDROID, cell=fakes.CELL_M1,
                                     managed=True, cost=n * 9, impressions=n * 100, clicks=n * 3, conversions=n,
                                     installs=n, install_share=1.0, settled=True))
        d += timedelta(days=1)
    return out


def _bundle(days: list[T.CampaignDay]) -> T.FactsBundle:
    return T.FactsBundle(product=fakes.FAKE_CODE, as_of=AS_OF, data_through=AS_OF - timedelta(days=1),
                         account_tz=fakes.FAKE_TZ, currency=fakes.FAKE_CURRENCY, days=days, network=[],
                         conv_actions=[], settings_latest={}, settings_snapshot_date=None, timeline=[],
                         change_events=[], lineage={}, coverage={}, sources={})


def _qrow(d: date, group: str, cid: str, n: int) -> T.QualityRow:
    return T.QualityRow(cohort_date=d, traffic_group=group, campaign_id=cid, ad_group="", country="M1",
                        platform="ANDROID", app_version="1.0.0", n=n, r1_users=int(n * 0.3), r3_users=int(n * 0.18),
                        r7_users=int(n * 0.12), onboarding_users=int(n * 0.6), bounce_users=int(n * 0.1),
                        app_remove_d0_users=int(n * 0.05), d0_active_events_median=14.0,
                        d0_engagement_ms_median=180000.0, d0_sessions_median=2.0, active_rule="fake0001",
                        extracted_at="2026-11-05T13:50:00")


def _rows(ratios: dict[str, list[float]], inst: dict[str, float], *, weeks: Optional[list[int]] = None
          ) -> list[T.QualityRow]:
    """ratios[cid][i] = tỉ lệ GA4/Google của tuần thứ i (0 = tuần nền xa nhất, N_WEEKS-1 = tuần chấm). `weeks` = chỉ
    các tuần có bảng (tuần khác coi như chưa kéo)."""
    out = []
    for i in (weeks if weeks is not None else range(N_WEEKS)):
        mon = FIRST + timedelta(days=7 * i)
        for k in range(7):
            d = mon + timedelta(days=k)
            for cid, rs in ratios.items():
                n = int(round(inst[cid] * rs[i]))
                if n > 0:
                    out.append(_qrow(d, "uac", cid, n))
            out.append(_qrow(d, "organic_play", "", 400))
    return out


def _gate(pol: T.PolicyBundle, ratios: dict[str, list[float]], *, inst: Optional[dict[str, float]] = None,
          weeks: Optional[list[int]] = None, rows: Optional[list[T.QualityRow]] = None) -> T.CheckResult:
    from uac_autopilot import facts
    from uac_autopilot._selftests.selftest_facts_stats import _control, _ctx
    inst = inst or {c: INST_DAY for c in ratios}
    ctrl = _control(fakes.sample_control())
    res = facts.integrity_gate(_ctx(ga4=True), ctrl, pol, _bundle(_days(inst)), as_of=AS_OF,
                               quality_rows=rows if rows is not None else _rows(ratios, inst, weeks=weeks))
    return next(c for c in res.checks if c.check == GID)


def _gate_cases(h: Any) -> None:
    cor, ab = _policy(), _policy("absolute")
    stable = {"501": [0.02] * N_WEEKS, "502": [0.61] * N_WEEKS, "503": [0.97] * N_WEEKS}
    # tương quan: tỉ lệ thấp mà ổn định (4E tuần 26/10–01/11: iOS 0,02 · Android 0,61) → QUA, dải chỉ tham khảo
    c = _gate(cor, stable)
    nums = c.numbers or {}
    h.check("tương quan: tỉ lệ ổn định 0,02 / 0,61 / 0,97 → QUA", c.ok, c.detail)
    h.check("tương quan: số tỉ lệ đúng (0,02 · 0,61)",
            abs(nums.get("ratio", {}).get("501", -1) - 0.02) < 1e-9 and abs(nums["ratio"]["502"] - 0.61) < 1e-9,
            str(nums.get("ratio")))
    h.check("tương quan: camp ngoài dải cũ được ghi chú, không chặn",
            nums.get("mode") == "correlational" and nums.get("outside_band") == ["501", "502"]
            and "tương quan" in c.detail and nums.get("band") == [0.85, 1.05], f"{nums.get('outside_band')} {c.detail}")
    h.check("tương quan: nền = trung vị 4 tuần trước của chính camp",
            nums.get("baseline_weeks") == {"501": 4, "502": 4, "503": 4}
            and abs(nums["baseline"]["502"] - 0.61) < 1e-9, str(nums.get("baseline")))
    # sụt so với nền của chính camp → TRƯỢT (gắn GA4 hỏng)
    sunk = dict(stable, **{"502": [0.61] * (N_WEEKS - 1) + [0.20]})
    c = _gate(cor, sunk)
    h.check("tương quan: 502 sụt 0,61 → 0,20 (< 0,5 × nền) → TRƯỢT, chỉ nêu 502",
            not c.ok and "502" in c.detail and "501" not in c.detail and "sụt" in c.detail, c.detail)
    c = _gate(cor, dict(stable, **{"501": [0.02] * (N_WEEKS - 1) + [0.005]}))
    h.check("tương quan: tỉ lệ vốn thấp 0,02 → 0,005 vẫn là sụt (< 0,5 × nền) → TRƯỢT", not c.ok and "501" in c.detail,
            c.detail)
    c = _gate(cor, dict(stable, **{"502": [0.61] * (N_WEEKS - 1) + [0.40]}))
    h.check("tương quan: giảm vừa 0,61 → 0,40 (≥ 0,5 × nền) → QUA", c.ok, c.detail)
    c = _gate(_policy(collapse_x=0.8), dict(stable, **{"502": [0.61] * (N_WEEKS - 1) + [0.40]}))
    h.check("tương quan: ngưỡng sụt đọc từ policy (0,8) → 0,40 < 0,8 × 0,61 → TRƯỢT", not c.ok and "502" in c.detail,
            c.detail)
    c = _gate(cor, dict(stable, **{"502": [0.61, 0.61, 5.0, 0.61, 0.61]}))
    h.check("tương quan: nền dùng TRUNG VỊ (một tuần nền vọt lên không kéo nền lên) → QUA",
            c.ok and abs((c.numbers or {}).get("baseline", {}).get("502", -1) - 0.61) < 1e-9, c.detail)
    # chưa có nền (mới kéo được tuần chấm) → QUA kèm ghi chú
    c = _gate(cor, stable, weeks=[N_WEEKS - 1])
    h.check("tương quan: chưa có tuần nền → QUA + ghi chú 'chưa có nền'",
            c.ok and sorted((c.numbers or {}).get("no_baseline") or []) == ["501", "502", "503"]
            and "chưa có nền" in c.detail, c.detail)
    c = _gate(cor, {"501": [0.61, 0.61, 0.61, 0.61, 0.10]}, inst={"501": 10.0})
    h.check("tương quan: camp < min_installs (70/tuần) bỏ qua dù sụt",
            c.ok and "501" in ((c.numbers or {}).get("skipped_low_volume") or [])
            and "501" not in ((c.numbers or {}).get("ratio") or {}), str(c.numbers))
    c = _gate(cor, stable, rows=[])
    h.check("tương quan: thiếu bảng GA4 → vẫn TRƯỢT (độ đủ dữ liệu không đổi)", not c.ok and "thiếu bảng" in c.detail,
            c.detail)
    holed = [q for q in _rows(stable, {k: INST_DAY for k in stable}) if q.cohort_date != WK + timedelta(days=6)]
    c = _gate(cor, stable, rows=holed)
    h.check("tương quan: tuần chấm thủng 1 ngày → vẫn TRƯỢT", not c.ok and "7 ngày" in c.detail, c.detail)
    # tuyệt đối: luật cũ
    c = _gate(ab, stable)
    h.check("tuyệt đối: 0,02 và 0,61 ngoài [0,85; 1,05] → TRƯỢT (luật cũ)",
            not c.ok and "501" in c.detail and "502" in c.detail and "503" not in c.detail
            and "ngoài [0.85, 1.05]" in c.detail, c.detail)
    c = _gate(ab, {"503": [0.97] * N_WEEKS})
    h.check("tuyệt đối: 0,97 trong dải → QUA, không ghi chú", c.ok and c.detail == "", c.detail)
    c = _gate(_policy(drop_mode=True), stable)
    h.check("policy thiếu ga4_ratio_mode → luật chặt (tuyệt đối)",
            not c.ok and (c.numbers or {}).get("mode") == "absolute"
            and T.ga4_ratio_mode(_policy(drop_mode=True)) == T.GA4_RATIO_MODE_FALLBACK == "absolute", c.detail)
    h.check("giá trị lạ → luật chặt", T.ga4_ratio_mode(_policy("loose")) == "absolute")


def _consumers(h: Any) -> None:
    """R3 chỉ đọc `ok` của phép (không áp lại dải tuyệt đối)."""
    import inspect
    from uac_autopilot import policy as P
    src = inspect.getsource(P)
    h.check("R3 kiểm trước GA4_RATIO qua `ok` của phép (theo chế độ), không đọc dải",
            T.IntegrityCheckId.GA4_RATIO in P._R3_PRECHECKS and "ga4_ratio_bands" not in src
            and "first_open" not in src)


def _validator(h: Any) -> None:
    from uac_autopilot import config as C
    code = fakes.FAKE_CODE

    def errs(block: Optional[dict] = None, default_mut: Any = None) -> list[str]:
        pol = copy.deepcopy(fakes.SAMPLE_POLICY)
        if default_mut:
            default_mut(pol["_default"]["integrity"])
        if block is not None:
            pol[code] = {"integrity": block}
        return C.validate_policy(pol)

    h.check("mẫu: _default correlational hợp lệ", errs() == [], str(errs()))
    h.check("config/uac_autopilot.json thật: mặc định correlational, ngưỡng sụt 0,5",
            _real_default()["ga4_ratio_mode"] == "correlational" and _real_default()["ga4_ratio_collapse_x"] == 0.5)
    h.check("sản phẩm siết correlational → absolute hợp lệ", errs({"ga4_ratio_mode": "absolute"}) == [],
            str(errs({"ga4_ratio_mode": "absolute"})))
    e = errs({"ga4_ratio_mode": "correlational"}, lambda d: d.update(ga4_ratio_mode="absolute"))
    h.check("sản phẩm nới absolute → correlational bị chặn", any("nới" in x and "ga4_ratio_mode" in x for x in e),
            str(e))
    h.check("chế độ lạ ở khối sản phẩm bị chặn", bool(errs({"ga4_ratio_mode": "loose"})))
    h.check("chế độ lạ ở _default bị chặn", bool(errs(default_mut=lambda d: d.update(ga4_ratio_mode="loose"))))
    h.check("ngưỡng sụt nâng 0,5 → 0,7 (chặt hơn) hợp lệ", errs({"ga4_ratio_collapse_x": 0.7}) == [])
    h.check("ngưỡng sụt hạ 0,5 → 0,3 (nới) bị chặn", any("nới" in x for x in errs({"ga4_ratio_collapse_x": 0.3})))
    h.check("ngưỡng sụt > 1 bị chặn (trượt cả khi tỉ lệ ổn định)", bool(errs({"ga4_ratio_collapse_x": 1.5})))
    h.check("_default ngưỡng sụt ≤ 0 bị chặn", bool(errs(default_mut=lambda d: d.update(ga4_ratio_collapse_x=0))))
    h.check("luật siết GA4_RATIO nằm trong TIGHTEN_RULES",
            C.rule_for("integrity.ga4_ratio_mode") == "mode_ge" and C.rule_for("integrity.ga4_ratio_collapse_x") == "ge")


def _real_default() -> dict[str, Any]:
    import json
    from uac_autopilot import config as C
    raw = json.loads((C.CODE_ROOT / "config" / T.POLICY_FILE_NAME).read_text(encoding="utf-8"))
    return raw["_default"]["integrity"]


def _attach_rate(h: Any, tmp: Path) -> None:
    """Tỉ lệ gắn camp thấp (< quality.attach_rate_min): chế độ tương quan không để nó TỰ chặn lệnh."""
    from uac_autopilot import config as C
    from uac_autopilot import quality as Q
    from uac_autopilot._selftests.selftest_quality import gen, organic
    end = WK + timedelta(days=6)
    start = WK - timedelta(days=7 * 10)
    with fakes.fake_root(tmp / "att") as fr:
        ctx = dataclasses.replace(C.product_ctx(fakes.FAKE_CODE), ga4_dataset="example-proj.analytics_0")
        control = C.load_control(fakes.FAKE_CODE, ctx)
        rows = gen("501", n_day=300, start=start, end=end) + organic(start=start, end=end)
        days = []
        d = start
        while d <= end:
            days.append(T.CampaignDay(date=d, customer_id=fakes.FAKE_ACCOUNT, campaign_id="501", campaign_name="501",
                                      app_id=fakes.FAKE_APP, platform=T.Platform.ANDROID,
                                      cell=control.campaigns["501"].cell, managed=True, cost=5400.0, impressions=0,
                                      clicks=0, conversions=600.0, installs=600.0, install_share=1.0, settled=True))
            d += timedelta(days=1)
        bundle = _bundle(days)
        att = Q.attach_rate([r for r in rows if r.traffic_group == "uac"], bundle)
        h.check("dựng: tỉ lệ gắn camp 501 = 0,5 (< 0,85)", abs(att.get("501", 0) - 0.5) < 1e-6, str(att))
        cor = Q.assess_all(ctx, control, _policy(), bundle, as_of=AS_OF, rows=rows)["501"]
        h.check("tương quan + ô không có nguồn: dùng chất lượng GA4 của chính camp (không MẤT DỮ LIỆU)",
                cor.level is T.QualityLevel.CAMPAIGN and cor.state is not T.QualityState.DATA_MISSING
                and any("tương quan" in r for r in cor.reasons), f"{cor.level} {cor.state} {cor.reasons}")
        h.check("tương quan: camp ổn định → được tăng (tỉ lệ gắn thấp tự nó không chặn)",
                Q.direction_allowed(cor, T.Direction.UP, is_pressure=False), f"{cor.state} {cor.reasons}")
        ab = Q.assess_all(ctx, control, _policy("absolute"), bundle, as_of=AS_OF, rows=rows)["501"]
        h.check("tuyệt đối + ô không có nguồn: giữ luật cũ (MẤT DỮ LIỆU)", ab.state is T.QualityState.DATA_MISSING,
                f"{ab.state} {ab.reasons}")
        fakes.write_productperf(fr, fakes.FAKE_CODE, start, end + timedelta(days=4))
        cell = Q.assess_all(ctx, control, _policy(), bundle, as_of=AS_OF, rows=rows)["501"]
        h.check("tương quan + ô có số: vẫn lùi về chất lượng cấp ô như cũ",
                cell.level is T.QualityLevel.CELL and any("cấp ô" in r for r in cell.reasons),
                f"{cell.level} {cell.state} {cell.reasons}")


def _report(h: Any) -> None:
    from uac_autopilot import report as R

    def doc(mode: str) -> dict[str, Any]:
        return {"integrity": {"passed": True, "checks": [{"check": "GA4_RATIO", "ok": True, "detail": "", "numbers": {
            "week": "2026-10-26", "week_end": "2026-11-01", "mode": mode, "ratio": {"111": 0.02, "222": 0.61,
                                                                                   "333": 0.97},
            "band": [0.85, 1.05], "outside_band": ["111", "222"], "collapse_x": 0.5, "no_baseline": ["111"]}}]}}

    lines = R.ga4_ratio_lines(doc("correlational"))
    h.check("báo cáo: dòng tham khảo tỉ lệ 0,61 — chỉ dùng tương quan",
            len(lines) == 1 and "camp 222 0,61" in lines[0] and "chỉ dùng tương quan" in lines[0]
            and "[0,85–1,05]" in lines[0] and "Chưa có tuần nền: camp 111" in lines[0], str(lines))
    notes = R._ga4_corr_notes(doc("correlational"))
    h.check("báo cáo: kết luận chất lượng của camp ngoài dải cũ có ghi chú tương quan",
            set(notes) == {"111", "222"} and "tương quan" in notes["222"] and "0,61" in notes["222"], str(notes))
    lines = R.ga4_ratio_lines(doc("absolute"))
    h.check("báo cáo tuyệt đối: dải là cổng, không ghi chú tương quan ở kết luận",
            lines and "tuyệt đối" in lines[0] and R._ga4_corr_notes(doc("absolute")) == {}, str(lines))
    h.check("báo cáo: không có số GA4_RATIO → không in dòng", R.ga4_ratio_lines({"integrity": {"checks": []}}) == [])


def run(tmp: Path) -> T.SelftestResult:
    from uac_autopilot._selftests import Harness
    h = Harness("ga4_ratio")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        h.guarded("cổng GA4_RATIO", lambda: _gate_cases(h))
        h.guarded("bên dùng GA4_RATIO", lambda: _consumers(h))
        h.guarded("validator", lambda: _validator(h))
        h.guarded("tỉ lệ gắn camp", lambda: _attach_rate(h, tmp))
        h.guarded("báo cáo", lambda: _report(h))
    return h.result()
