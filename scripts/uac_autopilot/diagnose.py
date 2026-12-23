"""diagnose — mã chẩn đoán D01–D22 ("tìm vấn đề"; D19 KPI không khả thi, D20 thiếu tiêu ở KPI, D21 chữ quảng cáo
thiếu chủ đề cốt lõi của product_core). Chủ: decide.

Hợp đồng: contract.md §4.7. Đầu ra types.Flag cùng hình {p, where, flag, detail} của
meta_claude_camp_report.py; `flag` tiếng Việt, số nằm trong `detail` (không chữ LLM). Thuần, không I/O.
Phân rã CPM/CTR/CVR theo network (D05) dựng lại logic LMDI của google_ads_funnel_decomp.py tại đây
(KHÔNG import file đó: nó gọi project_field lúc import).

Ngưỡng đọc từ `policy.diagnose.*` (+ `cooldown_days.human_lever` cho cửa sổ D16). Không có ngưỡng nào gõ thẳng
trong code. Dữ liệu tuỳ chọn mà FactsBundle chưa chở (asset, geo, live trong ngày) đọc từ
`CampaignMetrics.extra` nếu có: `assets` [{asset_id, field_type, impressions, installs}], `asset_formats_missing`
[…], `geo` [{country, cost, installs, kpi?}], `live_conversions_today` (số). Thiếu → không gắn cờ đó.

SPEC v3: D15 không miễn cho camp nào (camp test / chuyên đề máy tạo cũng bắn — detail.purpose); D21 truyền
`campaign_id` cho core_text.coverage (§C.4.1 mục 6.6: camp không role core không bị ép chủ đề cốt lõi).
"""
from __future__ import annotations

import math
import statistics
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import core_text as _CT  # noqa: E402

# Nhóm network "nội dung" (Display + YouTube) theo giá trị `segments.adNetworkType` của Google Ads API.
_CONTENT_NETWORK_TOKENS = ("YOUTUBE", "CONTENT", "DISPLAY")
_SEARCH_NETWORK_TOKENS = ("SEARCH",)
_HUMAN_KINDS = ("human",)
_AUTOMATION_KINDS = ("google_auto", "api_other")


# ----------------------------------------------------------------------------- tiện ích
def _f(x: Any) -> Optional[float]:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(v) else v


def _geo_rows(geo: Any) -> list[dict[str, Any]]:
    """Chuẩn hoá dữ liệu geo của camp về danh sách dòng {country, cost[, installs, kpi, unknown]}.

    Nhận hai hình: danh sách dòng (như trên), hoặc khối của facts.load_geo
    {spend, offgeo_spend, unknown_spend, countries{ISO: chi}, offgeo_share} — chi chưa tra được nước thành một dòng
    `unknown` (tính vào tổng, không tính là lệch geo). Hình lạ → [] (D13 không chạy, không sập cả lượt)."""
    if not geo:
        return []
    if isinstance(geo, Mapping):
        rows = [{"country": str(k), "cost": _f(v) or 0.0} for k, v in sorted((geo.get("countries") or {}).items())]
        unk = _f(geo.get("unknown_spend")) or 0.0
        if unk > 0:
            rows.append({"country": "", "cost": unk, "unknown": True})
        return rows
    if isinstance(geo, (list, tuple)):
        return [g for g in geo if isinstance(g, Mapping)]
    return []


def _div(a: Optional[float], b: Optional[float]) -> Optional[float]:
    if a is None or b is None or b == 0:
        return None
    return a / b


def _r(x: Optional[float], nd: int = 4) -> Optional[float]:
    return None if x is None else round(float(x), nd)


def _p(policy: T.PolicyBundle, key: str) -> Any:
    v = policy.get(f"diagnose.{key}")
    if v is None:
        raise T.ConfigError(f"Chính sách thiếu ngưỡng chẩn đoán `diagnose.{key}` (config/uac_autopilot.json).")
    return v


def _ts_date(ts: Any) -> Optional[date]:
    if isinstance(ts, datetime):
        return ts.date()
    if isinstance(ts, date):
        return ts
    try:
        return datetime.fromisoformat(str(ts)).date()
    except (TypeError, ValueError):
        return None


def _is_content(network: str) -> bool:
    n = (network or "").upper()
    return any(t in n for t in _CONTENT_NETWORK_TOKENS)


