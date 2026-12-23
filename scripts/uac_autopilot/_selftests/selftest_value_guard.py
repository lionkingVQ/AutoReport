"""Selftest nhóm value_guard — phanh giá trị LTV/CAC cấp thị trường (SPEC v2 §C, rep_37) nối vào UAC, offline, ZZ giả.

VG1 cấu hình: policy `_default.value_guard` đủ khoá + miền hợp lệ (k_min > 1, thiếu khoá, nhịp tuần sai → lỗi); khối
    sản phẩm chỉ được SIẾT (k_max lớn hơn / k_min nhỏ hơn → lỗi; nhỏ hơn → hợp lệ; nhịp tuần là định nghĩa → eq);
    control: khối value_guard băm vào control_sha, khối sai KHÔNG ném (lỗi vào value_guard_errors).
VG2 tính một thị trường (value_guard.assess_all trên BusMetrics giả): LTV/CAC < mục tiêu → k = 0,85 (bước 15 %), siết,
    chặn nới, k áp trần = 0,85; LTV/CAC > mục tiêu (mục tiêu suy từ Me/Re KPI × ads_share) → k > 1, mở nới, nhưng
    k áp trần = 1,0 (UAC không tự nới); thị trường không có mục tiêu → trung tính; dòng sổ VALUE_FACTOR tái lập đúng k
    (replay_entry); enabled false → tính + in nhưng không áp; không khai khối → tính năng vắng.
VG3 đọc lỗi = từ chối nới: khối control sai khi đang bật / policy thiếu khoá → mọi thị trường chặn nới, k 1,0, không
    ném; BusMetrics cũ: chưa có lần hợp lệ → về 1,0; lần hợp lệ ≤ stale_max_days → giữ k cũ; quá hạn → về 1,0.
VG4 nhịp + sổ: lần tính < cadence_days → dùng lại (không ghi trùng); lượt QUALITY tính lại; hôm nay đã tính → dùng
    lại kể cả lượt QUALITY thử lại; lần ÁP và lần SHADOW không trộn k; r < infeasible_ratio liên tiếp
    infeasible_weeks lần → ngừng cắt (INFEASIBLE_HOLD, giữ k cũ) + cờ infeasible.
VG5 qua analyze: k nhân trần tháng ở CẢ phong bì ngày lẫn nhịp volume (trần gốc giữ nguyên trong monthly_budget);
    thị trường k > 1 không đổi phong bì; ENVELOPE_EXPAND bị chặn khi `block`, giữ + căn cứ khi `open`; báo cáo có mục
    LTV/CAC (mục tiêu, k) + JSON khối value_guard, cổng hình thức không chặn; MA-kiểu enabled false: chỉ in.
VG6 KPI không khả thi Me/Re: runner, sổ có 3 lần dưới ngưỡng → D22 (P1) + cảnh báo VALUE_INFEASIBLE + KPI_REVIEW
    trigger VALUE_INFEASIBLE (after None, T3, không giữ ô ở sàn); record_value ghi đúng một dòng VALUE_FACTOR, lượt
    sau cùng ngày dùng lại.
VG7 job tuần: pull_commands thêm `powerbi_api_pull.py --product ZZ --start as_of−35 --end as_of−1` CHỈ khi có khối
    value_guard và chỉ ở nhóm tuần; lệnh hỏng → soft_failed + khoảng trống dữ liệu, không vào `failed` (không chặn
    RUN_DONE của lượt QUALITY).
"""
from __future__ import annotations

import copy
import dataclasses
import json
import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
AS_OF = date(2026, 11, 4)
NOW = datetime(2026, 11, 4, 3, 30, tzinfo=timezone.utc)
BM_START = date(2026, 6, 1)
VG_POLICY = copy.deepcopy(fakes.SAMPLE_POLICY["_default"]["value_guard"])


def _vg_cfg(*, enabled: bool = True, m1_target: float = 2.0) -> dict:
    """M1: mục tiêu khai thẳng (LTV/CAC thực 1,0 → r = 0,5); M2: suy từ Me/Re KPI 0,5 × ads_share 0,8 = mục tiêu 2,5
    (LTV/CAC thực 3,0 → r = 1,2). Thị trường giả, số giả."""
    return {"enabled": enabled, "metric": "ltv_cac", "scope": "market", "revenue_basis": "re", "cost_basis": "ads_only",
            "platforms": ["iOS", "Adr", "Web"],
            "targets": {"M1": {"2026": m1_target}},
            "derive_from_me_re": {"me_re_kpi": {"M2": {"2026": 0.5}}, "kpi_me_basis": "total_me",
                                  "ads_share": {"M2": 0.8}, "source": "selftest (giả)"}}


def _bm(fr, *, m1_end: date = AS_OF - timedelta(days=1), m2_end: date = AS_OF - timedelta(days=1)) -> None:
    fakes.write_busmetrics(fr, "M1", BM_START, m1_end, re_day=100.0, me_day=100.0)
    fakes.write_busmetrics(fr, "M2", BM_START, m2_end, re_day=300.0, me_day=100.0)


