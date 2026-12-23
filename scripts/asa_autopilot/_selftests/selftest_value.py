"""selftest nhóm "value" — LTV/CAC cấp thị trường trong ASA Autopilot (SPEC v2 §C · rep_37), sản phẩm giả ZZ, thị
trường giả M1/M2, gốc repo giả — không mạng, không ghi gì thật.

Phủ: khối policy `_default.value_guard` (giá trị rep_37, mọi khoá có luật siết, khớp lõi TIGHTEN_DIRECTION, khối sản
phẩm chỉ được siết) · khối control `value_guard` (validator: thiếu mục tiêu / thiếu ads_share khi cơ sở chi phí khác
→ ConfigError) · tính tuần (mục tiêu suy từ Me/Re KPI × ads_share ≠ 1/Me/Re ngây thơ, khai thẳng thắng suy, k siết có
bước tối đa, kẹp k_min/sàn chi, vùng chết, k cũ + số tuần dưới ngưỡng đọc lại từ sổ, KPI Me/Re không khả thi → ngừng
cắt, dữ liệu thiếu → giữ k cũ rồi về 1,0 + chặn nới) · lượt hằng ngày đọc dòng sổ VALUE_WEEK (không có / cũ / khối
control đổi → chặn nới, k ≤ 1; enabled=false → không áp) · allocate (K = Σ tỉ trọng chi × k_m; k < 1 → không tự vượt
100% kế hoạch, CUT; k > 1 kẹp ≤ trần LEADER, có lý do thì không nới; trần ô chia lại theo k_m, Σ giữ nguyên; budget /
trần cứng không đổi) · job tuần (lệnh kéo BusMetrics chỉ dựng, chỉ runner chạy, ghi đúng một dòng sổ/tuần, --force,
--dry-run không ghi) · đề xuất xem lại KPI nêu cả LTV/CAC + Me/Re · báo cáo mục 1e + dòng P1."""
from __future__ import annotations

import copy
import csv
import os
import sys
from dataclasses import replace
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import fakes  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402
from asa_autopilot._selftests.selftest_decide import GREEN, NOW, W, ls, mk_bundle  # noqa: E402

CODE = fakes.FAKE_CODE
TODAY = NOW.date()                          # 2026-11-07 → cửa sổ 28 ngày kết thúc 2026-11-04
UTC = timezone.utc


def vg_cfg(**over: Any) -> dict:
    """Khối control.value_guard GIẢ: M1 suy từ Me/Re KPI 0,20 × ads_share 0,5 (→ mục tiêu 10), M2 khai thẳng 2,0."""
    c = {"enabled": True, "metric": "ltv_cac", "scope": "market", "revenue_basis": "re", "cost_basis": "ads_only",
         "platforms": ["iOS", "Adr", "Web"],
         "targets": {"M2": {"2026-11": 2.0}},
         "derive_from_me_re": {"me_re_kpi": {"M1": {"2026": 0.20}}, "kpi_me_basis": "total_me", "kpi_re_basis": "re",
                               "ads_share": {"M1": 0.5}, "source": "KPI giả (selftest)"}}
    c.update(over)
    return c


# ----------------------------------------------------------------------------------------------- dữ liệu BusMetrics giả
BM_HEADER = ["Date", "Re", "Admob", "ME tổng", "User Ads", "User Organic"]


