"""allocate — chế độ tháng + KPI nội bộ theo ô (§1, A2, R7 của plan). Tiền USD.

- spend/installs MTD (tháng của NGÀY HÔM NAY theo múi giờ org; dữ liệu tới facts.as_of);
- projection_month = spend_mtd + số ngày còn lại (sau as_of) × Σ_camp đang bật min(ngân sách ngày, chi TB 7 ngày);
- auto_ceiling_pct = policy.budget.auto_ceiling_pct khi ĐỦ điều kiện tự vượt (CPI biên ≤ 1,0×KPI, CPI tháng sau khi
  thêm ≤ 0,95×KPI, chất lượng không AMBER/RED, không lệch User Ads) — ngược lại 1,00. CPI biên không ước được
  (chênh install chưa rõ) = chưa chứng minh ⇒ 1,00;
- approved_ceiling_pct = mức duyệt còn hạn trong ledger_state.approvals (kẹp bậc: LEADER ≤ leader_ceiling,
  OWNER ≤ owner_ceiling) — không có thì = auto_ceiling_pct;
- regime: CUT nếu cpi_mtd > KPI hoặc projection_pct > trần đang được phép; SCALE nếu cpi_mtd ≤ cpi_buffer×KPI và
  còn dư trần; còn lại HOLD;
- cell_kpi: KPI_ô = λ × CPI28_ô (giữ thứ hạng chi phí giữa ô — ô rẻ như Brand nhận KPI thấp, ô đắt nhận KPI cao),
  kẹp [floor, cap]×KPI thị trường, λ lớn nhất sao cho bình quân theo install ≤ cpi_buffer×KPI; ô ít mẫu → KPI;
- cell_daily_cap = 1,5 × (trần tháng được phép ÷ số ngày tháng) × tỉ trọng chi 14 ngày của ô (Σ = trần A4);
- experiment_spend_mtd: chi MTD của thực thể thuộc action is_experiment đã chạy (ledger).
- SPEC v3 §D.10: quỹ chung ≤ testing.max_share_month (20%) — test theo yêu cầu giữ chỗ trước (testing_asa.reserved_by_
  market, ghi thêm thuộc tính `test_reserved_by_market`), quỹ thám hiểm = min(experiment_budget_pct, 20% − cam kết test);
  §C.4.2 mục 3: KPI ô Discovery tính trên search term đã loại term BRAND (route_term); ô mới chưa có số (vd ADVANTAGE)
  nhận KPI thị trường."""
from __future__ import annotations

import calendar
import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

import pandas as pd

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import stats  # noqa: E402

A4_DAILY_SUM_X = 1.5     # Σ ngân sách ngày ≤ 1,5 × (trần tháng ÷ số ngày) — chép từ A4 để chia trần theo ô


def _local_date(now: datetime, tz: str) -> date:
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    try:
        from zoneinfo import ZoneInfo
        return now.astimezone(ZoneInfo(tz)).date()
    except Exception:  # noqa: BLE001
        return now.astimezone(timezone.utc).date()


def _floor4(x: float) -> float:
    """Làm tròn XUỐNG 0,0001 (KPI ô làm tròn về phía an toàn — không đẩy bình quân vượt đích)."""
    return math.floor(x * 10000.0) / 10000.0


def _parse_ts(v: Any) -> Optional[datetime]:
    if isinstance(v, datetime):
        return v if v.tzinfo else v.replace(tzinfo=timezone.utc)
    try:
        t = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
        return t if t.tzinfo else t.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return None


def _camp(daily: pd.DataFrame) -> pd.DataFrame:
    if daily is None or not len(daily):
        return pd.DataFrame(columns=["date", "campaign_id", "market", "ctype", "installs", "spend", "entity_key"])
    return daily[daily["level"] == "campaign"]


def _sum(df: pd.DataFrame, lo: date, hi: date) -> tuple[float, float]:
    d = df[(df["date"] >= lo) & (df["date"] <= hi)]
    return float(d["spend"].sum()), float(d["installs"].sum())


def _cell_key(market: str, ctype: str) -> Optional[str]:
    try:
        ct = M.CampaignType(ctype)
    except ValueError:
        return None
    if ct == M.CampaignType.UNKNOWN or not market:
        return None
    return M.CellKey(market, ct).key()