def _control(fr, vg) -> T.ControlFile:
    from uac_autopilot import config as C
    raw = fakes.sample_control(CODE)
    if vg is not None:
        raw["value_guard"] = vg
    fr.write_control(raw)
    return C.load_control(CODE)


def _pol():
    from uac_autopilot import config as C
    return C.load_policy(CODE)


def _line(seq: int, d: date, market: str, *, k: float, r, applied: bool = True, weeks_below: int = 0,
          weekly: bool = False) -> dict:
    return {"seq": seq, "event": T.LedgerEvent.VALUE_FACTOR.value,
            "detail": {"market": market, "as_of": d.isoformat(), "applied": applied, "k": k, "expand": "block",
                       "weekly": weekly,
                       "weeks_below": weeks_below, "target": 2.0, "action": "ADJUST_DOWN",
                       "inputs": {"r": r, "prev_k": None, "cv": 0.0, "stale_for_days": 0, "weeks_below": 0}}}


# ----------------------------------------------------------------------------- VG1
def _t_config(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    pol = copy.deepcopy(fakes.SAMPLE_POLICY)
    h.check("VG1 policy mẫu hợp lệ (có value_guard)", C.validate_policy(pol) == [], str(C.validate_policy(pol)[:2]))
    h.check("VG1 value_guard nằm trong REQUIRED_SECTIONS", "value_guard" in C.REQUIRED_SECTIONS)
    bad = copy.deepcopy(pol)
    bad["_default"]["value_guard"]["k_min"] = 1.2
    h.check("VG1 k_min > 1 → policy lỗi", any("k_min" in e for e in C.validate_policy(bad)), str(C.validate_policy(bad)))
    bad2 = copy.deepcopy(pol)
    del bad2["_default"]["value_guard"]["gain"]
    h.check("VG1 thiếu khoá gain → policy lỗi", any("gain" in e for e in C.validate_policy(bad2)))
    bad3 = copy.deepcopy(pol)
    bad3["_default"]["value_guard"]["cadence_days"] = 0
    h.check("VG1 cadence_days 0 → policy lỗi", any("cadence_days" in e for e in C.validate_policy(bad3)))
    loose = copy.deepcopy(pol)
    loose[CODE] = {"value_guard": {"k_max": 1.5}}
    h.check("VG1 khối sản phẩm NỚI k_max → lỗi siết", any("k_max" in e for e in C.validate_policy(loose)),
            str(C.validate_policy(loose)))
    loose2 = copy.deepcopy(pol)
    loose2[CODE] = {"value_guard": {"k_min": 0.5}}
    h.check("VG1 khối sản phẩm hạ k_min (cắt sâu hơn được) → lỗi siết",
            any("k_min" in e for e in C.validate_policy(loose2)))
    tight = copy.deepcopy(pol)
    tight[CODE] = {"value_guard": {"k_max": 1.1, "k_min": 0.8, "step_max_pct": 10}}
    h.check("VG1 khối sản phẩm SIẾT k_max/k_min/bước → hợp lệ", C.validate_policy(tight) == [],
            str(C.validate_policy(tight)))
    eq = copy.deepcopy(pol)
    eq[CODE] = {"value_guard": {"cadence_days": 3}}
    h.check("VG1 nhịp tuần là định nghĩa (eq) → đổi là lỗi", any("cadence_days" in e for e in C.validate_policy(eq)))
    h.check("VG1 TIGHTEN_RULES có mọi khoá value_guard", all(f"value_guard.{k}" in C.TIGHTEN_RULES
                                                              for k in VG_POLICY))

    with fakes.fake_root(tmp / "vg1") as fr:
        c0 = _control(fr, None)
        c1 = _control(fr, _vg_cfg())
        h.check("VG1 control: khối value_guard nạp, không lỗi", c1.value_guard is not None and c1.value_guard_errors == [],
                str(c1.value_guard_errors))
        h.check("VG1 control: value_guard băm vào control_sha", c0.sha != c1.sha)
        c2 = _control(fr, _vg_cfg(m1_target=2.5))
        h.check("VG1 control: đổi mục tiêu → đổi control_sha (về SHADOW)", c2.sha != c1.sha)
        broken = _vg_cfg()
        del broken["derive_from_me_re"]["ads_share"]
        c3 = h.guarded("VG1 control: khối sai không ném", lambda: _control(fr, broken))
        h.check("VG1 control: thiếu ads_share khi cơ sở chi phí khác → lỗi khai báo (không âm thầm 1/Me/Re)",
                c3 is not None and any("ads_share" in e for e in c3.value_guard_errors),
                str(c3.value_guard_errors if c3 else None))


# ----------------------------------------------------------------------------- VG2 + VG3 + VG4
def _t_assess(h: Harness, tmp: Path) -> None:
    from uac_autopilot import value_guard as VG
    with fakes.fake_root(tmp / "vg2") as fr:
        _bm(fr)
        pol = _pol()
        ctl = _control(fr, _vg_cfg())
        va = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=[], as_of=AS_OF)
        m1, m2 = va["markets"].get("M1") or {}, va["markets"].get("M2") or {}
        h.check("VG2 khối bật → applied", va["present"] and va["enabled"] and va["applied"] and not va["errors"],
                str(va.get("errors")))
        h.check("VG2 M1 LTV/CAC 28 ngày = 1,0, mục tiêu 2,0 → r = 0,5",
                abs((m1.get("ratio") or 0) - 1.0) < 1e-9 and m1.get("target") == 2.0 and abs(m1.get("r") - 0.5) < 1e-9,
                str({k: m1.get(k) for k in ("ratio", "target", "r", "data_reasons")}))
        h.check("VG2 M1 cửa sổ 28 ngày kết thúc D−3", m1.get("window_end") == (AS_OF - timedelta(days=3)).isoformat()
                and m1.get("window_days") == 28 and m1.get("days_covered") == 28)
        h.check("VG2 M1 siết một bước tối đa: k 0,85, ADJUST_DOWN, chặn nới, k áp trần 0,85",
                m1.get("k") == 0.85 and m1.get("action") == "ADJUST_DOWN" and m1.get("expand") == "block"
                and m1.get("k_env") == 0.85, str({k: m1.get(k) for k in ("k", "action", "expand", "k_env")}))
        h.check("VG2 M2 mục tiêu suy từ Me/Re KPI × ads_share = 2,5",
                abs((m2.get("target") or 0) - 2.5) < 1e-9 and m2.get("target_source") == "derive_from_me_re"
                and m2.get("ads_share") == 0.8, str({k: m2.get(k) for k in ("target", "target_source")}))
        exp_k = round(1.0 * math.exp(0.5 * math.log(1.2) / (1 - 0.24)), 4)
        h.check("VG2 M2 r = 1,2 ngoài vùng chết → k > 1, mở nới, nhưng k áp trần = 1,0 (UAC không tự nới)",
                m2.get("k") == exp_k and m2.get("expand") == "open" and m2.get("k_env") == 1.0,
                str({k: m2.get(k) for k in ("k", "expand", "k_env")}) + f" kỳ vọng {exp_k}")
        h.check("VG2 k_env_for: M1 0,85 · M2 None (không áp)",
                VG.k_env_for(va, "M1") == 0.85 and VG.k_env_for(va, "M2") is None)
        e1 = m1.get("entry") or {}
        h.check("VG2 dòng sổ VALUE_FACTOR đủ đầu vào", e1.get("event") == "VALUE_FACTOR"
                and set((e1.get("detail") or {}).get("inputs") or {}) == {"r", "prev_k", "cv", "stale_for_days",
                                                                       "weeks_below"})
        for mk, mm in (("M1", m1), ("M2", m2)):
            rp = VG.replay_entry((mm.get("entry") or {}).get("detail") or {}, pol)
            h.check(f"VG2 {mk}: tính lại từ dòng sổ ra đúng k (tái lập được)", rp.get("k") == mm.get("k"),
                    f"{rp.get('k')} vs {mm.get('k')}")
        rows = VG.ledger_entries(va)
        h.check("VG2 ledger_entries: một dòng / thị trường, JSON được",
                len(rows) == 2 and json.dumps(rows, allow_nan=False) is not None)
        # thị trường không có mục tiêu → trung tính
        no_t = _vg_cfg()
        no_t["targets"] = {"M1": {"2027": 2.0}}
        va_nt = VG.assess_all(code=CODE, control=_control(fr, no_t), policy=pol, lines=[], as_of=AS_OF)
        n1 = va_nt["markets"]["M1"]
        h.check("VG2 tháng chưa khai mục tiêu → NO_TARGET, k 1,0, trung tính (vẫn in LTV/CAC)",
                n1.get("action") == "NO_TARGET" and n1.get("k_env") == 1.0 and n1.get("expand") == "neutral"
                and n1.get("ratio") is not None, str(n1.get("action")))
        # enabled false → tính + in, không áp
        va_off = VG.assess_all(code=CODE, control=_control(fr, _vg_cfg(enabled=False)), policy=pol, lines=[],
                               as_of=AS_OF)
        o1 = va_off["markets"]["M1"]
        h.check("VG2 enabled false: vẫn tính k 0,85 nhưng không áp (k_env 1,0, trung tính, applied false)",
                not va_off["applied"] and o1.get("k") == 0.85 and o1.get("k_env") == 1.0
                and o1.get("expand") == "neutral" and VG.k_env_for(va_off, "M1") is None)
        va_none = VG.assess_all(code=CODE, control=_control(fr, None), policy=pol, lines=[], as_of=AS_OF)
        h.check("VG2 không khai khối → tính năng vắng (không thị trường, không dòng sổ)",
                va_none["present"] is False and va_none["markets"] == {} and VG.ledger_entries(va_none) == [])

        # ---- VG3 đọc lỗi = từ chối nới
        broken = _vg_cfg()
        broken["revenue_basis"] = "doanh_thu_la"
        va_b = h.guarded("VG3 khối sai: không ném", lambda: VG.assess_all(
            code=CODE, control=_control(fr, broken), policy=pol, lines=[], as_of=AS_OF))
        h.check("VG3 khối sai khi bật → mọi thị trường chặn nới, k 1,0, CONFIG_ERROR",
                va_b is not None and va_b["errors"] and all(
                    m.get("expand") == "block" and m.get("k_env") == 1.0 and m.get("action") == "CONFIG_ERROR"
                    for m in va_b["markets"].values()) and set(va_b["markets"]) == {"M1", "M2"},
                str(va_b and {k: (v.get("expand"), v.get("action")) for k, v in va_b["markets"].items()}))
        bad_pol = dataclasses.replace(pol, params=copy.deepcopy(pol.params))
        del bad_pol.params["value_guard"]["k_min"]
        va_p = VG.assess_all(code=CODE, control=_control(fr, _vg_cfg()), policy=bad_pol, lines=[], as_of=AS_OF)
        h.check("VG3 policy thiếu k_min → chặn nới, không áp, không ném",
                va_p["errors"] and all(m.get("expand") == "block" and m.get("k_env") == 1.0
                                       for m in va_p["markets"].values()))
    with fakes.fake_root(tmp / "vg3") as fr:
        _bm(fr, m1_end=AS_OF - timedelta(days=10))   # M1 cũ: mới tới D−10, cuối cửa sổ D−3
        pol = _pol()
        ctl = _control(fr, _vg_cfg())
        va = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=[], as_of=AS_OF)
        s1 = va["markets"]["M1"]
        h.check("VG3 BusMetrics cũ, chưa từng có số hợp lệ → về 1,0 + chặn nới (STALE_RESET)",
                s1.get("action") == "STALE_RESET" and s1.get("k") == 1.0 and s1.get("expand") == "block"
                and s1.get("ratio") is None and any("cũ hơn" in x for x in s1.get("data_reasons") or []),
                str({k: s1.get(k) for k in ("action", "k", "data_reasons")}))
        lines = [_line(1, AS_OF - timedelta(days=7), "M1", k=0.85, r=0.5)]
        s2 = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=lines, as_of=AS_OF, recompute=True)["markets"]["M1"]
        h.check("VG3 số cũ, lần hợp lệ cách 7 ngày (≤ stale_max_days) → GIỮ k cũ 0,85, chặn nới",
                s2.get("action") == "STALE_HOLD" and s2.get("k") == 0.85 and s2.get("expand") == "block"
                and s2.get("k_env") == 0.85, str({k: s2.get(k) for k in ("action", "k")}))
        lines2 = [_line(1, AS_OF - timedelta(days=9), "M1", k=0.85, r=0.5)]
        s3 = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=lines2, as_of=AS_OF)["markets"]["M1"]
        h.check("VG3 số cũ quá stale_max_days → về 1,0, vẫn chặn nới",
                s3.get("action") == "STALE_RESET" and s3.get("k") == 1.0 and s3.get("expand") == "block",
                str({k: s3.get(k) for k in ("action", "k")}))

    # ---- VG4 nhịp + sổ
    with fakes.fake_root(tmp / "vg4") as fr:
        _bm(fr)
        pol = _pol()
        ctl = _control(fr, _vg_cfg())
        recent = [_line(1, AS_OF - timedelta(days=2), "M1", k=0.92, r=0.5)]
        c = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=recent, as_of=AS_OF)["markets"]["M1"]
        h.check("VG4 lần tính cách 2 ngày (< cadence) → dùng lại k 0,92, không dòng sổ mới",
                c.get("fresh") is False and c.get("k") == 0.92 and c.get("entry") is None
                and c.get("carried_from") == (AS_OF - timedelta(days=2)).isoformat(), str(c.get("k")))
        q = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=recent, as_of=AS_OF, recompute=True)["markets"]["M1"]
        h.check("VG4 lượt QUALITY tuần → tính lại từ k trước 0,92 (bước ≤ 15 %)",
                q.get("fresh") is True and q.get("k") == round(0.92 * 0.85, 4) and q.get("prev_k") == 0.92,
                str({k: q.get(k) for k in ("k", "prev_k")}))
        old = [_line(1, AS_OF - timedelta(days=7), "M1", k=0.92, r=0.5)]
        o = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=old, as_of=AS_OF)["markets"]["M1"]
        h.check("VG4 lần tính đủ cadence_days → lượt thường cũng tính lại", o.get("fresh") is True)
        today = [_line(1, AS_OF, "M1", k=0.77, r=0.5, weekly=True)]
        t = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=today, as_of=AS_OF, recompute=True)["markets"]["M1"]
        h.check("VG4 hôm nay lượt tuần đã tính → lượt QUALITY thử lại dùng lại (không ghi trùng)",
                t.get("fresh") is False and t.get("k") == 0.77 and t.get("entry") is None)
        tm = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=today, as_of=AS_OF)["markets"]["M1"]
        h.check("VG4 hôm nay đã tính → lượt thường dùng lại (không ghi trùng)",
                tm.get("fresh") is False and tm.get("k") == 0.77 and tm.get("entry") is None)
        shadow = [_line(1, AS_OF - timedelta(days=7), "M1", k=0.7, r=0.5, applied=False)]
        sh = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=shadow, as_of=AS_OF)["markets"]["M1"]
        h.check("VG4 lần SHADOW (applied false) không làm k trước của lần ÁP → bắt đầu từ 1,0",
                sh.get("fresh") is True and sh.get("prev_k") == 1.0 and sh.get("k") == 0.85,
                str({k: sh.get(k) for k in ("prev_k", "k")}))
        streak = [_line(1, AS_OF - timedelta(days=7), "M1", k=0.75, r=0.5, weeks_below=3)]
        inf = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=streak, as_of=AS_OF)["markets"]["M1"]
        h.check("VG4 r < infeasible_ratio lần thứ 4 liên tiếp → INFEASIBLE_HOLD: ngừng cắt, giữ k 0,75, cờ infeasible",
                inf.get("action") == "INFEASIBLE_HOLD" and inf.get("k") == 0.75 and inf.get("infeasible") is True
                and inf.get("weeks_below") == 4, str({k: inf.get(k) for k in ("action", "k", "weeks_below")}))
        streak_old = [_line(1, AS_OF - timedelta(days=30), "M1", k=0.75, r=0.5, weeks_below=3)]
        so = VG.assess_all(code=CODE, control=ctl, policy=pol, lines=streak_old, as_of=AS_OF)["markets"]["M1"]
        h.check("VG4 chuỗi dưới ngưỡng đứt (lần trước cách 30 ngày) → đếm lại từ 1, chưa infeasible",
                so.get("weeks_below") == 1 and so.get("infeasible") is False)

    # ---- VG4 lịch thật (phản biện v2 C): MAIN 10:00 thứ Năm tới nhịp TRƯỚC khi QUALITY 13:45 kéo BusMetrics mới
    t0 = AS_OF - timedelta(days=7)
    prior = [_line(1, t0, "M1", k=0.85, r=0.5, weekly=True)]
    with fakes.fake_root(tmp / "vg4_main") as fr:
        _bm(fr, m1_end=t0 - timedelta(days=1), m2_end=t0 - timedelta(days=1))   # số kéo tuần trước
        main = VG.assess_all(code=CODE, control=_control(fr, _vg_cfg()), policy=_pol(), lines=prior,
                             as_of=AS_OF)["markets"]["M1"]
    h.check("VG4 MAIN 10:00 (số cũ) tới nhịp → tính trên số cũ, ghi dòng lượt thường (weekly false)",
            main.get("fresh") is True and main.get("entry") is not None
            and (main["entry"].get("detail") or {}).get("weekly") is False, str(main.get("action")))
    led = prior + [{"seq": 2, "event": T.LedgerEvent.VALUE_FACTOR.value, "detail": (main.get("entry") or {}).get("detail")}]
    with fakes.fake_root(tmp / "vg4_quality") as fr:
        _bm(fr)                                                                 # QUALITY vừa kéo số mới tới D−1
        ctl_q, pol_q = _control(fr, _vg_cfg()), _pol()
        q2 = VG.assess_all(code=CODE, control=ctl_q, policy=pol_q, lines=led, as_of=AS_OF, recompute=True)["markets"]["M1"]
        ref = VG.assess_all(code=CODE, control=ctl_q, policy=pol_q, lines=prior, as_of=AS_OF,
                            recompute=True)["markets"]["M1"]
        h.check("VG4 QUALITY 13:45 cùng ngày → TÍNH LẠI trên số mới (không dùng lại dòng MAIN), ghi dòng mới weekly",
                q2.get("fresh") is True and q2.get("action") == ref.get("action") and q2.get("k") == ref.get("k")
                and q2.get("r") == 0.5 and q2.get("prev_k") == 0.85
                and ((q2.get("entry") or {}).get("detail") or {}).get("weekly") is True,
                str({x: q2.get(x) for x in ("fresh", "action", "k", "r", "prev_k", "carried_from")}))
        led2 = led + [{"seq": 3, "event": T.LedgerEvent.VALUE_FACTOR.value, "detail": (q2.get("entry") or {}).get("detail")}]
        q3 = VG.assess_all(code=CODE, control=ctl_q, policy=pol_q, lines=led2, as_of=AS_OF, recompute=True)["markets"]["M1"]
        h.check("VG4 QUALITY thử lại sau đó → dùng lại dòng của lượt tuần (seq lớn hơn), không ghi trùng",
                q3.get("fresh") is False and q3.get("k") == q2.get("k") and q3.get("entry") is None)

    # ---- phản biện v2 (C): nền tảng có chi vắng file / tên nền tảng sai → đọc lỗi, KHÔNG thổi phồng LTV/CAC rồi mở nới
    with fakes.fake_root(tmp / "vg_absent") as fr:
        fakes.write_busmetrics(fr, "M1", BM_START, AS_OF - timedelta(days=1), re_day=100.0, me_day=100.0)
        fakes.write_busmetrics(fr, "M2", BM_START, AS_OF - timedelta(days=1), re_day=300.0, me_day=100.0,
                               platforms=("iOS",))                     # M2 mất file Adr
        va_a = VG.assess_all(code=CODE, control=_control(fr, _vg_cfg()), policy=_pol(), lines=[], as_of=AS_OF)
        m2a = va_a["markets"].get("M2") or {}
        h.check("VG3 M2 thiếu file Adr (nền tảng có chi khai trong platforms) → không có r, không mở nới chi",
                m2a.get("r") is None and m2a.get("expand") != "open"
                and any("thiếu file BusMetrics" in x for x in m2a.get("data_reasons") or []),
                str({x: m2a.get(x) for x in ("r", "expand", "action", "data_reasons")}))
        bad_pl = _vg_cfg()
        bad_pl["platforms"] = ["iOS", "Android", "Web"]
        va_b = VG.assess_all(code=CODE, control=_control(fr, bad_pl), policy=_pol(), lines=[], as_of=AS_OF)
        h.check("VG1 platforms khai tên ngoài BusMetrics ('Android') → cấu hình lỗi, mọi thị trường chặn nới",
                bool(va_b.get("errors")) and all((x or {}).get("expand") == "block"
                                                 for x in (va_b.get("markets") or {}).values()),
                str(va_b.get("errors"))[:200])