def _is_search(network: str) -> bool:
    n = (network or "").upper()
    return any(t in n for t in _SEARCH_NETWORK_TOKENS) and "YOUTUBE" not in n


def _net_conv(r: T.NetworkDay) -> float:
    return float(r.installs if r.installs is not None else r.conversions or 0.0)


def _agg(rows: Iterable[T.NetworkDay]) -> dict[str, float]:
    out = {"cost": 0.0, "impressions": 0.0, "clicks": 0.0, "conv": 0.0}
    for r in rows:
        out["cost"] += float(r.cost or 0.0)
        out["impressions"] += float(r.impressions or 0.0)
        out["clicks"] += float(r.clicks or 0.0)
        out["conv"] += _net_conv(r)
    return out


def _window(rows: Sequence[T.NetworkDay], start: date, end: date) -> list[T.NetworkDay]:
    return [r for r in rows if start <= r.date <= end]


def campaign_name(cid: str, control: Optional[T.ControlFile], bundle: Optional[T.FactsBundle]) -> str:
    if bundle is not None:
        best: Optional[T.CampaignDay] = None
        for d in bundle.days:
            if d.campaign_id == cid and (best is None or d.date > best.date):
                best = d
        if best is not None and best.campaign_name:
            return best.campaign_name
    if control is not None and cid in control.campaigns:
        return control.campaigns[cid].name_hint or ""
    return ""


def _where(cid: str, name: str) -> str:
    return f"camp {cid} · {name}" if name else f"camp {cid}"


def network_deltas(rows: Sequence[T.NetworkDay], end: date, days: int) -> dict[str, Any]:
    """So `days` ngày cuối (kết thúc ở `end`) với `days` ngày trước đó: tỉ trọng chi Display+YouTube (điểm %),
    CVR toàn camp, CVR Search, tỉ trọng conversion Display+YouTube. Thiếu dữ liệu → các khoá None."""
    post = _window(rows, end - timedelta(days=days - 1), end)
    pre = _window(rows, end - timedelta(days=2 * days - 1), end - timedelta(days=days))
    a1, a0 = _agg(post), _agg(pre)
    c1 = _agg(r for r in post if _is_content(r.network))
    c0 = _agg(r for r in pre if _is_content(r.network))
    s1 = _agg(r for r in post if _is_search(r.network))
    s0 = _agg(r for r in pre if _is_search(r.network))
    share1, share0 = _div(c1["cost"], a1["cost"]), _div(c0["cost"], a0["cost"])
    cshare1, cshare0 = _div(c1["conv"], a1["conv"]), _div(c0["conv"], a0["conv"])
    cvr1, cvr0 = _div(a1["conv"], a1["clicks"]), _div(a0["conv"], a0["clicks"])
    scvr1, scvr0 = _div(s1["conv"], s1["clicks"]), _div(s0["conv"], s0["clicks"])
    return {
        "has_data": bool(post) and bool(pre),
        "content_spend_share": _r(share1), "content_spend_share_pre": _r(share0),
        "content_spend_share_delta_pp": _r((share1 - share0) * 100.0) if share1 is not None and share0 is not None else None,
        "content_conv_share_delta_pp": _r((cshare1 - cshare0) * 100.0) if cshare1 is not None and cshare0 is not None else None,
        "cvr": _r(cvr1, 6), "cvr_pre": _r(cvr0, 6),
        "cvr_rel": _r(cvr1 / cvr0 - 1.0) if cvr1 is not None and cvr0 else None,
        "search_cvr_rel": _r(scvr1 / scvr0 - 1.0) if scvr1 is not None and scvr0 else None,
    }


# ----------------------------------------------------------------------------- LMDI
def _ln(a: Optional[float], b: Optional[float]) -> Optional[float]:
    if a is None or b is None or a <= 0 or b <= 0:
        return None
    return math.log(a / b)


def _logmean(a: float, b: float) -> float:
    if a <= 0 or b <= 0:
        return 0.0
    if abs(a - b) < 1e-12:
        return a
    return (a - b) / math.log(a / b)