def _approved(ledger_state: Any, policy: dict, now: datetime) -> Optional[float]:
    b = policy.get("budget") or {}
    ttl = float(b.get("approval_ttl_hours", 24))
    lead_cap = float(b.get("leader_ceiling_pct", 1.35))
    own_cap = float(b.get("owner_ceiling_pct", 1.50))
    best: Optional[float] = None
    for _aid, ap in (getattr(ledger_state, "approvals", None) or {}).items():
        if not isinstance(ap, dict):
            continue
        ts = _parse_ts(ap.get("ts"))
        pct = ap.get("ceiling_pct")
        if ts is None or not isinstance(pct, (int, float)):
            continue
        if not (timedelta(0) <= now - ts <= timedelta(hours=ttl)):
            continue
        tier = str(ap.get("tier") or "").upper()
        cap = own_cap if tier == M.ApprovalTier.OWNER.value else lead_cap if tier == M.ApprovalTier.LEADER.value else 0.0
        v = min(float(pct), cap)
        if v > 0 and (best is None or v > best):
            best = v
    return best


def _experiment_spend(ledger_state: Any, daily: pd.DataFrame, month_start: date, as_of: date) -> float:
    if ledger_state is None or daily is None or not len(daily):
        return 0.0
    try:
        from asa_autopilot.core import ledger as L
        acts = L.executed(ledger_state)
    except Exception:  # noqa: BLE001
        acts = [a for a in (getattr(ledger_state, "actions", None) or {}).values() if a.get("executed_at")]
    total = 0.0
    seen: set[str] = set()
    for a in acts:
        if not a.get("is_experiment"):
            continue
        keys = {str(a.get("entity_key") or "")}
        ent = a.get("entity") or {}
        created = a.get("created_id") or (a.get("write") or {}).get("created_id")
        if created:
            kind = str(ent.get("kind") or "")
            try:
                k = M.EntityKind(kind)
                ref = M.EntityRef(k, str(created) if k == M.EntityKind.CAMPAIGN else str(ent.get("campaign_id") or ""),
                                  str(created) if k == M.EntityKind.ADGROUP else (ent.get("adgroup_id") or None),
                                  str(created) if k in (M.EntityKind.KEYWORD, M.EntityKind.NEGATIVE, M.EntityKind.AD)
                                  else None)
                keys.add(ref.key())
            except ValueError:
                pass
        if a.get("created_entity_key"):
            keys.add(str(a["created_entity_key"]))
        keys -= {"", *seen}
        if not keys:
            continue
        seen |= keys
        ex = _parse_ts(a.get("executed_at"))
        lo = max(month_start, ex.date()) if ex else month_start
        d = daily[daily["entity_key"].isin(keys) & (daily["date"] >= lo) & (daily["date"] <= as_of)]
        spent = float(d["spend"].sum())
        # Thứ mới áp trong tháng, còn sống, chưa có phán quyết watch cuối: GIỮ CHỖ trọn trần tiêu thử nghiệm của nó
        # (chi thật trễ 2 ngày dữ liệu — không giữ chỗ thì mỗi ngày máy lại mở cả một quỹ 10% mới).
        verdict = str(((a.get("watch") or {}).get("verdict")) or "")
        final = verdict in ("KEEP", "MARGINAL", "REVERT") or str(a.get("state")) == "VERIFIED"
        if ex is not None and ex.date() >= month_start and _alive(a) and not final:
            try:
                spent = max(spent, float(a.get("experiment_cost_cap") or 0.0))
            except (TypeError, ValueError):
                pass
        total += spent
    return total


UNREFLECTED_DAYS = 7     # cửa sổ chi TB của dự phóng: lệnh áp trong 7 ngày cuối dữ liệu chưa phản ánh đủ


def _executed_acts(ledger_state: Any) -> list[dict]:
    if ledger_state is None:
        return []
    try:
        from asa_autopilot.core import ledger as L
        return L.executed(ledger_state)
    except Exception:  # noqa: BLE001
        return [a for a in (getattr(ledger_state, "actions", None) or {}).values() if a.get("executed_at")]


def _alive(a: dict) -> bool:
    return not a.get("rolled_back_by") and str(a.get("state")) not in ("ROLLED_BACK", "REVERTED_BY_HUMAN")


def _is_camp_lever(a: dict) -> bool:
    kind = str((a.get("entity") or {}).get("kind") or "")
    return kind == M.EntityKind.CAMPAIGN.value and str(a.get("field")) in (M.Field.DAILY_BUDGET.value,
                                                                           M.Field.STATUS.value)


def _status_on(v: Any) -> bool:
    return str(v or "").strip().upper() in ("ENABLED", "ACTIVE")