# ----------------------------------------------------------------------------- VG5 + VG6
def _session(fr, tmp: Path, name: str, *, runner: bool = False, slot: T.RunSlot = T.RunSlot.ADHOC):
    from uac_autopilot import run as R
    kw = dict(is_runner=True, worktree=(True, "selftest")) if runner else dict(report_only=True, is_runner=False)
    sess = R.open_session(CODE, slot=slot, now=NOW, out_dir=tmp / name, **kw)
    return R, sess


def _t_pipeline(h: Harness, tmp: Path) -> None:
    from uac_autopilot import policy as P
    from uac_autopilot import stats as S
    with fakes.fake_root(tmp / "vg5") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        _bm(fr)
        _control(fr, None)
        R, s0 = _session(fr, tmp, "o0")
        a0 = R.analyze(s0)
        _control(fr, _vg_cfg())
        R, s1 = _session(fr, tmp, "o1")
        a1 = R.analyze(s1)
        c0, c1 = a0.cells[fakes.CELL_M1], a1.cells[fakes.CELL_M1]
        mb = float(c0.monthly_budget)
        h.check("VG5 ô M1: hệ số 0,85 nhân trần tháng (budget_factor + trần hiệu lực), trần gốc giữ nguyên",
                c1.budget_factor == 0.85 and abs(c1.monthly_budget_eff - 0.85 * mb) < 1e-6
                and c1.monthly_budget == mb and c0.budget_factor is None,
                str((c1.budget_factor, c1.monthly_budget_eff, c1.monthly_budget)))
        dim = c1.days_in_month
        env_exp = S.envelope_day(0.85 * mb, c1.spend_mtd, dim - c1.days_elapsed, dim,
                                 front_load_x=float(s1.policy.get("regime.envelope_front_load_x")),
                                 daily_ceiling=None)
        h.check("VG5 phong bì ngày tính trên trần × k", c1.envelope_day is not None
                and abs(c1.envelope_day - env_exp) < 1e-6 and c1.envelope_day < c0.envelope_day,
                f"{c1.envelope_day} vs {env_exp} (gốc {c0.envelope_day})")
        h.check("VG5 nhịp volume tính trên trần × k (= nhịp gốc ÷ 0,85)",
                c0.pace and c1.pace and abs(c1.pace - c0.pace / 0.85) < 1e-9, f"{c0.pace} → {c1.pace}")
        c2 = a1.cells[fakes.CELL_M2]
        h.check("VG5 ô M2 (k > 1): phong bì + nhịp KHÔNG đổi (UAC không tự nới)",
                c2.budget_factor is None and abs(c2.envelope_day - a0.cells[fakes.CELL_M2].envelope_day) < 1e-9
                and (c2.value_guard or {}).get("expand") == "open")
        h.check("VG5 CellMetrics.value_guard mang LTV/CAC + mục tiêu + k",
                (c1.value_guard or {}).get("k") == 0.85 and (c1.value_guard or {}).get("target") == 2.0)
        # ENVELOPE_EXPAND: block bỏ, open giữ + căn cứ, ratchet không bị chặn
        base = next((x.proposal for x in a1.actions), None)
        if base is None:
            h.check("VG5 có đề xuất mẫu để dựng ENVELOPE_EXPAND", False, "a1.actions rỗng")
        else:
            ee = dataclasses.replace(base, rule_id=T.RuleId.ENVELOPE_EXPAND, field=None, evidence={"expand_pct": 5},
                                     manual_text="Mở rộng phong bì.")
            rt = dataclasses.replace(base, rule_id=T.RuleId.RATCHET, field=None, evidence={})
            notes: list[str] = []
            kept = P._value_gate_envelope(fakes.CELL_M1, [ee, rt], c1, notes)
            h.check("VG5 k < 1 → bỏ ENVELOPE_EXPAND, giữ RATCHET, ghi chú lý do",
                    [p.rule_id for p in kept] == [T.RuleId.RATCHET] and notes and "phanh giá trị" in notes[0],
                    str(notes))
            kept2 = P._value_gate_envelope(fakes.CELL_M2, [dataclasses.replace(ee)], c2, [])
            h.check("VG5 k > 1 → giữ ENVELOPE_EXPAND kèm căn cứ LTV/CAC (không float thô)",
                    len(kept2) == 1 and (kept2[0].evidence or {}).get("value_guard", {}).get("market") == "M2"
                    and "LTV/CAC 28 ngày" in kept2[0].manual_text and "3,00" in kept2[0].manual_text,
                    kept2[0].manual_text if kept2 else "")
            neutral = dataclasses.replace(c1, value_guard={})
            h.check("VG5 chưa khai phanh giá trị → ENVELOPE_EXPAND như cũ",
                    len(P._value_gate_envelope(fakes.CELL_M1, [dataclasses.replace(ee)], neutral, [])) == 1)
        h.check("VG5 lượt báo cáo không có ENVELOPE_EXPAND nào ở ô bị chặn",
                not any(p.rule_id is T.RuleId.ENVELOPE_EXPAND and p.cell == fakes.CELL_M1 for p in a1.plan.envelope))
        res = R.build_report(s1, a1)
        doc = json.loads(Path(res["paths"]["decisions"]).read_text(encoding="utf-8"))
        md = Path(res["paths"]["report"]).read_text(encoding="utf-8")
        vgd = doc.get("value_guard") or {}
        h.check("VG5 JSON quyết định: khối value_guard (đang áp, 2 thị trường, không kèm dòng sổ)",
                vgd.get("applied") is True and set(vgd.get("markets") or {}) == {"M1", "M2"}
                and "entry" not in json.dumps(vgd), str(vgd)[:200])
        sec = md[md.find("LTV/CAC theo thị trường"):][:1500]
        h.check("VG5 báo cáo: mục LTV/CAC có LTV/CAC 28 ngày, mục tiêu, hệ số k, đang áp",
                "LTV/CAC theo thị trường" in md and "| M1 | 1,00 | 100,0% | 2,00 | khai thẳng | 0,50 | 0,85 | 0,85 |" in sec
                and "ĐANG ÁP" in sec and "suy từ Me/Re KPI 50,0% × phần chi quảng cáo 80,0%" in sec, sec[:700])
        h.check("VG5 báo cáo qua cổng hình thức", str(res["paths"].get("lint_blocking")) == "0", str(res["paths"]))
        # enabled false (kiểu bản nháp MA): chỉ in, không áp
        _control(fr, _vg_cfg(enabled=False))
        R, s2 = _session(fr, tmp, "o2")
        a2 = R.analyze(s2)
        h.check("VG5 enabled false: phong bì + nhịp như không có phanh", a2.cells[fakes.CELL_M1].budget_factor is None
                and abs(a2.cells[fakes.CELL_M1].envelope_day - c0.envelope_day) < 1e-9)
        md2 = Path(R.build_report(s2, a2)["paths"]["report"]).read_text(encoding="utf-8")
        h.check("VG5 enabled false: báo cáo ghi CHƯA ÁP + vẫn in k", "CHƯA ÁP" in md2 and "chưa áp" in md2)

    # ---- VG6 KPI Me/Re không khả thi (runner, sổ thật có HMAC)
    with fakes.fake_root(tmp / "vg6") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        _bm(fr)
        _control(fr, _vg_cfg())
        from uac_autopilot import ledger as L
        key = fakes.FAKE_SECRET_KEYS["ledger"]
        prior = []
        for i, back in enumerate((21, 14, 7)):
            ln = _line(0, AS_OF - timedelta(days=back), "M1", k=0.85 if i == 0 else 0.75, r=0.5, weeks_below=i + 1)
            prior.append({"event": ln["event"], "actor": "system", "note": "selftest", "detail": ln["detail"]})
        L.append_many(CODE, prior, key=key, now=NOW - timedelta(days=1))
        R, s = _session(fr, tmp, "o6", runner=True)
        h.check("VG6 phiên runner ghi được sổ", s.can_write, str(s.notes[:3]))
        a = R.analyze(s)
        vm = a.value["markets"]["M1"]
        h.check("VG6 lần thứ 4 dưới ngưỡng → infeasible, ngừng cắt (k giữ 0,75)",
                vm.get("infeasible") is True and vm.get("k") == 0.75 and vm.get("action") == "INFEASIBLE_HOLD",
                str({k: vm.get(k) for k in ("action", "k", "weeks_below")}))
        d22 = [f for f in a.flags if f.code is T.DiagCode.D22]
        h.check("VG6 cờ D22 (P1) ở ô của thị trường", len(d22) == 1 and d22[0].p is T.Priority.P1
                and d22[0].cell == fakes.CELL_M1, str([(f.code.value, f.cell) for f in d22]))
        h.check("VG6 cảnh báo P1 VALUE_INFEASIBLE (số định dạng kiểu Việt)",
                any(x.get("code") == "VALUE_INFEASIBLE" and x.get("p") == "P1" and "1,00" in x.get("text", "")
                    for x in s.alerts), str([x.get("code") for x in s.alerts]))
        kr = [p for p in a.plan.envelope if p.rule_id is T.RuleId.KPI_REVIEW
              and (p.evidence or {}).get("trigger") == "VALUE_INFEASIBLE"]
        h.check("VG6 KPI_REVIEW nêu Me/Re: một đề xuất cho thị trường, after None, có Me/Re + 3 phương án",
                len(kr) == 1 and kr[0].after is None and "Me/Re" in kr[0].manual_text
                and "(a)" in kr[0].manual_text and "(c)" in kr[0].manual_text, str(kr[0].manual_text if kr else a.plan.notes))
        acts = [x for x in a.actions if x.proposal.rule_id is T.RuleId.KPI_REVIEW]
        h.check("VG6 KPI_REVIEW Me/Re phân bậc T3", acts and acts[0].classification.action_class is T.ActionClass.T3,
                str([x.classification for x in acts][:1]) if acts else "không có action")
        from uac_autopilot import kpi_feasibility as KF
        fake_act = acts[0] if acts else None
        h.check("VG6 KPI_REVIEW Me/Re không giữ ô ở sàn / không tính là bị chặn",
                fake_act is not None and KF.is_value_review(fake_act))
        n0 = len(s.lines)
        w = R.record_value(s, a)
        new = [x for x in s.lines[n0:] if x.get("event") == "VALUE_FACTOR"]
        h.check("VG6 record_value ghi đúng 2 dòng VALUE_FACTOR (M1, M2) vào sổ có HMAC",
                len(w) == 2 and len(new) == 2 and all(x.get("hash") for x in new), f"{len(w)} / {len(new)}")
        ok, _, why = L.verify_chain([dict(x) for x in L.read(CODE)], key)
        h.check("VG6 chuỗi băm sổ vẫn nguyên sau khi ghi", ok, why)
        rp = value_replay = None
        try:
            from uac_autopilot import value_guard as VG
            m1_line = next(x for x in new if (x.get("detail") or {}).get("market") == "M1")
            value_replay = VG.replay_entry(m1_line["detail"], s.policy)
            rp = value_replay.get("k")
        except Exception as exc:  # noqa: BLE001
            rp = f"{type(exc).__name__}: {exc}"
        h.check("VG6 dòng sổ đã ghi tính lại ra đúng k", rp == 0.75, str(rp))
        a_again = R.analyze(s)
        h.check("VG6 lượt sau cùng ngày dùng lại lần tính (không ghi trùng)",
                a_again.value["markets"]["M1"].get("fresh") is False and R.record_value(s, a_again) == [])