def lmdi_cpi(pre: Sequence[T.NetworkDay], post: Sequence[T.NetworkDay]) -> dict:
    """Đóng góp CPM / CTR / CVR (và cơ cấu network) vào ΔlnCPI giữa hai cửa sổ: {'cpm':…, 'ctr':…, 'cvr':…,
    'mix':…, 'by_network': {...}}.

    CPI = Σchi ÷ Σconversion = Σᵢ qᵢ·CPIᵢ (qᵢ = tỉ trọng conversion của network i). LMDI-I cộng tính trên
    Vᵢ = qᵢ·CPIᵢ: ΔlnCPI = Σᵢ ωᵢ·[Δln qᵢ + ΔlnCPMᵢ − ΔlnCTRᵢ − ΔlnCVRᵢ], ωᵢ = L(Vᵢ¹,Vᵢ⁰)/L(CPI¹,CPI⁰).
    Network chỉ có ở một cửa sổ (hoặc có số 0) dồn vào 'mix' (phần dư) để tổng luôn khớp ΔlnCPI quan sát.
    Đơn vị: log (×100 ≈ %). Thiếu dữ liệu → 'total' None."""
    a0, a1 = _agg(pre), _agg(post)
    cpi0, cpi1 = _div(a0["cost"], a0["conv"]), _div(a1["cost"], a1["conv"])
    total = _ln(cpi1, cpi0)
    out: dict[str, Any] = {"total": _r(total, 6), "cpm": None, "ctr": None, "cvr": None, "mix": None,
                           "by_network": {}, "cpi_pre": _r(cpi0), "cpi_post": _r(cpi1)}
    if total is None:
        return out
    nets0: dict[str, list[T.NetworkDay]] = {}
    nets1: dict[str, list[T.NetworkDay]] = {}
    for r in pre:
        nets0.setdefault(r.network or "?", []).append(r)
    for r in post:
        nets1.setdefault(r.network or "?", []).append(r)
    lm_total = _logmean(cpi1, cpi0)
    cpm_s = ctr_s = cvr_s = mix_s = 0.0
    for net in sorted(set(nets0) | set(nets1)):
        g0, g1 = _agg(nets0.get(net, [])), _agg(nets1.get(net, []))
        q0, q1 = _div(g0["conv"], a0["conv"]), _div(g1["conv"], a1["conv"])
        c0, c1 = _div(g0["cost"], g0["conv"]), _div(g1["cost"], g1["conv"])
        if None in (q0, q1, c0, c1) or not (q0 and q1 and c0 and c1):
            out["by_network"][net] = {"weight": None, "note": "chỉ có ở một cửa sổ hoặc bằng 0 — dồn vào mix"}
            continue
        w = _logmean(q1 * c1, q0 * c0) / lm_total if lm_total else 0.0
        d_cpm = _ln(_div(g1["cost"], g1["impressions"]), _div(g0["cost"], g0["impressions"]))
        d_ctr = _ln(_div(g1["clicks"], g1["impressions"]), _div(g0["clicks"], g0["impressions"]))
        d_cvr = _ln(_div(g1["conv"], g1["clicks"]), _div(g0["conv"], g0["clicks"]))
        d_q = _ln(q1, q0) or 0.0
        if None in (d_cpm, d_ctr, d_cvr):
            out["by_network"][net] = {"weight": _r(w, 6), "note": "thiếu impression/click — dồn vào mix"}
            continue
        e_cpm, e_ctr, e_cvr, e_mix = w * d_cpm, -w * d_ctr, -w * d_cvr, w * d_q
        cpm_s += e_cpm
        ctr_s += e_ctr
        cvr_s += e_cvr
        mix_s += e_mix
        out["by_network"][net] = {"weight": _r(w, 6), "cpm": _r(e_cpm, 6), "ctr": _r(e_ctr, 6),
                                  "cvr": _r(e_cvr, 6), "mix": _r(e_mix, 6)}
    # phần dư (network mới/mất, thiếu impression) → mix, để cpm + ctr + cvr + mix = total
    mix_total = total - (cpm_s + ctr_s + cvr_s)
    out.update({"cpm": _r(cpm_s, 6), "ctr": _r(ctr_s, 6), "cvr": _r(cvr_s, 6), "mix": _r(mix_total, 6),
                "mix_structural": _r(mix_s, 6)})
    return out


# ----------------------------------------------------------------------------- từng mã
def _flag(code: str, p: T.Priority, where: str, text: str, detail: dict, cid: Optional[str],
          cell: Optional[str]) -> T.Flag:
    return T.Flag(code=T.DiagCode(code), p=p, where=where, flag=text, detail=detail, campaign_id=cid, cell=cell)