def _recently_changed_camps(facts: M.Facts, ledger_state: Any, data_end: date) -> dict[str, float]:
    """Camp vừa TĂNG ngân sách ngày / vừa BẬT (máy hoặc người) mà chi TB 7 ngày chưa phản ánh đủ → {cid: phần tăng
    ngân sách ngày (USD); inf = vừa bật, lấy trọn ngân sách}. Giảm ngân sách / tạm dừng không tính."""
    lo = data_end - timedelta(days=UNREFLECTED_DAYS)
    out: dict[str, float] = {}

    def add(cid: str, extra: float) -> None:
        if cid and not cid.upper().startswith("NEW"):
            out[cid] = max(out.get(cid, 0.0), extra)
    for a in _executed_acts(ledger_state):
        ex = _parse_ts(a.get("executed_at"))
        if ex is None or ex.date() <= lo or not _is_camp_lever(a) or not _alive(a):
            continue
        cid = str((a.get("entity") or {}).get("campaign_id") or "")
        created = str(a.get("created_id") or (a.get("write") or {}).get("created_id") or "")
        if str(a.get("field")) == M.Field.STATUS.value:
            if _status_on(a.get("after")) and not _status_on(a.get("before")):
                add(created or cid, math.inf)
        else:
            try:
                d = float(a.get("after")) - float(a.get("before"))
            except (TypeError, ValueError):
                d = math.inf
            if d > 0:
                add(cid, d)
    ch = getattr(facts, "changes", None)
    try:
        if ch is not None and len(ch):
            m = (ch["date"] > lo) & (ch["entity_type"].astype(str).str.lower() == "campaign")
            for r in ch[m].to_dict("records"):
                cid = str(r.get("campaign_id") or r.get("entity_id") or "")
                if r.get("field") == M.Field.STATUS.value:
                    if _status_on(r.get("new_value")) and not _status_on(r.get("old_value")):
                        add(cid, math.inf)
                elif r.get("field") == M.Field.DAILY_BUDGET.value:
                    try:
                        d = float(r.get("new_value")) - float(r.get("old_value"))
                    except (TypeError, ValueError):
                        d = math.inf
                    if d > 0:
                        add(cid, d)
    except Exception:  # noqa: BLE001 — thiếu cột: chỉ dựa vào sổ
        pass
    return out


def _unreflected_up_delta(ledger_state: Any, data_end: date, month_start: date, today: date) -> float:
    """Σ Δ spend tháng của lệnh TĂNG chi đã áp (còn hiệu lực) mà chi TB 7 ngày chưa phản ánh, theo phần chưa phản
    ánh. Lệnh ngân sách/trạng thái camp tính qua nhịp chi (max ngân sách ngày) — không cộng hai lần."""
    total = 0.0
    for a in _executed_acts(ledger_state):
        if str(a.get("direction")) != M.Direction.UP.value or not _alive(a) or _is_camp_lever(a):
            continue
        ex = _parse_ts(a.get("executed_at"))
        if ex is None or ex.date() > today:
            continue
        present = min(UNREFLECTED_DAYS, max(0, (data_end - ex.date()).days + 1))
        frac = 1.0 - present / float(UNREFLECTED_DAYS)
        if frac <= 0:
            continue
        try:
            d = float(a.get("month_spend_delta") or 0.0)
            if d <= 0 and a.get("is_experiment"):
                d = float(a.get("experiment_cost_cap") or 0.0)
        except (TypeError, ValueError):
            d = 0.0
        if d > 0:
            total += d * frac
    return total


def _solve_lambda(cells: list[dict], target: float) -> float:
    """λ lớn nhất sao cho Σ inst·clamp(λ·cpi) / Σ inst ≤ target (hàm không giảm theo λ → chia đôi)."""
    tot = sum(c["inst"] for c in cells)
    if tot <= 0:
        return 0.0

    def f(lam: float) -> float:
        return sum(c["inst"] * (c["fixed"] if c["fixed"] is not None else
                                min(c["hi"], max(c["lo"], lam * c["cpi"]))) for c in cells) / tot

    lo, hi = 0.0, 1.0
    while f(hi) <= target and hi < 1e6:
        hi *= 2
    if f(hi) <= target:
        return hi
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(mid) <= target:
            lo = mid
        else:
            hi = mid
    return lo