# ----------------------------------------------------------------------------- VG7
def _t_pull(h: Harness, tmp: Path) -> None:
    with fakes.fake_root(tmp / "vg7") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        _control(fr, None)
        R, s0 = _session(fr, tmp, "p0", runner=True)
        cmds0 = R.pull_commands(s0, google=False, ga4=True, busmetrics=True)
        h.check("VG7 không khai value_guard → không kéo BusMetrics",
                not any("powerbi_api_pull.py" in " ".join(c) for c in cmds0))
        _control(fr, _vg_cfg(enabled=False))
        R, s = _session(fr, tmp, "p1", runner=True)
        cmds = R.pull_commands(s, google=False, ga4=True, busmetrics=True)
        bm = [c for c in cmds if str(c[1]).endswith("powerbi_api_pull.py")]
        h.check("VG7 có khối (kể cả đang tắt) → một lệnh kéo BusMetrics [as_of − 35, as_of − 1]",
                len(bm) == 1 and bm[0][2:] == ["--product", CODE, "--start", (AS_OF - timedelta(days=35)).isoformat(),
                                               "--end", (AS_OF - timedelta(days=1)).isoformat()], str(bm))
        h.check("VG7 lượt ngày (không busmetrics) / lượt asset → không kéo BusMetrics",
                not any("powerbi_api_pull.py" in " ".join(c) for c in R.pull_commands(s, google=True, ga4=False))
                and not any("powerbi_api_pull.py" in " ".join(c)
                            for c in R.pull_commands(s, assets=True, busmetrics=True)))

        class _RC:
            def __init__(self, rc: int):
                self.returncode = rc

        calls: list[list[str]] = []

        def fake_runner(c, **kw):
            calls.append(list(c))
            return _RC(1 if str(c[1]).endswith("powerbi_api_pull.py") else 0)

        res = R.pull(s, runner=fake_runner, google=False, ga4=True, busmetrics=True)
        h.check("VG7 kéo BusMetrics hỏng → soft_failed (không vào failed, không chặn RUN_DONE)",
                len(res.get("soft_failed") or []) == 1 and not res.get("failed")
                and any(str(c[1]).endswith("powerbi_api_pull.py") for c in calls), str(res))
        h.check("VG7 kéo hỏng → khoảng trống dữ liệu nêu tác động",
                any("BusMetrics" in str(g.get("field")) for g in s.data_gaps))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("value_guard")
    with fakes.no_network():
        for name, fn in (("VG1", _t_config), ("VG2-VG4", _t_assess), ("VG5/VG6", _t_pipeline), ("VG7", _t_pull)):
            h.guarded(f"{name} chạy hết", lambda fn=fn: fn(h, tmp))
    return h.result()


if __name__ == "__main__":
    import tempfile
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    r = run(Path(tempfile.mkdtemp(prefix="uac_vg_")))
    for f in r.failures:
        print("✗", f)
    print(f"{r.passed}/{r.total}")
    sys.exit(0 if r.passed == r.total else 1)