def _kpi_of(cell_id: Optional[str], cells: Mapping[str, T.CellMetrics]) -> Optional[float]:
    if not cell_id or cell_id not in cells:
        return None
    c = cells[cell_id]
    return _f(c.kpi_cpi) if c.valid else None


def _tcpa_time_weighted(days: Sequence[T.CampaignDay], start: date, end: date, fallback: Optional[float]) -> Optional[float]:
    vals = [float(d.tcpa) for d in days if start <= d.date <= end and _f(d.tcpa)]
    return sum(vals) / len(vals) if vals else fallback


def _d08(cid: str, m: T.CampaignMetrics, bundle: T.FactsBundle, app_id: Optional[str], *, as_of: date,
         policy: T.PolicyBundle) -> Optional[dict]:
    d1 = as_of - timedelta(days=1)
    row = next((d for d in bundle.days if d.campaign_id == cid and d.date == d1), None)
    if row is None:
        return None
    conv = float(row.conversions or 0.0)
    cost = float(row.cost or 0.0)
    tcpa = _f(row.tcpa) or _f(m.tcpa)
    if conv > 0 or tcpa is None or cost < float(_p(policy, "d08_min_spend_x_tcpa")) * tcpa:
        return None
    others = [d for d in bundle.days if d.date == d1 and d.campaign_id != cid
              and (app_id is None or d.app_id == app_id) and float(d.conversions or 0.0) > 0]
    if not others:
        return None                         # cả app 0 conversion → cổng toàn vẹn APP_ZERO_CONV, không phải D08
    today = next((d for d in bundle.days if d.campaign_id == cid and d.date == as_of), None)
    live = _f(m.extra.get("live_conversions_today")) if m.extra else None
    if today is not None:
        live = float(today.conversions or 0.0) if live is None else live
    if live is not None and live > 0:
        return None
    return {"date": d1.isoformat(), "cost_d1": _r(cost), "conversions_d1": conv, "tcpa": _r(tcpa),
            "spend_x_tcpa": _r(cost / tcpa), "other_campaigns_converting": len(others),
            "live_zero": True if live is not None else None}