def _value_factor(value_k: Optional[dict], camp: pd.DataFrame, as_of: date) -> tuple[Optional[float], dict, list, dict]:
    """(K, {thị trường: k}, [thị trường có chi mà hệ số chặn nới], {thị trường: tỉ trọng chi 28 ngày}).

    K = Σ_m tỉ_trọng_chi_28_ngày_m × k_m (thị trường không khai hệ số: k = 1). Hệ số sai kiểu → k = min(·, 1) và chặn
    nới (đọc lỗi = không nới). Không có chi 28 ngày → K = min(1, min k) (không biết tỉ trọng thì không nới)."""
    if value_k is None:
        return None, {}, [], {}
    ks: dict[str, float] = {}
    exp: dict[str, str] = {}
    for m, v in (value_k or {}).items():
        k = v.get("k") if isinstance(v, dict) else None
        ok = isinstance(k, (int, float)) and not isinstance(k, bool) and math.isfinite(float(k)) and float(k) > 0
        ks[str(m)] = float(k) if ok else 1.0
        e = str(v.get("expand") or "") if isinstance(v, dict) else ""
        exp[str(m)] = e if ok and e in ("open", "block", "neutral") else "block"
        if exp[str(m)] == "block":
            # đang chặn nới (dữ liệu lỗi/cũ — STALE_HOLD giữ k cũ, kể cả k > 1): phần NỚI không có hiệu lực ở bất kỳ
            # đâu (K lẫn trọng số trần ngày ô); phần CẮT (k < 1) vẫn giữ
            ks[str(m)] = min(ks[str(m)], 1.0)
    c28 = camp[(camp["date"] > as_of - timedelta(days=28)) & (camp["date"] <= as_of)] if len(camp) else camp
    sp = {str(m): float(g["spend"].sum()) for m, g in c28.groupby("market") if str(m)} if len(c28) else {}
    sp = {m: v for m, v in sp.items() if v > 0}
    tot = sum(sp.values())
    if tot > 0:
        share = {m: v / tot for m, v in sp.items()}
        K = sum(s * ks.get(m, 1.0) for m, s in share.items())
    else:
        share = {}
        K = min([1.0] + list(ks.values()))
    blocked = sorted(m for m in sp if exp.get(m) == "block")
    if tot <= 0 and any(e == "block" for e in exp.values()):
        blocked = sorted(m for m, e in exp.items() if e == "block")
    return K, ks, blocked, share


def _discovery_nonbrand(facts: M.Facts, bundle: M.Bundle, as_of: date) -> dict[str, tuple[float, float]]:
    """SPEC v3 §C.4.2 mục 3: ô Discovery → (chi, install) 28 ngày trên báo cáo search term ĐÃ loại term route_term xếp
    vào BRAND (Discovery không đặt được negative brand chủ, Search Match khớp truy vấn brand qua metadata app — install
    brand rẻ làm KPI ô Discovery thấp giả). Ô không có dòng search term → không có mục (KPI ô giữ KPI thị trường)."""
    st = getattr(facts, "searchterms", None)
    if not isinstance(st, pd.DataFrame) or not len(st) or not {"market", "ctype", "spend", "installs"} <= set(st.columns):
        return {}
    dcol = "date" if "date" in st.columns else ("period_start" if "period_start" in st.columns else None)
    if dcol is None:
        return {}
    d = pd.to_datetime(st[dcol], errors="coerce").dt.date
    sub = st[(d > as_of - timedelta(days=28)) & (d <= as_of)
             & (st["ctype"].astype(str).str.upper() == M.CampaignType.DISCOVERY.value)]
    if not len(sub):
        return {}
    from asa_autopilot import diagnose as D
    try:
        router = D.make_router(facts, bundle)
    except Exception:  # noqa: BLE001 — không định tuyến được → không loại được brand: KPI ô giữ KPI thị trường
        return {}
    if router is None or router.brands is None:
        return {}
    sub = D.exclude_brand_terms(sub, router)
    out: dict[str, tuple[float, float]] = {}
    for m, g in sub.groupby(sub["market"].astype(str)):
        ck = _cell_key(str(m), M.CampaignType.DISCOVERY.value)
        if ck:
            out[ck] = (float(pd.to_numeric(g["spend"], errors="coerce").fillna(0).sum()),
                       float(pd.to_numeric(g["installs"], errors="coerce").fillna(0).sum()))
    return out