def write_bm(root: Path, market: str, plat: str, re_: float, me: Optional[float], *,
             start: date = date(2026, 7, 1), end: date = date(2026, 11, 6), skip: tuple = ()) -> None:
    base = root / "products" / CODE / "Raw Data" / "Business Metrics"  # agnostic-ok: fixture dựng cây sản phẩm giả trong thư mục tạm
    rows: dict[tuple, list] = {}
    d = start
    while d <= end:
        if d not in skip:
            rows.setdefault((d.year, (d.month - 1) // 3 + 1), []).append(
                [d.isoformat(), re_, 0, "" if me is None else me, 10, 5])
        d += timedelta(days=1)
    for (y, q), rr in rows.items():
        p = base / str(y) / f"{CODE}_busMetrics_{market}_{plat}_Q{q}_{y}.csv"
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(BM_HEADER)
            w.writerows(rr)


def bm_world(root: Path, *, m1_skip: tuple = ()) -> None:
    """M1: Re 1000/ngày, ME 250/ngày (iOS 150 + Adr 100) → LTV/CAC 4,0; M2: Re 400, ME 200 (iOS 240/120 + Adr 160/80) → 2,0."""
    write_bm(root, "M1", "iOS", 600.0, 150.0)
    write_bm(root, "M1", "Adr", 400.0, 100.0, skip=m1_skip)
    write_bm(root, "M2", "iOS", 240.0, 120.0)
    write_bm(root, "M2", "Adr", 160.0, 80.0)    # lõi value: nền tảng có chi khai trong platforms mà vắng file = đọc lỗi


def _bundle(fr: fakes.FakeRoot, vg: Optional[dict] = None, **pol_over: Any) -> M.Bundle:
    b = mk_bundle(fr)
    ctl = {**b.control, "value_guard": vg if vg is not None else vg_cfg()}
    pol = copy.deepcopy(b.policy)
    for k, v in pol_over.items():
        pol["value_guard"][k] = v
    return replace(b, control=ctl, policy=pol)


def _rec(rec: dict, seq: int, ts: str = "2026-11-01T10:00:00+00:00") -> dict:
    return {"event": "VALUE_WEEK", "product": CODE, "seq": seq, "ts": ts, **rec}


# ===================================================================================== config / policy
def _config(h: Harness, fr: fakes.FakeRoot) -> None:
    from asa_autopilot import config
    from autopilot_core import value as V
    base = fr.load_policy()
    vgp = base["_default"].get("value_guard") or {}
    want = {"window_days": 28, "settle_lag_days": 3, "band_min": 0.10, "band_cv_mult": 1.0, "gain": 0.5,
            "elasticity_prior": 0.24, "step_max_pct": 15, "k_min": 0.70, "k_max": 1.20, "infeasible_ratio": 0.6,
            "infeasible_weeks": 4, "stale_max_days": 7, "min_spend_x_plan": 0.6}
    h.check("policy _default.value_guard có đủ khoá với giá trị rep_37", all(vgp.get(k) == v for k, v in want.items()),
            str({k: vgp.get(k) for k in want}))
    keys = [k for k in vgp if not k.startswith("_")]
    h.check("mọi khoá value_guard có luật siết đăng ký tường minh (TIGHTEN_RULES)",
            all(f"value_guard.{k}" in config.TIGHTEN_RULES for k in keys) and set(keys) == set(V.POLICY_KEYS),
            str([k for k in keys if f"value_guard.{k}" not in config.TIGHTEN_RULES]))
    h.check("chiều siết khớp lõi autopilot_core.value.TIGHTEN_DIRECTION (hai engine không trôi)",
            all(config.TIGHTEN_RULES.get(f"value_guard.{k}") == m for k, m in V.TIGHTEN_DIRECTION.items()))
    cases = [("nới k_max 1,30 → ConfigError", {"k_max": 1.3}, True),
             ("siết k_max 1,10 → được", {"k_max": 1.1}, False),
             ("hạ k_min 0,60 (cắt sâu hơn) → ConfigError", {"k_min": 0.6}, True),
             ("nâng k_min 0,80 → được", {"k_min": 0.8}, False),
             ("bước lớn hơn 20% → ConfigError", {"step_max_pct": 20}, True),
             ("đổi cửa sổ đo 21 ngày → ConfigError (eq)", {"window_days": 21}, True),
             ("giữ k cũ lâu hơn 14 ngày khi mất số → ConfigError", {"stale_max_days": 14}, True)]
    for label, blk, bad in cases:
        pol = copy.deepcopy(base)
        pol[CODE] = {"value_guard": blk}
        fr.write_policy(pol)
        try:
            config.load_policy(CODE)
            h.check(label, not bad)
        except M.ConfigError as e:
            h.check(label, bad, str(e)[:200])
    fr.write_policy(base)

    def ctl_with(vg: Any) -> None:
        c = fakes.sample_control()
        c["value_guard"] = vg
        fr.write_control(c)
    ctl_with(vg_cfg())
    h.check("control.value_guard hợp lệ → nạp được", config.load_control(CODE).get("value_guard", {}).get("enabled") is True)
    ctl_with(vg_cfg(targets=None, derive_from_me_re=None))
    h.raises("bật mà thiếu cả targets lẫn derive_from_me_re → ConfigError", M.ConfigError, config.load_control, CODE)
    bad = vg_cfg()
    bad["derive_from_me_re"] = dict(bad["derive_from_me_re"], ads_share={})
    ctl_with(bad)
    h.raises("Me KPI 'total_me' ≠ cost_basis 'ads_only' mà thiếu ads_share → ConfigError (không âm thầm 1/Me/Re)",
             M.ConfigError, config.load_control, CODE)
    ctl_with(vg_cfg(cost_basis="ads_and_everything"))
    h.raises("cost_basis lạ → ConfigError", M.ConfigError, config.load_control, CODE)
    ctl_with(vg_cfg(scope="platform"))
    h.raises("scope theo nền tảng → ConfigError (mục tiêu chỉ cấp thị trường)", M.ConfigError, config.load_control, CODE)
    ctl_with([1, 2])
    h.raises("value_guard không phải object → ConfigError", M.ConfigError, config.load_control, CODE)
    ctl_with(vg_cfg(enabled=False, targets=None, derive_from_me_re=None))
    h.check("enabled=false, chưa khai mục tiêu → vẫn nạp được (tính năng tắt)",
            config.load_control(CODE).get("value_guard", {}).get("enabled") is False)
    fr.write_control(fakes.sample_control())
    from asa_autopilot import valueguard as VG
    b = mk_bundle(fr)
    pol = copy.deepcopy(b.policy)
    pol["value_guard"]["k_min"] = 1.5
    h.raises("policy value_guard sai miền (k_min > 1) → ConfigError", M.ConfigError, VG.params, replace(b, policy=pol))
    pol2 = copy.deepcopy(b.policy)
    pol2.pop("value_guard")
    h.raises("policy thiếu khối value_guard → ConfigError (không lùi về số trong mã)", M.ConfigError, VG.params,
             replace(b, policy=pol2))


# ===================================================================================== tính tuần
def _weekly(h: Harness, fr: fakes.FakeRoot) -> None:
    from asa_autopilot import valueguard as VG
    root = fr.root
    bm_world(root)
    b = _bundle(fr)
    rec = VG.assess_all(CODE, b, [], TODAY)
    m1, m2 = rec["markets"].get("M1", {}), rec["markets"].get("M2", {})
    h.check("cửa sổ 28 ngày kết thúc D−3 (04/11), đủ ngày, LTV/CAC M1 = Σ Re ÷ Σ ME = 4,0",
            m1.get("window_end") == "2026-11-04" and m1.get("window_start") == "2026-10-08" and m1.get("data_ok")
            and abs((m1.get("ltv_cac") or 0) - 4.0) < 1e-9 and abs((m1.get("me_re") or 0) - 0.25) < 1e-9, str(m1))
    h.check("mục tiêu M1 suy từ Me/Re KPI × ads_share: 1 ÷ (0,20 × 0,5) = 10 — KHÔNG phải 1/Me/Re ngây thơ (5)",
            abs((m1.get("target") or 0) - 10.0) < 1e-9 and m1.get("target_source") == "derive_from_me_re"
            and m1.get("granularity") == "year", str(m1))
    h.check("M1 thực ÷ mục tiêu 0,40 → siết, bước tối đa 15%: k 1,00 → 0,85, chặn nới",
            abs((m1.get("r") or 0) - 0.4) < 1e-9 and m1.get("k") == 0.85 and m1.get("action") == "ADJUST_DOWN"
            and m1.get("expand") == "block", str(m1))
    h.check("M2 khai thẳng 2,0 = thực 2,0 → trong vùng chết, k 1,00 trung tính",
            m2.get("target_source") == "targets" and m2.get("k") == 1.0 and m2.get("action") == "HOLD_BAND"
            and m2.get("expand") == "neutral", str(m2))
    vg2 = vg_cfg(targets={"M1": {"2026-11": 4.0}, "M2": {"2026-11": 2.0}})
    r2 = VG.assess_all(CODE, _bundle(fr, vg2), [], TODAY)
    h.check("targets khai thẳng THẮNG suy từ Me/Re (ưu tiên 1)", r2["markets"]["M1"].get("target") == 4.0
            and r2["markets"]["M1"].get("target_source") == "targets" and r2["markets"]["M1"].get("k") == 1.0)
    # --- k cũ + số tuần dưới ngưỡng đọc lại từ sổ
    hist = [_rec({**rec, "as_of": "2026-10-31", "week": "2026-W42"}, 10)]
    rec2 = VG.assess_all(CODE, b, hist, TODAY)
    h.check("tuần 2: k cũ 0,85 đọc từ sổ → 0,7225 (bước 15% nữa)", abs(rec2["markets"]["M1"]["k"] - 0.7225) < 1e-4
            and rec2["markets"]["M1"]["weeks_below"] == 2, str(rec2["markets"]["M1"]))
    hist.append(_rec({**rec2, "as_of": "2026-11-03", "week": "2026-W43"}, 11))
    rec3 = VG.assess_all(CODE, b, hist, TODAY)
    h.check("tuần 3: kẹp ở max(k_min 0,70, sàn chi 0,6) = 0,70", rec3["markets"]["M1"]["k"] == 0.7,
            str(rec3["markets"]["M1"]))
    hist.append(_rec({**rec3, "as_of": "2026-11-05", "week": "2026-W44"}, 12))
    rec4 = VG.assess_all(CODE, b, hist, TODAY)
    m4 = rec4["markets"]["M1"]
    h.check("tuần 4 dưới infeasible_ratio liên tiếp → KPI Me/Re không khả thi, ngừng cắt (k giữ 0,70)",
            m4.get("infeasible") is True and m4.get("k") == 0.7 and m4.get("weeks_below") == 4, str(m4))
    cur = VG.current([_rec({**rec4, "as_of": TODAY.isoformat()}, 13)], b, TODAY)
    al = VG.alerts(cur)
    h.check("cảnh báo P1 'KPI Me/Re không khả thi' (không khẩn) cho M1", any(a["kind"] == "ME_RE_KHA_THI"
            and a["market"] == "M1" and not a.get("urgent") for a in al), str(al))
    # --- phản biện C1: dòng sổ của CHÍNH tuần này (lần chạy trước trong tuần) không làm k bước thêm
    same = [_rec(rec, 30)]                                       # rec = tuần hiện tại (week_id(TODAY)), k 0,85
    rs = VG.assess_all(CODE, b, same, TODAY)["markets"]["M1"]
    h.check("C1 chạy lại trong cùng tuần → k vẫn 0,85 (không 0,7225), weeks_below vẫn 1",
            rs.get("k") == 0.85 and rs.get("weeks_below") == 1, str(rs))
    rs2 = VG.assess_all(CODE, b, [_rec({**rec, "week": "2026-W44", "as_of": "2026-11-01"}, 29), _rec(rec, 30)],
                        TODAY)["markets"]["M1"]
    h.check("C1 có dòng tuần trước (k 0,85) + dòng tuần này → bước tính từ tuần trước: 0,7225, weeks_below 2",
            abs(rs2.get("k") - 0.7225) < 1e-4 and rs2.get("weeks_below") == 2, str(rs2))
    # --- dữ liệu thiếu → giữ k cũ ≤ stale_max_days, rồi về 1,0; luôn chặn nới
    bm_world(root, m1_skip=(date(2026, 10, 20),))
    hist_ok = [_rec({**rec, "as_of": "2026-11-03", "week": "2026-W44"}, 20)]
    s1 = VG.assess_all(CODE, b, hist_ok, TODAY)["markets"]["M1"]
    h.check("cửa sổ thiếu 1 ngày ở nền tảng có chi → tỉ số không dùng, giữ k cũ 0,85 (4 ngày ≤ 7), chặn nới",
            s1.get("ltv_cac") is None and s1.get("action") == "STALE_HOLD" and s1.get("k") == 0.85
            and s1.get("expand") == "block" and not s1.get("data_ok"), str(s1))
    hist_old = [_rec({**rec, "as_of": "2026-10-20", "week": "2026-W43"}, 21)]
    s2 = VG.assess_all(CODE, b, hist_old, TODAY)["markets"]["M1"]
    h.check("mất số quá stale_max_days (18 ngày) → về 1,0, vẫn chặn nới", s2.get("action") == "STALE_RESET"
            and s2.get("k") == 1.0 and s2.get("expand") == "block", str(s2))
    s3 = VG.assess_all(CODE, b, [], TODAY)["markets"]["M1"]
    h.check("chưa từng có số hợp lệ + dữ liệu thiếu → 1,0 + chặn nới", s3.get("k") == 1.0 and s3.get("expand") == "block")
    bm_world(root)
    h.check("không có khối value_guard trong control → không tính (None)",
            VG.assess_all(CODE, mk_bundle(fr), [], TODAY) is None)


# ===================================================================================== lượt hằng ngày
def _current(h: Harness, fr: fakes.FakeRoot) -> None:
    from asa_autopilot import valueguard as VG
    b = _bundle(fr)
    c0 = VG.current([], b, TODAY)
    h.check("chưa có dòng sổ VALUE_WEEK → k 1,0 + chặn nới mọi thị trường", c0["source"] == "none"
            and all(r["k"] == 1.0 and r["expand"] == "block" for r in c0["markets"].values()), str(c0))
    af = VG.alloc_factors(c0)
    h.check("enabled → hệ số đưa vào allocate", af == {"M1": {"k": 1.0, "expand": "block"},
                                                      "M2": {"k": 1.0, "expand": "block"}}, str(af))
    h.check("enabled=false → không áp (alloc_factors None)",
            VG.alloc_factors(VG.current([], _bundle(fr, vg_cfg(enabled=False)), TODAY)) is None)
    h.check("control không khai → không cấu hình, không áp", VG.current([], mk_bundle(fr), TODAY)["configured"] is False
            and VG.alloc_factors(VG.current([], mk_bundle(fr), TODAY)) is None)
    rec = {"as_of": "2026-11-05", "week": "2026-W45", "cfg_sha": VG.cfg_sha(vg_cfg()),
           "markets": {"M1": {"k": 0.85, "expand": "block", "r": 0.4}, "M2": {"k": 1.1, "expand": "open", "r": 1.3}}}
    c1 = VG.current([_rec(rec, 5)], b, TODAY)
    h.check("dòng sổ tuần còn hạn → dùng nguyên hệ số (M1 0,85 chặn; M2 1,10 mở)", c1["source"] == "ledger"
            and c1["markets"]["M1"]["k"] == 0.85 and c1["markets"]["M2"]["expand"] == "open", str(c1))
    c2 = VG.current([_rec(rec, 5)], _bundle(fr, vg_cfg(targets={"M2": {"2026-11": 2.5}})), TODAY)
    h.check("khối control đổi sau lần tính → k = min(k, 1), chặn nới (M2 1,10 → 1,00)", c2["source"] == "cfg_changed"
            and c2["markets"]["M2"]["k"] == 1.0 and c2["markets"]["M1"]["k"] == 0.85
            and all(r["expand"] == "block" for r in c2["markets"].values()), str(c2))
    c5 = VG.current([_rec(rec, 5)], b, TODAY + timedelta(days=9))
    h.check("C3 lỡ job tuần (dòng sổ 11 ngày tuổi, chưa quá 14) → chặn nới ngay: M2 1,10 → 1,00, M1 giữ cắt 0,85",
            c5["source"] == "late" and c5["markets"]["M2"]["k"] == 1.0 and c5["markets"]["M1"]["k"] == 0.85
            and all(r["expand"] == "block" for r in c5["markets"].values()), str(c5)[:400])
    h.check("C3 dòng sổ đúng 7 ngày tuổi (lượt sáng thứ Năm trước job tuần) → vẫn dùng",
            VG.current([_rec(rec, 5)], b, TODAY + timedelta(days=5))["source"] == "ledger")
    c3 = VG.current([_rec(rec, 5)], b, TODAY + timedelta(days=20))
    h.check("dòng sổ tuần cũ quá 7 + stale_max_days ngày → về 1,0 + chặn nới", c3["source"] == "stale"
            and all(r["k"] == 1.0 and r["expand"] == "block" for r in c3["markets"].values()), str(c3))
    alv = VG.alerts(c3)
    h.check("bật mà số chưa dùng được → cảnh báo không khẩn 'không tự vượt 100%'",
            any(a["kind"] == "GIA_TRI" and not a.get("urgent") for a in alv), str(alv))
    bad = dict(rec, markets={"M1": {"k": "abc", "expand": "open"}})
    c4 = VG.current([_rec(bad, 6)], b, TODAY)
    h.check("dòng sổ có hệ số hỏng → k 1,0 + chặn nới (đọc lỗi = không nới)",
            c4["markets"]["M1"]["k"] == 1.0 and c4["markets"]["M1"]["expand"] == "block", str(c4["markets"]["M1"]))
    other = dict(_rec(rec, 7), product=fakes.FAKE_SIBLING)
    h.check("dòng sổ của sản phẩm khác → bỏ (không mượn)", VG.current([other], b, TODAY)["source"] == "none")


# ===================================================================================== allocate
def _world(m1=(20.0, 20.0), m2=(20.0, 20.0), prev=None) -> W:
    """M1 + M2 Generic: (spend, installs) MỖI NGÀY 14 ngày gần; prev = 14 ngày trước đó (mặc định bằng)."""
    w = W()
    for cid, mkt, (sp, ins) in (("C1", "M1", m1), ("C2", "M2", m2)):
        w.camp(cid, mkt, "GENERIC", budget=sp).ag(cid, f"A{cid}")
        p = prev or (sp, ins)
        w.kw(cid, f"A{cid}", f"K{cid}", f"kw {mkt}", 1.0, d14=(sp * 14, ins * 28, ins * 14, 5000),
             prev=(p[0] * 14, p[1] * 28, p[1] * 14, 5000))
    return w


def _allocate(h: Harness, fr: fakes.FakeRoot) -> None:
    from asa_autopilot import allocate
    b = mk_bundle(fr)
    # CPI 1,00 ≪ KPI 2,00; chi 14 ngày gần cao hơn (CPI biên 1,00) → đủ điều kiện tự vượt
    f = _world(m1=(30.0, 30.0), m2=(20.0, 20.0), prev=(20.0, 20.0)).facts()
    st = ls()
    a0 = allocate.allocate(f, b, M.Memory(), st, now=NOW, quality=GREEN)
    h.check("không có hệ số: K None, mức tự vượt 120% (thế giới đủ điều kiện tự vượt)",
            a0.value_factor is None and abs(a0.auto_ceiling_pct - 1.2) < 1e-9, f"{a0.auto_ceiling_pct} {a0.notes}")
    a1 = allocate.allocate(f, b, M.Memory(), st, now=NOW, quality=GREEN,
                           value_k={"M1": {"k": 0.8, "expand": "block"}, "M2": {"k": 1.0, "expand": "neutral"}})
    sh1 = (30 * 14 + 20 * 14) / ((30 + 20) * 14 + (20 + 20) * 14)
    exp_k = sh1 * 0.8 + (1 - sh1) * 1.0
    h.check("K = Σ tỉ trọng chi 28 ngày × k_m", abs((a1.value_factor or 0) - exp_k) < 1e-4,
            f"{a1.value_factor} vs {exp_k}")
    h.check("thị trường có chi mà k < 1 → không tự vượt: mức tự vượt = K < 100% kế hoạch",
            abs(a1.auto_ceiling_pct - exp_k) < 1e-4 and a1.value_block == ["M1"]
            and any("hệ số giá trị LTV/CAC chặn nới" in n for n in a1.notes), f"{a1.auto_ceiling_pct} {a1.notes}")
    h.check("budget_month + trần cứng KHÔNG đổi (k chỉ co/giãn trần chi, không vượt trần writer)",
            a1.budget_month == a0.budget_month and a1.hard_ceiling_pct == a0.hard_ceiling_pct)
    h.check("trần ngày theo ô: Σ = tổng trần (đã mang K), ô M1 bị co theo k_m",
            abs(sum(a1.cell_daily_cap.values()) - sum(a0.cell_daily_cap.values()) * a1.allowed_ceiling_pct
                / a0.allowed_ceiling_pct) < 0.05
            and a1.cell_daily_cap["M1|GENERIC"] / sum(a1.cell_daily_cap.values())
            < a0.cell_daily_cap["M1|GENERIC"] / sum(a0.cell_daily_cap.values()), f"{a0.cell_daily_cap} {a1.cell_daily_cap}")
    a2 = allocate.allocate(f, b, M.Memory(), st, now=NOW, quality=GREEN,
                           value_k={"M1": {"k": 1.2, "expand": "open"}, "M2": {"k": 1.2, "expand": "open"}})
    auto_base = float(b.p("budget.auto_ceiling_pct"))
    h.check("C2 k 1,20 mọi thị trường: mức tự vượt KẸP ≤ budget.auto_ceiling_pct (120%) — vùng 120–135% vẫn là "
            "email xin Leader duyệt, k không đẩy thành AUTO",
            abs(a2.auto_ceiling_pct - auto_base) < 1e-9 and a2.auto_ceiling_pct <= a2.hard_ceiling_pct,
            str(a2.auto_ceiling_pct))
    from asa_autopilot import policy as POL
    up = M.Action(action_id="PENDING-C2", product=CODE, rule_id=M.RuleId.R5_SCALE,
                  entity=M.EntityRef(M.EntityKind.CAMPAIGN, "C1"), field=M.Field.DAILY_BUDGET, op=M.Op.SET,
                  before=30.0, after=36.0, direction=M.Direction.UP, cell="M1|GENERIC",
                  month_spend_delta=round(1.30 * a2.budget_month - a2.projection_month, 2))
    POL.classify([up], a2, b, day=TODAY)
    h.check("C2 lệnh tăng đưa dự phóng lên 130% khi k 1,20 → NEEDS_APPROVAL bậc LEADER (email xin duyệt), không AUTO",
            up.cls == M.ActionClass.NEEDS_APPROVAL and up.tier == M.ApprovalTier.LEADER,
            f"{up.cls} {up.tier} {up.evidence.get('projection_pct_after')}")
    a2b = allocate.allocate(f, b, M.Memory(), st, now=NOW, quality=GREEN,
                            value_k={"M1": {"k": 1.2, "expand": "block"}, "M2": {"k": 1.0, "expand": "neutral"}})
    h.check("C3 hệ số > 1 mà đang chặn nới (STALE_HOLD) → không nới ở đâu: K = 1, trọng số trần ngày ô M1 như "
            "không có hệ số", abs((a2b.value_factor or 0) - 1.0) < 1e-9 and abs(
                a2b.cell_daily_cap["M1|GENERIC"] / sum(a2b.cell_daily_cap.values())
                - a0.cell_daily_cap["M1|GENERIC"] / sum(a0.cell_daily_cap.values())) < 1e-3,
            f"{a2b.value_factor} {a2b.cell_daily_cap} / {a0.cell_daily_cap}")
    a2c = allocate.allocate(f, b, M.Memory(), st, now=NOW, quality=GREEN,
                            value_k={"M1": {"k": 0.8, "expand": "block"}, "M2": {"k": 1.0, "expand": "neutral"}})
    h.check("C3 … phần CẮT (k 0,80, chặn nới) vẫn giữ", (a2c.value_factor or 1) < 1.0 - 1e-6, str(a2c.value_factor))
    a3 = allocate.allocate(f, b, M.Memory(), st, now=NOW, quality={"M1": {"state": M.QualityState.AMBER},
                                                                    "M2": {"state": M.QualityState.GREEN}},
                           value_k={"M1": {"k": 1.2, "expand": "open"}, "M2": {"k": 1.2, "expand": "open"}})
    h.check("k > 1 nhưng có lý do không tự vượt (chất lượng AMBER) → mức tự vượt 100%, KHÔNG nới theo k",
            abs(a3.auto_ceiling_pct - 1.0) < 1e-9, str(a3.auto_ceiling_pct))
    a4 = allocate.allocate(f, b, M.Memory(), st, now=NOW, quality=GREEN,
                           value_k={"M1": {"k": "x", "expand": "open"}})
    h.check("hệ số hỏng kiểu → k 1,0 + chặn nới (không tự vượt)", a4.value_block == ["M1"]
            and abs(a4.auto_ceiling_pct - 1.0) < 1e-9, f"{a4.value_block} {a4.auto_ceiling_pct}")
    a5 = allocate.allocate(f, b, M.Memory(), st, now=NOW, quality=GREEN, value_k={"M9": {"k": 0.7, "expand": "block"}})
    h.check("thị trường không có chi trong 28 ngày → không ảnh hưởng K (K = 1)", abs((a5.value_factor or 0) - 1.0) < 1e-9
            and not a5.value_block and abs(a5.auto_ceiling_pct - 1.2) < 1e-9, f"{a5.value_factor} {a5.auto_ceiling_pct}")
    # k < 1 → projection > K × kế hoạch ⇒ CUT, R7 cắt về mức được phép
    f2 = _world(m1=(60.0, 60.0), m2=(40.0, 40.0)).facts()
    b2 = replace(b, budget_month=3000.0)
    a6 = allocate.allocate(f2, b2, M.Memory(), st, now=NOW, quality=GREEN,
                           value_k={"M1": {"k": 0.7, "expand": "block"}, "M2": {"k": 0.7, "expand": "block"}})
    a6b = allocate.allocate(f2, b2, M.Memory(), st, now=NOW, quality=GREEN)
    h.check("k 0,70 mọi thị trường, dự phóng ~100% kế hoạch → CUT (không k: không CUT)",
            a6.regime == M.Regime.CUT and abs(a6.allowed_ceiling_pct - 0.7) < 1e-9 and a6b.regime != M.Regime.CUT,
            f"{a6.regime} {a6.projection_pct:.3f} {a6.allowed_ceiling_pct} / {a6b.regime}")
    from asa_autopilot import policy as P
    from asa_autopilot._selftests.selftest_decide import mk_ctx
    from asa_autopilot import diagnose
    diags = diagnose.diagnose(f2, a6, GREEN, b2)
    acts = P.plan_numeric(f2, a6, GREEN, diags, st, M.Memory(), b2, mk_ctx(), skipped=[])
    r7 = [a for a in acts if a.rule_id == M.RuleId.R7_PACING]
    h.check("R7 lập lệnh cắt nhịp chi (DOWN) khi dự phóng > K × kế hoạch", r7 and all(a.direction == M.Direction.DOWN
            for a in r7), str([(a.rule_id.value, a.direction.value) for a in acts]))


# ===================================================================================== job tuần
def _job(h: Harness, fr: fakes.FakeRoot, tmp: Path) -> None:
    from asa_autopilot import run as RUN
    from asa_autopilot import valueguard as VG
    bm_world(fr.root)
    c = fakes.sample_control()
    c["value_guard"] = vg_cfg()
    fr.write_control(c)
    ldir = tmp / "value_ledger"
    keys = dict(fakes.FAKE_SECRET_KEYS)
    calls: list[list[str]] = []

    def pull_fn(cmd: list[str]) -> dict:
        calls.append(list(cmd))
        return {"rc": 0}
    r0 = RUN.value_weekly(CODE, now=NOW, runner=False, ledger_dir=ldir, keys=keys, pull_fn=pull_fn)
    h.check("không phải runner → không kéo, không ghi sổ, vẫn tính để in", not calls and r0.get("ledger") is None
            and not RUN.read_lines(ldir) and (r0.get("record") or {}).get("markets", {}).get("M1", {}).get("k") == 0.85,
            str(r0)[:300])
    cmd = r0.get("cmd") or []
    h.check("lệnh kéo BusMetrics = powerbi_api_pull.py --product ZZ --start as_of−35 --end as_of−1 (lõi value)",
            Path(cmd[1]).name == "powerbi_api_pull.py" and cmd[2:] == ["--product", CODE, "--start", "2026-10-03",
                                                                        "--end", "2026-11-06"], str(cmd))
    r1 = RUN.value_weekly(CODE, now=NOW, runner=True, ledger_dir=ldir, keys=keys, pull_fn=pull_fn)
    lines = RUN.read_lines(ldir)
    vw = [x for x in lines if x.get("event") == "VALUE_WEEK"]
    h.check("runner: kéo đúng 1 lần + ghi ĐÚNG MỘT dòng sổ VALUE_WEEK (tuần, k, mục tiêu, cfg_sha)",
            len(calls) == 1 and len(vw) == 1 and vw[0]["week"] == VG.week_id(TODAY)
            and vw[0]["markets"]["M1"]["k"] == 0.85 and vw[0]["markets"]["M1"]["target"] == 10.0
            and vw[0]["cfg_sha"] == VG.cfg_sha(vg_cfg()) and vw[0].get("pull_rc") == 0, str(r1)[:300])
    from autopilot_core import ledger as L
    ok, _bad, _why = L.verify(lines, keys["ledger"])
    h.check("dòng sổ nằm trong chuỗi băm HMAC hợp lệ", ok)
    RUN.value_weekly(CODE, now=NOW + timedelta(hours=3), runner=True, ledger_dir=ldir, keys=keys, pull_fn=pull_fn)
    h.check("chạy lại cùng tuần → bỏ qua (không kéo, không ghi thêm)", len(calls) == 1
            and sum(x.get("event") == "VALUE_WEEK" for x in RUN.read_lines(ldir)) == 1)
    RUN.value_weekly(CODE, now=NOW + timedelta(hours=4), runner=True, ledger_dir=ldir, keys=keys, pull_fn=pull_fn,
                     force=True)
    vw = [x for x in RUN.read_lines(ldir) if x.get("event") == "VALUE_WEEK"]
    h.check("--force cùng tuần → tính lại nhưng vẫn MỘT bước/tuần (k 0,85, không 0,7225)", len(vw) == 2
            and abs(vw[-1]["markets"]["M1"]["k"] - 0.85) < 1e-4 and vw[-1]["markets"]["M1"]["weeks_below"] == 1,
            str(vw[-1]["markets"]["M1"]))
    n = len(RUN.read_lines(ldir))
    RUN.value_weekly(CODE, now=NOW + timedelta(days=7), runner=True, ledger_dir=ldir, keys=keys, pull_fn=pull_fn,
                     dry_run=True)
    h.check("--dry-run → không kéo, không ghi sổ", len(RUN.read_lines(ldir)) == n and len(calls) == 2)
    r5 = RUN.value_weekly(CODE, now=NOW + timedelta(days=7), runner=True, ledger_dir=tmp / "nokey", keys={"x": b"1"},
                          pull_fn=pull_fn)
    h.check("runner thiếu khoá sổ → báo lỗi, không ghi", r5.get("error") and not RUN.read_lines(tmp / "nokey"))
    # lượt hằng ngày đọc dòng sổ tuần
    b = config_bundle(fr)
    cur = VG.current(RUN.read_lines(ldir), b, TODAY)
    h.check("lượt hằng ngày đọc dòng VALUE_WEEK mới nhất → hệ số M1 0,85 áp vào allocate",
            cur["source"] == "ledger" and abs(VG.alloc_factors(cur)["M1"]["k"] - 0.85) < 1e-4, str(cur)[:300])
    # --- phản biện C1: một thị trường thiếu dữ liệu → job thử lại theo lịch (+0, +20, +60 phút) trong CÙNG tuần
    write_bm(fr.root, "M2", "iOS", 240.0, 120.0, skip=(date(2026, 10, 20),))
    ld2 = tmp / "value_retry"
    for mins in (0, 20, 60):
        RUN.value_weekly(CODE, now=NOW + timedelta(minutes=mins), runner=True, ledger_dir=ld2, keys=keys,
                         pull_fn=pull_fn)
    vr = [x for x in RUN.read_lines(ld2) if x.get("event") == "VALUE_WEEK"]
    h.check("C1 M2 thiếu dữ liệu, job chạy lại 3 lần trong tuần → M1 (dữ liệu đủ) chỉ đổi MỘT bước: k 0,85 cả 3 lần, "
            "weeks_below 1", len(vr) == 3 and all(abs(x["markets"]["M1"]["k"] - 0.85) < 1e-9
                                                  and x["markets"]["M1"]["weeks_below"] == 1 for x in vr),
            str([(x["markets"]["M1"].get("k"), x["markets"]["M1"].get("weeks_below")) for x in vr]))
    bm_world(fr.root)
    fr.write_control(fakes.sample_control())
    n_calls = len(calls)
    r6 = RUN.value_weekly(CODE, now=NOW, runner=True, ledger_dir=tmp / "nocfg", keys=keys, pull_fn=pull_fn)
    h.check("control không khai value_guard → job bỏ qua (không kéo BusMetrics)", r6.get("skipped")
            and len(calls) == n_calls and not RUN.read_lines(tmp / "nocfg"))


def config_bundle(fr: fakes.FakeRoot) -> M.Bundle:
    from asa_autopilot import config
    return config.load_bundle(CODE, now=NOW)


# ===================================================================================== xem lại KPI + báo cáo
def _review_report(h: Harness, fr: fakes.FakeRoot) -> None:
    from asa_autopilot import report as RP
    from asa_autopilot import valueguard as VG
    cur = {"configured": True, "enabled": False, "source": "ledger",
           "markets": {"M1": {"ltv_cac": 4.0, "me_re": 0.25, "target": 10.0, "me_re_kpi": 0.2, "ads_share": 0.5,
                              "r": 0.4, "k": 0.85, "window_start": "2026-10-08", "window_end": "2026-11-04"}}}
    rv = [{"market": "M1", "direction": "UP", "kpi": 2.0, "kpi_control": 2.0, "infeasible_streak": 8,
           "proposals": [{"option": "A", "kpi_new": 2.6, "kpi_up_pct": 0.3, "label_vi": "nâng KPI"},
                         {"option": "B", "accept_ipd": 5.0, "label_vi": "chấp nhận volume"}]}]
    VG.annotate_reviews(rv, cur)
    pa = rv[0]["proposals"][0]
    h.check("đề xuất xem lại KPI gắn LTV/CAC + Me/Re của thị trường", rv[0].get("value", {}).get("ltv_cac") == 4.0
            and rv[0]["value"].get("me_re_kpi") == 0.2)
    h.check("phương án nâng KPI kèm LTV/CAC ở KPI mới (cận xấu nhất: 4,0 × 2,0/2,6)",
            abs((pa.get("ltv_cac_at_new_kpi") or 0) - 4.0 * 2.0 / 2.6) < 1e-9, str(pa))
    txt = "\n".join(RP.kpi_review_lines(rv[0]))
    h.check("thư xem lại KPI in LTV/CAC, Me/Re và mục tiêu (số kiểu Việt)",
            "LTV/CAC 28 ngày 4,00" in txt and "Me/Re 25,0%" in txt and "mục tiêu 10,00" in txt
            and "Me/Re KPI 20,0%" in txt and "3,08" in txt, txt)
    run = {"value": {**cur, "enabled": True, "params": {"infeasible_ratio": 0.6},
                     "markets": {"M1": {**cur["markets"]["M1"], "action": "ADJUST_DOWN", "target_source": "derive_from_me_re",
                                        "target_key": "2026", "data_ok": True},
                                 "M2": {"ltv_cac": None, "ltv_cac_raw": 1.5, "data_ok": False,
                                        "data_reasons": ["cửa sổ thiếu 1/28 ngày"], "k": 1.0, "action": "STALE_RESET",
                                        "infeasible": False}}},
           "alloc": {"value_factor": 0.9}}
    sec = "\n".join(RP.value_section(run))
    h.check("báo cáo mục 1e: LTV/CAC 28 ngày, mục tiêu, nguồn mục tiêu, hệ số k, hệ số chung",
            "## 1e. LTV/CAC theo thị trường" in sec and "| M1 | 08/10–04/11 | 4,00 | 25,0% | 10,00 |" in sec
            and "suy từ Me/Re KPI 20,0% × phần chi quảng cáo 50,0%" in sec and "| 0,85 |" in sec
            and "ĐANG ÁP" in sec and "0,900" in sec, sec)
    h.check("số chưa đủ tin cậy in kèm nhãn + lý do, không in float thô",
            "1,50 (số chưa đủ tin cậy)" in sec and "cửa sổ thiếu 1/28 ngày" in sec and "1.5" not in sec, sec)
    off = "\n".join(RP.value_section({"value": {**cur, "disabled_reason": "chờ chốt KPI."}}))
    h.check("enabled=false: ghi rõ CHỈ TÍNH, CHƯA ÁP + lý do từ control", "CHỈ TÍNH, CHƯA ÁP" in off
            and "chờ chốt KPI" in off and "Hệ số k nếu bật" in off, off)
    h.check("chưa khai value_guard: mục 1e nói rõ không đo", "chưa khai `value_guard`" in
            "\n".join(RP.value_section({"value": {"configured": False}})))
    bad = {"value": {"configured": True, "markets": {"M1": {"infeasible": True}}}}
    h.check("KPI Me/Re không khả thi → dòng 'Cần quyết (P1)'", any("KPI Me/Re không khả thi ở M1" in x
            for x in RP.value_p1(bad)))


# ===================================================================================== lượt đầy đủ (build_run)
def _build_run(h: Harness, tmp: Path) -> None:
    from asa_autopilot import fake_data, report as RP, run as RUN
    as_of = date(2026, 6, 20)
    now = datetime(2026, 6, 22, 10, 0, tzinfo=UTC)
    with fakes.fake_root(tmp / "br") as fr:
        fake_data.make_scenario(fr, as_of=as_of)
        r0 = RUN.build_run(CODE, now=now)
        h.check("control không khai value_guard → hành vi cũ (K None, mục 1e 'chưa khai')",
                r0.alloc.value_factor is None and RUN.summarize(r0)["value"]["configured"] is False)
        c = fakes.sample_control()
        c["value_guard"] = vg_cfg(enabled=False, targets={"M1": {"2026-06": 3.0}}, derive_from_me_re=None)
        fr.write_control(c)
        r1 = RUN.build_run(CODE, now=now)
        s1 = RUN.summarize(r1)
        h.check("enabled=false → không áp (K None) nhưng báo cáo vẫn có số tính tại chỗ",
                r1.alloc.value_factor is None and s1["value"]["configured"] and s1["value"].get("view") == "preview"
                and "M1" in s1["value"]["markets"], str(s1["value"])[:300])
        md = RP.build_daily(s1)["md"]
        h.check("báo cáo ngày có mục 1e", "## 1e. LTV/CAC theo thị trường" in md and "CHỈ TÍNH, CHƯA ÁP" in md)
        c["value_guard"]["enabled"] = True
        fr.write_control(c)
        r2 = RUN.build_run(CODE, now=now)
        h.check("enabled + chưa có dòng sổ tuần → K áp, chặn nới, mức tự vượt ≤ 100%",
                r2.alloc.value_factor is not None and r2.alloc.auto_ceiling_pct <= 1.0 + 1e-9
                and "M1" in r2.alloc.value_block and any(a.get("kind") == "GIA_TRI" for a in r2.alerts),
                f"{r2.alloc.value_factor} {r2.alloc.auto_ceiling_pct} {r2.alloc.value_block}")
        ups = [a for a in r2.actions if a.direction == M.Direction.UP and a.state in
               (M.ActionState.PROPOSED, M.ActionState.SHADOW_ONLY) and float(a.month_spend_delta or 0) > 0]
        h.check("không lệnh tăng chi nào qua guard đẩy dự phóng vượt mức tự vượt đã co",
                all((float(r2.alloc.projection_month) + float(a.month_spend_delta or 0)) / float(r2.alloc.budget_month)
                    <= r2.alloc.auto_ceiling_pct + 1e-6 for a in ups), str([(a.action_id, a.month_spend_delta) for a in ups]))


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("value")
    with fakes.fake_root(tmp / "root") as fr:
        fr = fakes.FakeRoot(root=Path(os.environ["CLAUDE_PROJECT_DIR"]))
        for fn in (_config, _weekly, _current, _allocate, _review_report):
            try:
                fn(h, fr)
            except Exception:  # noqa: BLE001
                import traceback
                h.check(f"{fn.__name__} chạy không lỗi", False, traceback.format_exc()[-1500:])
            fr.write_control(fakes.sample_control())
        try:
            _job(h, fr, tmp)
        except Exception:  # noqa: BLE001
            import traceback
            h.check("_job chạy không lỗi", False, traceback.format_exc()[-1500:])
    try:
        _build_run(h, tmp)
    except Exception:  # noqa: BLE001
        import traceback
        h.check("_build_run chạy không lỗi", False, traceback.format_exc()[-1500:])
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    import tempfile
    p, t, f = run(Path(tempfile.mkdtemp(prefix="asa_value_")))
    for x in f:
        print("✗", x[:800])
    print(f"value: {p}/{t}")
    sys.exit(0 if p == t else 1)