def diagnose(ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle, bundle: T.FactsBundle,
             metrics: Mapping[str, T.CampaignMetrics], cells: Mapping[str, T.CellMetrics],
             quality: Mapping[str, T.QualityVerdict], integrity: T.IntegrityResult, ledger: T.LedgerState, *,
             as_of: date) -> list[T.Flag]:
    """Mọi cờ D01–D22 (ngưỡng ở policy.diagnose.*) cho camp được quản + camp người quản cùng app (chỉ báo cáo)."""
    flags: list[T.Flag] = []
    days_by: dict[str, list[T.CampaignDay]] = {}
    for d in bundle.days:
        days_by.setdefault(d.campaign_id, []).append(d)
    net_by: dict[str, list[T.NetworkDay]] = {}
    for r in bundle.network:
        net_by.setdefault(r.campaign_id, []).append(r)
    human_window = int(policy.get("cooldown_days.human_lever") or 0)

    for cid in sorted(metrics):
        m = metrics[cid]
        managed = cid in control.campaigns
        decl = control.campaigns.get(cid)
        cell_id = decl.cell if decl else m.cell
        name = campaign_name(cid, control, bundle)
        where = _where(cid, name)
        kpi = _kpi_of(cell_id, cells)
        base = {"managed": managed}
        add = lambda code, p, text, det: flags.append(  # noqa: E731
            _flag(code, p, where, text, {**base, **det}, cid, cell_id))
        cpi7, cpi14 = m.cpi7.value, m.cpi14.value
        tcpa = _f(m.tcpa)

        # D01 / D02 / D03 — trạng thái ràng buộc (stats đã tính theo ngưỡng metrics.*)
        if m.budget_state is T.BudgetState.LIMITED:
            add("D01", T.Priority.P3, "Bị giới hạn ngân sách", {"u7": _r(m.u7), "budget": _r(m.budget),
                                                                "spend_avg7": _r(m.spend_avg7)})
        if m.binding is T.BindingState.BINDING:
            add("D02", T.Priority.P3, "Bị target ràng buộc", {"b": _r(m.binding_b), "tcpa": _r(tcpa),
                                                              "cpi14": _r(cpi14)})
        elif m.binding is T.BindingState.SLACK:
            add("D03", T.Priority.P3, "Vượt chỉ tiêu (slack): CPI thấp hơn hẳn tCPA",
                {"b": _r(m.binding_b), "tcpa": _r(tcpa), "cpi14": _r(cpi14)})
        # D04 — CPI vượt KPI
        if kpi and m.cpi7.lo is not None and cpi14 is not None:
            if m.cpi7.lo > float(_p(policy, "d04_cpi7_lo80_x_kpi")) * kpi and \
                    cpi14 > float(_p(policy, "d04_cpi14_x_kpi")) * kpi:
                add("D04", T.Priority.P2, "CPI vượt KPI", {"cpi7": _r(cpi7), "cpi7_lo80": _r(m.cpi7.lo),
                                                          "cpi14": _r(cpi14), "kpi": _r(kpi),
                                                          "cpi7_lo80_x_kpi": _r(m.cpi7.lo / kpi),
                                                          "cpi14_x_kpi": _r(cpi14 / kpi)})
        # D05 — CPI vượt target (bình quân tCPA theo thời gian, CI không chứa 1) + LMDI theo network
        start7 = m.window_end - timedelta(days=6)
        tw = _tcpa_time_weighted(days_by.get(cid, []), start7, m.window_end, tcpa)
        if tw and cpi7 is not None and m.cpi7.lo is not None:
            if cpi7 / tw > float(_p(policy, "d05_cpi7_x_tcpa")) and m.cpi7.lo / tw > 1.0:
                nets = net_by.get(cid, [])
                decomp = lmdi_cpi(_window(nets, start7 - timedelta(days=7), start7 - timedelta(days=1)),
                                  _window(nets, start7, m.window_end))
                add("D05", T.Priority.P2, "CPI vượt target", {"cpi7": _r(cpi7), "cpi7_lo80": _r(m.cpi7.lo),
                                                             "tcpa_time_weighted": _r(tw),
                                                             "cpi7_x_tcpa": _r(cpi7 / tw), "lmdi": decomp})
        # D06 — tCPA lệch thực tế
        if tcpa and cpi7 is not None and abs(cpi7 / tcpa - 1.0) > float(_p(policy, "d06_tcpa_gap")):
            add("D06", T.Priority.P3, "tCPA lệch thực tế quá ngưỡng", {"cpi7": _r(cpi7), "tcpa": _r(tcpa),
                                                                       "gap": _r(cpi7 / tcpa - 1.0)})
        # D07 / D18 — learning
        if m.learning:
            add("D07", T.Priority.P3, "Đang learning", {"learning_days": m.learning_days})
            if m.learning_days > int(_p(policy, "d18_learning_days")):
                add("D18", T.Priority.P2, "Kẹt learning quá lâu", {"learning_days": m.learning_days,
                                                                   "max_days": int(_p(policy, "d18_learning_days"))})
        # D08 — chi mà 0 conversion
        d08 = _d08(cid, m, bundle, decl.app_id if decl else None, as_of=as_of, policy=policy)
        if d08:
            add("D08", T.Priority.P1, "Chi mà 0 conversion (camp khác cùng app vẫn có conversion)", d08)
        # D09 / D10 — chất lượng
        q = quality.get(cid)
        if q is not None and q.state in (T.QualityState.AMBER, T.QualityState.RED):
            add("D09", T.Priority.P1 if q.state is T.QualityState.RED else T.Priority.P2,
                f"Chất lượng {T.QUALITY_LABEL_VI[q.state]}",
                {"state": q.state.value, "cause": q.cause.value, "week": q.week, "n": q.n,
                 "metrics": q.metrics})
        if q is not None:
            ob = q.metrics.get("onboarding") if isinstance(q.metrics, Mapping) else None
            ob_p = _f(ob.get("p")) if isinstance(ob, Mapping) else None
            ob_med = None
            if isinstance(ob, Mapping):
                ob_med = _f(ob.get("median")) if ob.get("median") is not None else _f(ob.get("p0"))
            junk_by_rate = ob_p is not None and ob_med and ob_p < float(_p(policy, "d10_onboarding_x_median")) * ob_med
            junk_by_reason = any("D10" in str(x) for x in (q.reasons or []))
            if junk_by_rate or junk_by_reason:
                add("D10", T.Priority.P2, "Traffic rác: onboarding thấp hơn hẳn trung vị của chính camp",
                    {"onboarding": _r(ob_p), "onboarding_median": _r(ob_med),
                     "x_median": _r(_div(ob_p, ob_med))})
        # D11 / D14 — theo network, 14 ngày so 14 ngày
        nets = net_by.get(cid, [])
        if nets:
            end = m.window_end
            post = _window(nets, end - timedelta(days=13), end)
            pre = _window(nets, end - timedelta(days=27), end - timedelta(days=14))
            min_impr = float(_p(policy, "d12_min_impr"))
            min_inst = float(_p(policy, "d12_min_installs"))
            tired = []
            for net in sorted({r.network for r in post} & {r.network for r in pre}):
                g1 = _agg(r for r in post if r.network == net)
                g0 = _agg(r for r in pre if r.network == net)
                if g0["impressions"] < min_impr and g0["conv"] < min_inst:
                    continue
                ipm1, ipm0 = _div(g1["conv"] * 1000.0, g1["impressions"]), _div(g0["conv"] * 1000.0, g0["impressions"])
                cpm1, cpm0 = _div(g1["cost"] * 1000.0, g1["impressions"]), _div(g0["cost"] * 1000.0, g0["impressions"])
                if not ipm0 or ipm1 is None or not cpm0 or cpm1 is None:
                    continue
                d_ipm, d_cpm = ipm1 / ipm0 - 1.0, cpm1 / cpm0 - 1.0
                if d_ipm <= float(_p(policy, "d11_ipm_drop")) and abs(d_cpm) <= float(_p(policy, "d11_cpm_band")):
                    tired.append({"network": net, "ipm_rel": _r(d_ipm), "cpm_rel": _r(d_cpm),
                                  "ipm": _r(ipm1), "ipm_pre": _r(ipm0)})
            if tired:
                add("D11", T.Priority.P3, "Creative mỏi: IPM giảm trong cùng network, CPM gần như đứng yên",
                    {"networks": tired})
            nd = network_deltas(nets, end, 14)
            dpp, cvr_rel = nd.get("content_spend_share_delta_pp"), nd.get("cvr_rel")
            if dpp is not None and cvr_rel is not None and dpp >= float(_p(policy, "d14_network_shift_pp")) \
                    and cvr_rel < 0:
                add("D14", T.Priority.P2, "Cơ cấu network trôi về YouTube/Display trong khi CVR giảm", nd)
        # D12 — asset (dữ liệu tuỳ chọn ở extra)
        assets = (m.extra or {}).get("assets") or []
        missing = (m.extra or {}).get("asset_formats_missing") or []
        weak, dead = [], []
        by_type: dict[str, list[dict]] = {}
        for a in assets:
            by_type.setdefault(str(a.get("field_type") or "?"), []).append(a)
        for ft, items in by_type.items():
            impr_tot = sum(float(a.get("impressions") or 0) for a in items)
            ipms = [float(a.get("installs") or 0) * 1000.0 / float(a["impressions"])
                    for a in items if float(a.get("impressions") or 0) > 0]
            med = statistics.median(ipms) if ipms else None
            # slot chết = nhận < d12_dead_slot_share × PHẦN ĐỀU (1/n) impression của loại asset đó. Ngưỡng tuyệt đối
            # (10% tổng) sai khi camp có nhiều ad group: 40 headline → phần đều 2,5% → MỌI asset "chết", brief đòi thay
            # cả asset BEST nhiều install nhất (số thật MA 10/11/2026, stress test)
            dead_thr = float(_p(policy, "d12_dead_slot_share")) / max(1, len(items))
            for a in items:
                impr = float(a.get("impressions") or 0)
                inst = float(a.get("installs") or 0)
                if impr_tot > 0 and len(items) > 1 and impr / impr_tot < dead_thr:
                    dead.append({"asset_id": a.get("asset_id"), "field_type": ft, "impr_share": _r(impr / impr_tot)})
                if med and impr > 0 and (impr >= float(_p(policy, "d12_min_impr")) or
                                         inst >= float(_p(policy, "d12_min_installs"))):
                    ipm = inst * 1000.0 / impr
                    if ipm < float(_p(policy, "d12_ipm_x_median")) * med:
                        weak.append({"asset_id": a.get("asset_id"), "field_type": ft, "ipm": _r(ipm),
                                     "median_ipm": _r(med)})
        # chủ đề cốt lõi (product_core, SPEC v2 §A): đánh dấu asset chữ yếu/slot chết đang MANG chủ đề cốt lõi để
        # brief R9 không đề xuất gỡ chúng khi gỡ làm độ phủ < tối thiểu (core_text.split_candidates quyết)
        core = _CT.core_of(control)
        texts_by_id = {(str(r.get("asset_id")), str(r.get("field_type"))): str(r.get("text") or "")
                       for r in (_CT.live_entries(m.extra) or [])}
        if core is not None and texts_by_id:
            for lst in (weak, dead):
                for w in lst:
                    t = texts_by_id.get((str(w.get("asset_id")), str(w.get("field_type"))))
                    if t:
                        hits = core.theme_hits(t)
                        if hits:
                            w["core_themes"] = hits
        if weak or dead or missing:
            add("D12", T.Priority.P3, "Asset yếu/thiếu", {"weak": weak, "dead_slots": dead,
                                                          "formats_missing": list(missing)})
        # D21 — chữ quảng cáo của camp thiếu chủ đề cốt lõi (< min_text_assets của product_core)
        cov = _CT.coverage(control, m.extra, campaign_id=cid)   # 6.6: camp không role core → không ép chủ đề cốt lõi
        if cov is not None and cov["gaps"]:
            add("D21", T.Priority.P2, "Chữ quảng cáo thiếu chủ đề cốt lõi của sản phẩm",
                {"gaps": cov["gaps"], "lines": cov["lines"]})
        # D13 — geo (dữ liệu tuỳ chọn ở extra)
        geo = _geo_rows((m.extra or {}).get("geo"))
        if geo:
            cell_decl = control.cells.get(cell_id) if cell_id else None
            targets = {c.upper() for c in (cell_decl.countries if cell_decl else [])}
            total = sum(float(g.get("cost") or 0) for g in geo)
            off = sum(float(g.get("cost") or 0) for g in geo if targets and not g.get("unknown")
                      and str(g.get("country", "")).upper() not in targets)
            off_share = _div(off, total)
            bad_countries = []
            if cell_decl is not None and cell_decl.multi_country:
                for g in geo:
                    gk = _f(g.get("kpi")) or kpi
                    gc = _div(_f(g.get("cost")), _f(g.get("installs")))
                    if gk and gc is not None and gc >= float(_p(policy, "d13_country_cpi_x_kpi")) * gk:
                        bad_countries.append({"country": g.get("country"), "cpi": _r(gc), "kpi": _r(gk)})
            if (off_share is not None and off_share > float(_p(policy, "d13_offgeo_spend_share"))) or bad_countries:
                add("D13", T.Priority.P2, "Geo lệch", {"offgeo_spend_share": _r(off_share),
                                                      "bad_countries": bad_countries})
        # D15 — thiếu ngân sách (chỉ chẩn đoán). SPEC v3 §C.4.1 mục 7: KHÔNG miễn cho camp nào — camp test / chuyên đề
        # máy tạo đã ≥ 50 × tCPA lúc tạo, nên D15 trên chúng nghĩa là ngân sách bị hạ sau đó (đúng lúc cần cảnh báo)
        budget = _f(m.budget)
        min_x = float(_p(policy, "d15_budget_x_tcpa"))
        if budget is not None and tcpa and budget < min_x * tcpa:
            add("D15", T.Priority.P3, "Thiếu ngân sách so với hướng dẫn của Google",
                {"budget": _r(budget), "tcpa": _r(tcpa), "budget_x_tcpa": _r(budget / tcpa), "min_x_tcpa": min_x,
                 "purpose": (decl.purpose if decl is not None and decl.registered else None)})
        # D16 — sửa từ ngoài (người, recommendation tự áp, rule, script)
        since = as_of - timedelta(days=human_window)
        edits = [c for c in bundle.timeline if c.campaign_id == cid and c.source != "ledger"
                 and c.actor_kind in _HUMAN_KINDS + _AUTOMATION_KINDS and (_ts_date(c.ts) or as_of) >= since]
        if edits:
            auto = [c for c in edits if c.actor_kind in _AUTOMATION_KINDS]
            add("D16", T.Priority.P1 if auto else T.Priority.P2, "Có sửa từ ngoài engine",
                {"edits": [{"ts": T.to_jsonable(c.ts), "field": c.field, "before": c.before, "after": c.after,
                            "actor_kind": c.actor_kind, "client_type": c.client_type} for c in edits[-10:]],
                 "automation": bool(auto), "window_days": human_window})

    # D17 — volume chậm kế hoạch (cấp ô). "Còn dư địa" chỉ nói khi CPI BIÊN (không phải CPI bình quân tháng) còn dưới
    # KPI — CPI tháng thấp mà CPI biên đã ≥ KPI nghĩa là thêm tiền không mua được install dưới KPI (rep_39 §6 P4)
    for cell_id in sorted(cells):
        c = cells[cell_id]
        kpi = _kpi_of(cell_id, cells)
        fz = getattr(c, "feasibility", None) or {}
        und = fz.get("underdelivery") or {}
        if kpi and fz.get("state") == "INFEASIBLE":
            flags.append(_flag("D19", T.Priority.P1, f"ô {cell_id}", "KPI CPI không khả thi với volume hiện tại",
                               {"cpi14": _r(_f(fz.get("cpi14"))), "cpi14_lo80": _r(_f(fz.get("cpi14_lo80"))),
                                "kpi": _r(kpi), "streak_days": fz.get("streak_days"),
                                "installs_per_day": _r(_f(fz.get("ipd7"))), "floor_ipd": _r(_f(fz.get("floor_ipd"))),
                                "review_due": bool(fz.get("review_due"))}, None, cell_id))
        if kpi and und.get("flag"):
            flags.append(_flag("D20", T.Priority.P2, f"ô {cell_id}",
                               "Thiếu tiêu ngân sách: chi thêm không mua được install dưới KPI",
                               {"pace_streak_days": und.get("pace_streak_days"),
                                "marginal_cpi_lo80": _r(_f(und.get("marginal_cpi_lo80"))), "kpi": _r(kpi),
                                "max_spend_pd_at_kpi": _r(_f(und.get("max_spend_pd_at_kpi"))),
                                "max_spend_pct_plan": _r(_f(und.get("max_spend_pct_plan")))}, None, cell_id))
        # D22 — phanh giá trị ĐANG ÁP: LTV/CAC thị trường dưới infeasible_ratio × mục tiêu liên tiếp infeasible_weeks lần
        # tính → máy ngừng cắt trần chi, KPI Me/Re không khả thi (SPEC v2 §C — chống vòng xoáy cắt mãi)
        vg = getattr(c, "value_guard", None) or {}
        if vg.get("applied") and vg.get("infeasible"):
            flags.append(_flag("D22", T.Priority.P1, f"ô {cell_id}",
                               "LTV/CAC thị trường dưới mục tiêu nhiều lần tính liền — KPI Me/Re không khả thi",
                               {"market": vg.get("market"), "ltv_cac": _r(_f(vg.get("ratio"))),
                                "target": _r(_f(vg.get("target"))), "r": _r(_f(vg.get("r"))),
                                "weeks_below": vg.get("weeks_below"), "k": _r(_f(vg.get("k")))}, None, cell_id))
        if not kpi or c.pace is None or c.cpi_mtd is None:
            continue
        if c.pace < float(_p(policy, "d17_pace_max")) and c.cpi_mtd <= float(_p(policy, "d17_cpi_month_x_kpi")) * kpi:
            mlo = _f(und.get("marginal_cpi_lo80"))
            if und.get("flag") or (mlo is not None and mlo >= kpi):
                continue                                # CPI biên đã ≥ KPI → không có dư địa (D20 nói thay)
            text = ("Volume chậm kế hoạch trong khi CPI biên còn dưới KPI" if mlo is not None else
                    "Volume chậm kế hoạch — CPI tháng thấp hơn KPI nhưng chưa đo được CPI biên (chưa chắc còn dư địa)")
            flags.append(_flag("D17", T.Priority.P2, f"ô {cell_id}", text,
                               {"pace": _r(c.pace), "cpi_mtd": _r(c.cpi_mtd), "kpi": _r(kpi),
                                "cpi_mtd_x_kpi": _r(c.cpi_mtd / kpi), "marginal_cpi_lo80": _r(mlo)}, None, cell_id))
    return flags


def flags_by_campaign(flags: Sequence[T.Flag]) -> dict[str, list[T.Flag]]:
    """campaign_id → cờ của camp; cờ cấp ô dưới khoá "cell:<ô>"; cờ cấp sản phẩm dưới khoá "product"."""
    out: dict[str, list[T.Flag]] = {}
    for f in flags:
        if f.campaign_id:
            key = f.campaign_id
        elif f.cell:
            key = f"cell:{f.cell}"
        else:
            key = "product"
        out.setdefault(key, []).append(f)
    return out