def allocate(facts: M.Facts, bundle: M.Bundle, memory: Any, ledger_state: Any, *, now: datetime,
             quality: Optional[dict] = None, kpi_override: Optional[dict] = None,
             value_k: Optional[dict] = None, lines: Optional[list] = None) -> M.Allocation:
    """`quality`: trạng thái chất lượng TUẦN (quality.for_run); None → tuần mới nhất trong sổ (quality.current).
    Thị trường có chi mà chưa có kết quả tuần → coi như không đạt (không tự vượt).
    `kpi_override`: {thị trường: KPI} người đã duyệt qua thư xem lại KPI (feasible.decisions — đã kẹp ≤ 1,3 × KPI
    control). Có override → KPI ô + chế độ tháng nhắm KPI hiệu lực (bình quân theo install 28 ngày của KPI từng thị
    trường); trần cứng vẫn theo KPI control.
    `value_k`: {thị trường: {k, expand}} hệ số trần chi LTV/CAC (valueguard.alloc_factors; None = không áp). Ngân sách
    hiệu lực = kế hoạch × K (K = Σ tỉ trọng chi 28 ngày × k_m): mức tự vượt = min(auto × K, trần LEADER, trần cứng);
    thị trường có chi mà hệ số chặn nới → không tự vượt (mức tự vượt = min(1, K) — K < 1 ⇒ CUT, R7 cắt về K × kế
    hoạch); trần ngày theo ô chia lại theo tỉ trọng × k_m. budget_month / trần cứng / mức người duyệt KHÔNG đổi."""
    pol = bundle.policy
    b = pol.get("budget") or {}
    al = pol.get("allocation") or {}
    kpi = float(bundle.kpi_cpi)
    ovr = {str(m): float(v) for m, v in (kpi_override or {}).items()
           if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)) and float(v) > 0}
    budget = float(bundle.budget_month)
    buf = float(b.get("cpi_buffer_x_kpi", 0.95))
    notes: list[str] = []
    today = _local_date(now, bundle.timezone)
    month_start = today.replace(day=1)
    dim = calendar.monthrange(today.year, today.month)[1]
    month_end = month_start + timedelta(days=dim - 1)
    as_of = facts.as_of
    camp = _camp(facts.daily)
    by_mkt = {**{str(m): float(v) for m, v in (bundle.control.get("kpi_cpi_by_market") or {}).items()}, **ovr}
    kt = kpi                                      # KPI sản phẩm máy nhắm (= control khi không có override)
    if ovr and len(camp):
        c28m = camp[(camp["date"] > as_of - timedelta(days=28)) & (camp["date"] <= as_of)]
        w = {str(m): float(g["installs"].sum()) for m, g in c28m.groupby("market") if str(m)} if len(c28m) else {}
        tw = sum(v for v in w.values() if v > 0)
        if tw > 0:
            kt = sum(v * by_mkt.get(m, kpi) for m, v in w.items() if v > 0) / tw
        notes.append(f"KPI hiệu lực {kt:.4f} USD (có KPI thị trường người duyệt qua thư xem lại KPI: "
                     f"{', '.join(f'{m} {v:.2f}' for m, v in sorted(ovr.items()))})")

    # --- MTD + dự phóng (BẢO THỦ — trần 120%/150% dựa vào số này)
    # Ngày dữ liệu cuối THẬT (≤ as_of): dữ liệu trễ thêm thì ngày thiếu tính vào "còn lại" theo nhịp, không thành 0.
    cmax = camp["date"].max() if len(camp) else None
    data_end = min(as_of, cmax) if cmax is not None and cmax >= month_start - timedelta(days=7) else as_of
    if data_end < as_of:
        notes.append(f"dữ liệu camp mới tới {data_end} (< {as_of}): ngày thiếu dự phóng theo nhịp chi")
    spend_mtd, inst_mtd = _sum(camp, month_start, min(data_end, month_end))
    cpi_mtd = spend_mtd / inst_mtd if inst_mtd > 0 else None
    remaining = max(0, (month_end - max(data_end, month_start - timedelta(days=1))).days)
    run_rate = 0.0
    last7 = camp[(camp["date"] > data_end - timedelta(days=7)) & (camp["date"] <= data_end)]
    avg7 = (last7.groupby("campaign_id")["spend"].sum() / 7.0).to_dict() if len(last7) else {}
    camps = {es.ref.campaign_id: es for es in facts.entities.values() if es.ref.kind == M.EntityKind.CAMPAIGN}
    fresh = _recently_changed_camps(facts, ledger_state, data_end)
    for cid in set(camps) | set(avg7):
        es = camps.get(cid)
        a7 = float(avg7.get(cid, 0.0))
        if es is not None and (es.status == "PAUSED" or es.deleted):
            continue
        # Chi TB 7 ngày (không kẹp ở ngân sách ngày — Apple chi vượt ngân sách ngày có thật). Camp vừa BẬT trong
        # cửa sổ dữ liệu chưa phản ánh → max(ngân sách ngày, chi TB 7 ngày); vừa TĂNG ngân sách Δ → chi TB 7 ngày + Δ
        # (kẹp ở ngân sách ngày mới).
        if es is not None and es.daily_budget is not None and cid in fresh:
            bud = float(es.daily_budget)
            run_rate += max(bud, a7) if math.isinf(fresh[cid]) else max(a7, min(bud, a7 + fresh[cid]))
        else:
            run_rate += a7
    pending = _unreflected_up_delta(ledger_state, data_end, month_start, today)
    if pending > 0:
        notes.append(f"cộng {pending:.2f} USD lệnh tăng chi đã áp mà dữ liệu chi chưa phản ánh")
    projection = spend_mtd + remaining * run_rate + pending
    proj_pct = projection / budget if budget > 0 else float("inf")
    if not camps:
        notes.append("không có snapshot camp: dự phóng dùng chi TB 7 ngày, không biết ngân sách ngày")

    # --- chất lượng (sản phẩm) — kết quả chấm TUẦN, dùng nguyên tới lần chấm sau
    from asa_autopilot import quality as Q
    qa = quality if quality is not None else Q.current(ledger_state, bundle, today)[0]
    spend_markets = sorted({str(m) for m in camp["market"].unique() if str(m)}) if len(camp) else []
    req = b.get("self_overspend_requires") or {}
    bad_states = {str(s) for s in (req.get("quality_not") or ["AMBER", "RED"])}

    def _q_bad(m: str) -> bool:
        r = qa.get(m)
        if not isinstance(r, dict):
            return True
        st = r.get("state")
        return str(getattr(st, "value", st)) in bad_states or bool(((r.get("detail") or {}).get("user_ads_gap")
                                                                    or {}).get("flag"))
    q_bad = [m for m in spend_markets if _q_bad(m)]

    # --- CPI biên sản phẩm (14 ngày gần so với 14 ngày trước)
    s_b, i_b = _sum(camp, as_of - timedelta(days=13), as_of)
    s_a, i_a = _sum(camp, as_of - timedelta(days=27), as_of - timedelta(days=14))
    marg = stats.marginal_cpi(s_a, i_a, s_b, i_b)
    marg_cpi = marg["cpi"] if marg else None

    auto_pct = float(b.get("auto_ceiling_pct", 1.20))
    reasons: list[str] = []
    # --- hệ số giá trị LTV/CAC (valueguard): nhân vào mức tự vượt, KẸP ≤ mức tự vượt của bậc "máy tự làm"
    # (budget.auto_ceiling_pct). k > 1 KHÔNG đẩy lệnh tăng lên vùng 120–135% thành AUTO — vùng đó vẫn là email xin
    # Leader duyệt (bảng bậc docs/asa-autopilot.md; đổi bậc là quyết định của chủ dự án, rep_37 §4). k > 1 chỉ dồn trần
    # ngày ô về thị trường giá trị cao (shares bên dưới); k < 1 hạ mức tự vượt.
    vK, vk, vblock, _vshare = _value_factor(value_k, camp, as_of)
    if vK is not None:
        cap_auto = auto_pct
        auto_pct = min(auto_pct * vK, cap_auto)
        notes.append(f"hệ số giá trị LTV/CAC K {vK:.3f} (" + ", ".join(f"{m} {k:.2f}" for m, k in sorted(vk.items()))
                     + f") — mức tự vượt {auto_pct:.0%} kế hoạch")
        if vblock:
            reasons.append(f"hệ số giá trị LTV/CAC chặn nới ở {vblock} (hệ số < 1 hoặc chưa có số LTV/CAC hợp lệ)")
    if marg_cpi is None:
        reasons.append("CPI biên chưa ước được (chênh install 14 ngày chưa rõ)")
    elif marg_cpi > float(req.get("marginal_cpi_max_x_kpi", 1.0)) * kt:
        reasons.append(f"CPI biên {marg_cpi:.2f} > {req.get('marginal_cpi_max_x_kpi', 1.0)}×KPI")
    if q_bad:
        reasons.append(f"chất lượng/User Ads không đạt ở {q_bad}")
    if marg_cpi is not None and marg_cpi > 0 and not reasons:
        inst_proj = inst_mtd + (remaining * run_rate) / (cpi_mtd or marg_cpi)
        extra = max(0.0, auto_pct * budget - projection)
        cpi_after = (projection + extra) / (inst_proj + extra / marg_cpi) if (inst_proj + extra / marg_cpi) > 0 else None
        if cpi_after is None or cpi_after > float(req.get("month_cpi_after_max_x_kpi", 0.95)) * kt:
            reasons.append(f"CPI tháng sau khi thêm {cpi_after if cpi_after is None else round(cpi_after, 2)} "
                           f"> {req.get('month_cpi_after_max_x_kpi', 0.95)}×KPI")
    if cpi_mtd is not None and cpi_mtd > buf * kt:
        reasons.append(f"CPI tháng {cpi_mtd:.2f} > {buf}×KPI")
    if reasons:
        # k < 1 (vK < 1) → mức tự vượt < 100% kế hoạch: CUT, R7 kéo dự phóng về vK × kế hoạch; k > 1 không nới khi có lý do
        auto_pct = 1.0 if vK is None else min(1.0, vK)
        notes.append(f"không tự vượt {auto_pct:.0%}: " + "; ".join(reasons))
    appr = _approved(ledger_state, pol, now)
    approved_pct = max(auto_pct, appr) if appr is not None else auto_pct
    allowed = max(auto_pct, approved_pct)
    hard = float(b.get("owner_ceiling_pct", 1.50))

    if (cpi_mtd is not None and cpi_mtd > kt) or (cpi_mtd is None and spend_mtd > 0) or proj_pct > allowed:
        regime = M.Regime.CUT
    elif (cpi_mtd is None or cpi_mtd <= buf * kt) and proj_pct < allowed:
        regime = M.Regime.SCALE
    else:
        regime = M.Regime.HOLD
    notes.append(f"regime {regime.value}: CPI tháng {None if cpi_mtd is None else round(cpi_mtd, 2)} / KPI {round(kt, 4)}, "
                 f"dự phóng {proj_pct:.0%} / trần {allowed:.0%}")

    # --- ô
    floor_x = float(al.get("cell_kpi_floor_x_kpi", 0.40))
    cap_x = float(al.get("cell_kpi_cap_x_kpi", 1.60))
    min_inst = float(al.get("min_installs_cell_for_marginal", 30))
    c28 = camp[(camp["date"] > as_of - timedelta(days=28)) & (camp["date"] <= as_of)].copy()
    c28["cell"] = [_cell_key(m, t) for m, t in zip(c28["market"], c28["ctype"])]
    cells: list[dict] = []
    cell_marg: dict[str, Optional[float]] = {}
    disc_nb = _discovery_nonbrand(facts, bundle, as_of)
    for cell, g in c28[c28["cell"].notna()].groupby("cell"):
        mkt = cell.split("|", 1)[0]
        base = float(by_mkt.get(mkt, kpi))
        sp, ins = float(g["spend"].sum()), float(g["installs"].sum())
        gb = g[g["date"] > as_of - timedelta(days=14)]
        ga = g[g["date"] <= as_of - timedelta(days=14)]
        m = stats.marginal_cpi(float(ga["spend"].sum()), float(ga["installs"].sum()),
                               float(gb["spend"].sum()), float(gb["installs"].sum()))
        cell_marg[cell] = m["cpi"] if m else None
        fixed: Optional[float] = None
        if cell.endswith("|" + M.CampaignType.DISCOVERY.value):
            # SPEC v3 §C.4.2 mục 3: KPI ô Discovery tính trên search term đã loại term BRAND; không có search term để
            # loại → giữ KPI thị trường (không để install brand rẻ kéo KPI ô xuống)
            if cell in disc_nb:
                sp, ins = disc_nb[cell]
                notes.append(f"KPI ô {cell} tính trên search term đã loại term brand: chi {sp:.2f} USD, "
                             f"{ins:.0f} install / 28 ngày")
            else:
                fixed = base
                notes.append(f"KPI ô {cell} giữ KPI thị trường (thiếu search term để loại term brand)")
        small = ins < min_inst
        cells.append({"cell": cell, "inst": max(ins, 0.0), "spend": sp, "cpi": (sp / ins) if ins > 0 else base,
                      "lo": floor_x * base, "hi": cap_x * base, "base": base,
                      "fixed": base if (small or fixed is not None) else None})
    cell_kpi: dict[str, float] = {}
    if cells:
        tot = sum(c["inst"] for c in cells)
        base_w = (sum(c["inst"] * c["base"] for c in cells) / tot) if tot > 0 else kpi
        target = buf * min(kt, base_w)
        lam = _solve_lambda(cells, target)
        for c in cells:
            v = c["fixed"] if c["fixed"] is not None else min(c["hi"], max(c["lo"], lam * c["cpi"]))
            cell_kpi[c["cell"]] = _floor4(v)
        if tot > 0:
            wavg = sum(c["inst"] * cell_kpi[c["cell"]] for c in cells) / tot
            if wavg > target + 1e-9:
                notes.append(f"KPI ô bình quân {wavg:.3f} > {target:.3f} do ô ít mẫu giữ KPI sản phẩm — hạ đều")
                k = target / wavg
                for c in cells:
                    cell_kpi[c["cell"]] = _floor4(cell_kpi[c["cell"]] * k)
    # --- trần ngân sách ngày theo ô
    allowed_month = allowed * budget
    total_cap = A4_DAILY_SUM_X * allowed_month / dim
    c14 = c28[(c28["date"] > as_of - timedelta(days=14)) & c28["cell"].notna()]
    sp14 = c14.groupby("cell")["spend"].sum().to_dict() if len(c14) else {}
    tot14 = float(sum(sp14.values()))
    cell_daily_cap: dict[str, float] = {}
    shares = {c["cell"]: ((float(sp14.get(c["cell"], 0.0)) / tot14) if tot14 > 0 else 1.0 / len(cells)) for c in cells}
    if vK is not None and cells:
        # chia lại theo tỉ trọng × k_m (Σ trần ô giữ = total_cap, vốn đã mang K qua mức tự vượt)
        wk = {cl: s * vk.get(cl.split("|", 1)[0], 1.0) for cl, s in shares.items()}
        tw = sum(wk.values())
        if tw > 0:
            shares = {cl: w / tw for cl, w in wk.items()}
    for c in cells:
        cell_daily_cap[c["cell"]] = round(total_cap * shares[c["cell"]], 2)
    # SPEC v3: ô MỚI (camp đang bật — vd ADVANTAGE / camp máy tạo — mà chưa có số 28 ngày) nhận KPI thị trường làm KPI
    # ô (như ô ít mẫu), để luật số / phiếu test không lùi về KPI sản phẩm trộn
    for es in facts.entities.values():
        if es.ref.kind != M.EntityKind.CAMPAIGN or es.status == "PAUSED" or es.deleted:
            continue
        ct = es.ctype.value if isinstance(es.ctype, M.CampaignType) else str(es.ctype or "")
        ck = _cell_key(str(es.market or ""), ct)
        if ck and ck not in cell_kpi:
            cell_kpi[ck] = _floor4(float(by_mkt.get(str(es.market), kpi)))
            notes.append(f"ô mới {ck} chưa có số 28 ngày — KPI ô = KPI thị trường")

    exp_pct = float((pol.get("structure") or {}).get("experiment_budget_pct", 0.10))
    exp_cap = exp_pct * budget
    exp_mtd = _experiment_spend(ledger_state, facts.daily, month_start, as_of)
    # SPEC v3 §D.10 quỹ chung: chi thứ mới (quỹ thám hiểm của máy + test theo yêu cầu) ≤ max_share_month (20%) ngân sách
    # tháng; test theo yêu cầu GIỮ CHỖ TRƯỚC → quỹ thám hiểm = min(experiment_budget_pct, 20% − tỉ trọng test đang mở).
    # Đọc cam kết test lỗi → quỹ thám hiểm về 0 (đọc lỗi = từ chối cho chiều tăng).
    test_res: dict[str, float] = {}
    try:
        from asa_autopilot import testing_asa as TA
        test_res = TA.reserved_by_market(lines, now=now, facts=facts, bundle=bundle)
        share_max = float(TA.cfg_of(bundle).get("max_share_month", 0.20))
        reserved = float(sum(test_res.values()))
        if reserved > 0:
            exp_cap = max(0.0, min(exp_cap, share_max * budget - reserved))
            notes.append(f"quỹ chung {share_max:.0%}: test theo yêu cầu giữ chỗ {reserved:.2f} USD → quỹ thám hiểm "
                         f"{exp_cap:.2f} USD")
    except Exception as e:  # noqa: BLE001
        exp_cap = 0.0
        notes.append(f"không đọc được cam kết test ({type(e).__name__}: {e}) — quỹ thám hiểm tạm về 0")
    out = M.Allocation(month=month_start.strftime("%Y-%m"), budget_month=budget, kpi_cpi=kpi,
                        spend_mtd=round(spend_mtd, 4), installs_mtd=inst_mtd, cpi_mtd=cpi_mtd,
                        projection_month=round(projection, 4), projection_pct=proj_pct, auto_ceiling_pct=auto_pct,
                        approved_ceiling_pct=approved_pct, hard_ceiling_pct=hard, regime=regime, cell_kpi=cell_kpi,
                        cell_marginal_cpi=cell_marg, cell_daily_cap=cell_daily_cap,
                        experiment_spend_mtd=round(exp_mtd, 4), experiment_cap=round(exp_cap, 4), notes=notes,
                        pending_up_month=round(pending, 4),
                        kpi_by_market={m: float(by_mkt.get(m, kpi)) for m in
                                       sorted(set(spend_markets) | set(by_mkt))},
                        kpi_regime=round(kt, 6) if ovr else None,
                        value_factor=round(vK, 6) if vK is not None else None, value_k=dict(vk),
                        value_block=list(vblock))
    # cam kết test theo thị trường (thuộc tính phụ — model.Allocation chưa có trường; testing_asa / báo cáo đọc qua
    # getattr(alloc, "test_reserved_by_market", {}))
    setattr(out, "test_reserved_by_market", {m: round(v, 4) for m, v in test_res.items()})
    return out

