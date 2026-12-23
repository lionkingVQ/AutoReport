"""quality — cầu dao chất lượng cấp thị trường iOS (A7 của plan), chấm 1 LẦN/TUẦN.

Leader MKT chốt 07/11/2026: chất lượng user chỉ kiểm 1 tuần 1 lần (không kéo/chấm hằng ngày cho đỡ tốn dữ liệu).
  - Job tuần (run.py quality-weekly, lịch policy.quality.schedule — mặc định T5 13:35 giờ org) kéo productPerf rồi
    chấm TUẦN COHORT T2–CN vừa xong (bảng tới CN+cohort_mature_days để chỉ số chín). Kết quả ghi dòng sổ
    QUALITY_WEEK (+ file JSON) — `assess_week` / `week_record`.
  - Lượt hằng ngày KHÔNG đọc productPerf: `for_run` lấy kết quả tuần mới nhất từ sổ, dùng nguyên cho mọi ngày tới lần
    chấm sau (G17, điều kiện tự vượt trong allocate, Q_REVERT) và gắn cổng toàn vẹn "quality_week": thiếu kết quả của
    tuần đáng lẽ đã có (tuần T2–CN có CN+gate_due_days ≤ hôm nay theo ngày local org) hoặc kết quả cũ hơn → trượt →
    chỉ phanh/giảm.

iOS không gắn được chất lượng user vào camp (ATT) ⇒ chỉ đo được cấp ngày × thị trường × nền tảng từ productPerf:
  - R1 của tuần cohort (bình quân theo New User) so với nền r1_baseline_weeks tuần cohort ngay trước đó;
  - z hai tỉ lệ (chia √φ cho phân tán giữa ngày), độ tụt tương đối, độ tụt tuyệt đối (điểm %);
  - RED: rel ≤ red.rel và z ≤ red.z; AMBER: z ≤ amber.z và (rel ≤ amber.rel hoặc Δ ≤ −amber.abs_pp);
  - New User < min_new_users (ở tuần cohort hoặc nền) → INSUFFICIENT; productPerf chưa phủ hết tuần → DATA_MISSING.
  - R7 không dùng để quyết định (chưa chín ở CN+3).
Thêm: |installs ASA − User Ads| / User Ads > integrity.user_ads_max_gap trên tuần cohort → detail["user_ads_gap"]
có "flag": True (allocate/guards dùng để chặn chiều UP)."""
from __future__ import annotations

import enum
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Optional

import pandas as pd

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import stats  # noqa: E402

QS = M.QualityState
GATE = "quality_week"
DEFAULT_SCHEDULE = {"weekday": 3, "time_local": "13:35", "cohort_mature_days": 3, "gate_due_days": 4}
WEEKDAY_CODES = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")       # schtasks /D
WEEKDAY_VI = ("thứ Hai", "thứ Ba", "thứ Tư", "thứ Năm", "thứ Sáu", "thứ Bảy", "Chủ nhật")
_HHMM = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")


# ----------------------------------------------------------------------------------------------- lịch tuần
def _policy_of(x: Any) -> dict:
    pol = getattr(x, "policy", x)
    return pol if isinstance(pol, dict) else {}


def schedule(policy_or_bundle: Any) -> dict:
    """policy.quality.schedule (gộp mặc định). Giá trị hỏng → ConfigError (không đoán lịch)."""
    raw = ((_policy_of(policy_or_bundle).get("quality") or {}).get("schedule") or {})
    out = dict(DEFAULT_SCHEDULE)
    out.update({k: raw[k] for k in DEFAULT_SCHEDULE if k in raw})
    wd, hm = out["weekday"], out["time_local"]
    md, gd = out["cohort_mature_days"], out["gate_due_days"]
    ints = all(isinstance(v, int) and not isinstance(v, bool) for v in (wd, md, gd))
    if not ints or not 0 <= wd <= 6 or md < 0 or gd < 1 or not isinstance(hm, str) or not _HHMM.match(hm):
        raise M.ConfigError(f"policy.quality.schedule sai khuôn: {raw!r} (weekday 0–6 với 0=T2, time_local HH:MM, "
                            "cohort_mature_days ≥ 0, gate_due_days ≥ 1)")
    return out


def baseline_weeks(policy_or_bundle: Any) -> int:
    return int((_policy_of(policy_or_bundle).get("quality") or {}).get("r1_baseline_weeks", 8))


def _sunday_on_or_before(d: date) -> date:
    return d - timedelta(days=(d.weekday() + 1) % 7)


def scoring_week(today: date, sched: dict) -> date:
    """T2 của tuần cohort mới nhất đã chín: CN + cohort_mature_days ≤ hôm qua (bảng productPerf tới hôm qua)."""
    return _sunday_on_or_before(today - timedelta(days=1 + int(sched["cohort_mature_days"]))) - timedelta(days=6)


def due_week(today: date, sched: dict) -> date:
    """T2 của tuần cohort mà kết quả ĐÁNG LẼ đã có hôm nay: CN + gate_due_days ≤ hôm nay."""
    return _sunday_on_or_before(today - timedelta(days=int(sched["gate_due_days"]))) - timedelta(days=6)


def week_id(monday: date) -> str:
    y, w, _ = monday.isocalendar()
    return f"{y}-W{w:02d}"


def baseline_bounds(monday: date, weeks: int) -> tuple[date, date]:
    return monday - timedelta(days=7 * weeks), monday - timedelta(days=1)


def pull_window(monday: date, sched: dict, weeks: int) -> tuple[date, date]:
    """Cửa sổ kéo productPerf: T2 của tuần nền đầu → CN + cohort_mature_days."""
    return monday - timedelta(days=7 * weeks), monday + timedelta(days=6 + int(sched["cohort_mature_days"]))


# ----------------------------------------------------------------------------------------------- chấm tuần
def markets_of(facts: M.Facts, bundle: M.Bundle) -> list[str]:
    ms = set()
    if facts.daily is not None and len(facts.daily):
        ms |= {str(m) for m in facts.daily["market"].unique() if str(m)}
    ms |= {str(m) for m in ((bundle.control.get("scope") or {}).get("markets") or [])}
    return sorted(ms)


def _r1_window(df: pd.DataFrame) -> tuple[float, float, list[float], list[float]]:
    """(r1 bình quân theo New User, Σ New User, chuỗi r1 ngày, chuỗi New User ngày)."""
    d = df[df["r1"].notna() & (df["new_user"] > 0)]
    n = float(d["new_user"].sum())
    if n <= 0:
        return float("nan"), 0.0, [], []
    p = float((d["r1"] * d["new_user"]).sum() / n)
    return p, n, list(d["r1"].astype(float)), list(d["new_user"].astype(float))


def _user_ads_gap(facts: M.Facts, market: str, start: date, end: date, max_gap: float) -> dict[str, Any]:
    ua = facts.user_ads
    if ua is None or not len(ua):
        return {"flag": False, "missing": True, "detail": "không có User Ads iOS"}
    u = ua[ua["market"] == market]
    if not len(u):
        return {"flag": False, "missing": True, "detail": f"không có User Ads iOS cho {market}"}
    last = min(end, u["date"].max())
    u = u[(u["date"] >= start) & (u["date"] <= last)]
    d = facts.daily
    asa = 0.0
    if d is not None and len(d):
        c = d[(d["level"] == "campaign") & (d["market"] == market) & (d["date"] >= start) & (d["date"] <= last)]
        asa = float(c["installs"].sum())
    total = float(u["user_ads"].fillna(0).sum())
    if total <= 0:
        return {"flag": asa > 0, "missing": False, "asa_installs": asa, "user_ads": total, "gap": None,
                "window": [start.isoformat(), last.isoformat()],
                "detail": "User Ads = 0 trong khi ASA có install" if asa > 0 else "User Ads = 0"}
    gap = abs(asa - total) / total
    return {"flag": gap > max_gap, "missing": False, "asa_installs": asa, "user_ads": total, "gap": round(gap, 4),
            "window": [start.isoformat(), last.isoformat()], "max_gap": max_gap}


ATTR_ASA = "ASA"                # R1 tụt có thể do traffic ASA → được hoàn lần tăng (Q_REVERT)
ATTR_EXTERNAL = "NGOAI_ASA"     # R1 tụt KHÔNG quy được cho traffic ASA → chỉ chặn tăng, không hoàn, báo Product


def _asa_installs(facts: M.Facts, market: str, start: date, end: date) -> float:
    d = facts.daily
    if d is None or not len(d):
        return 0.0
    c = d[(d["level"] == "campaign") & (d["market"] == market) & (d["date"] >= start) & (d["date"] <= end)]
    return float(c["installs"].sum())


def _seasonal_hits(market: str, start: date, end: date) -> list[str]:
    """Mốc mùa vụ (config/seasonal_calendar.json) giao với tuần cohort của thị trường — đọc lỗi → rỗng."""
    try:
        import json as _json
        import registry  # type: ignore
        cfg = _json.loads((registry.repo_root() / "config" / "seasonal_calendar.json").read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return []
    out = []
    for ev in (cfg.get("markets") or {}).get(market) or []:
        try:
            s = date.fromisoformat(str(ev.get("ngay_bat_dau")))
            e = date.fromisoformat(str(ev.get("ngay_ket_thuc") or ev.get("ngay_bat_dau")))
        except (TypeError, ValueError):
            continue
        if s <= end and e >= start:
            out.append(str(ev.get("ten_moc") or ev.get("loai_moc") or "mốc mùa vụ"))
    return out


def attribute(results: dict[str, dict], facts: M.Facts, bundle: M.Bundle, monday: date, *,
              perf_android: Any = None) -> None:
    """Thị trường VÀNG/ĐỎ: loại trừ nguyên nhân ngoài traffic ASA TRƯỚC khi quy cho chất lượng user ASA. Ghi
    detail["attribution"] = {"verdict": ASA | NGOAI_ASA, "checks": [...], "asa_share": ...}. Phép thử (đọc được gì
    thì thử nấy; không đọc được thì ghi rõ "chưa thử", không giả là đã loại trừ):
      1. Tỉ trọng ASA trong user mới iOS: R1 thị trường = s × R1_ASA + (1 − s) × R1_khác. Kể cả user ASA giữ lại 0%,
         R1 thị trường chỉ tụt tối đa s × R1_nền — tụt thực lớn hơn ⇒ phần còn lại (organic/app) cũng tụt.
      2. Android cùng thị trường cùng tuần cũng tụt (≤ ngưỡng VÀNG tương đối) ⇒ lỗi app / bản phát hành / mùa vụ chung.
      3. Mọi thị trường iOS khác (≥ 1) cùng tụt ⇒ lỗi app / bản phát hành iOS, không phải traffic một thị trường.
      4. Tuần cohort trùng mốc mùa vụ đã khai (config/seasonal_calendar.json) ⇒ nghi mùa vụ.
    Cùng kỳ năm trước: CHƯA thử (cửa sổ kéo productPerf của job tuần chỉ có r1_baseline_weeks + 1 tuần)."""
    q = bundle.policy.get("quality") or {}
    amber_rel = float((q.get("amber") or {}).get("rel", -0.10))
    sunday = monday + timedelta(days=6)
    b_start, b_end = baseline_bounds(monday, baseline_weeks(bundle))
    bad = {m for m, r in results.items() if r.get("state") in (QS.RED, QS.AMBER)}
    for mkt in sorted(bad):
        det = results[mkt].setdefault("detail", {})
        checks: list[dict] = []
        p_b, n_r, diff = det.get("r1_base"), det.get("new_user_recent"), det.get("abs")
        asa = _asa_installs(facts, mkt, monday, sunday)
        share = None
        if n_r and p_b is not None and diff is not None:
            share = min(1.0, asa / float(n_r)) if n_r > 0 else None
            if share is not None:
                max_drop = share * float(p_b)
                ext = abs(float(diff)) > max_drop + 1e-9 and float(diff) < 0
                checks.append({"check": "asa_share", "external": ext, "asa_installs": asa, "new_user": n_r,
                               "asa_share": round(share, 4), "max_drop_pp": round(max_drop, 4),
                               "drop_pp": round(abs(float(diff)), 4),
                               "note": (f"ASA chỉ {share:.0%} user mới iOS — kể cả user ASA giữ lại 0%, R1 chỉ tụt tối đa "
                                        f"{max_drop * 100:.1f} điểm; tụt thực {abs(float(diff)) * 100:.1f} điểm".replace(".", ",")
                                        if ext else f"ASA {share:.0%} user mới iOS — đủ lớn để giải thích mức tụt")})
        if perf_android is not None and len(perf_android):
            pa = perf_android[perf_android["market"] == mkt]
            rec = pa[(pa["date"] >= monday) & (pa["date"] <= sunday)]
            base = pa[(pa["date"] >= b_start) & (pa["date"] <= b_end)]
            ar, an, _, _ = _r1_window(rec)
            ab, bn, _, _ = _r1_window(base)
            if an > 0 and bn > 0 and ab > 0:
                rel_a = (ar - ab) / ab
                ext = rel_a <= amber_rel
                checks.append({"check": "android_same_market", "external": ext, "rel": round(rel_a, 4),
                               "note": f"Android {mkt} cùng tuần {rel_a:+.0%}" + (" — cùng tụt: lỗi chung của app"
                                                                                   if ext else "")})
            else:
                checks.append({"check": "android_same_market", "external": False, "note": "chưa thử: thiếu productPerf Android"})
        else:
            checks.append({"check": "android_same_market", "external": False, "note": "chưa thử: thiếu productPerf Android"})
        others = [m for m in results if m != mkt and results[m].get("state") not in (QS.DATA_MISSING, QS.INSUFFICIENT)]
        if others:
            rels = {m: (results[m].get("detail") or {}).get("rel") for m in others}
            ext = all(isinstance(v, (int, float)) and v <= amber_rel for v in rels.values())
            checks.append({"check": "other_ios_markets", "external": ext, "rels": rels,
                           "note": "mọi thị trường iOS khác cùng tụt — lỗi app/bản phát hành iOS" if ext
                           else "thị trường iOS khác không cùng tụt"})
        hits = _seasonal_hits(mkt, monday, sunday)
        checks.append({"check": "seasonal", "external": bool(hits), "events": hits,
                       "note": ("trùng mốc mùa vụ: " + ", ".join(hits)) if hits else "không trùng mốc mùa vụ đã khai"})
        checks.append({"check": "yoy", "external": False,
                       "note": "chưa thử: cửa sổ kéo productPerf của job tuần không có cùng kỳ năm trước"})
        ext_notes = [c["note"] for c in checks if c.get("external")]
        det["attribution"] = {"verdict": ATTR_EXTERNAL if ext_notes else ATTR_ASA, "checks": checks,
                              "asa_share": None if share is None else round(share, 4),
                              "reason": "; ".join(ext_notes)}


def attribution(qa: Optional[dict], market: Optional[str]) -> dict:
    r = (qa or {}).get(market) if market else None
    det = (r or {}).get("detail") if isinstance(r, dict) else None
    a = (det or {}).get("attribution") if isinstance(det, dict) else None
    return a if isinstance(a, dict) else {}


def assess_week(facts: M.Facts, bundle: M.Bundle, monday: date, *, perf: Any = None,
                perf_android: Any = None) -> dict[str, dict]:
    """Chấm tuần cohort [monday, monday+6] so với nền r1_baseline_weeks tuần trước đó. `perf` (facts.load_perf) —
    None thì dùng facts.perf. `perf_android`: productPerf Android cùng cửa sổ (đối chứng quy nguyên nhân). Trả
    {thị trường: {"state", "detail", "week"}}; thị trường VÀNG/ĐỎ có detail["attribution"] (attribute())."""
    q = bundle.policy.get("quality") or {}
    base_weeks = baseline_weeks(bundle)
    min_nu = float(q.get("min_new_users", 500))
    amber = q.get("amber") or {}
    red = q.get("red") or {}
    max_gap = float((bundle.policy.get("integrity") or {}).get("user_ads_max_gap", 0.05))
    perf = facts.perf if perf is None else perf
    sunday = monday + timedelta(days=6)
    b_start, b_end = baseline_bounds(monday, base_weeks)
    wid = week_id(monday)
    out: dict[str, dict] = {}
    for mkt in markets_of(facts, bundle):
        detail: dict[str, Any] = {"week": wid, "recent": [monday.isoformat(), sunday.isoformat()],
                                  "baseline": [b_start.isoformat(), b_end.isoformat()]}
        detail["user_ads_gap"] = _user_ads_gap(facts, mkt, monday, sunday, max_gap)
        pm = perf[perf["market"] == mkt] if perf is not None and len(perf) else None
        if pm is None or not len(pm):
            out[mkt] = {"state": QS.DATA_MISSING, "week": wid,
                        "detail": {**detail, "reason": "thiếu productPerf iOS"}}
            continue
        last = pm["date"].max()
        detail["perf_last"] = last.isoformat() if isinstance(last, date) else str(last)
        if not isinstance(last, date) or last < sunday:
            out[mkt] = {"state": QS.DATA_MISSING, "week": wid,
                        "detail": {**detail, "reason": f"productPerf iOS mới tới {last} — chưa phủ hết tuần cohort "
                                                       f"{monday.isoformat()}..{sunday.isoformat()}"}}
            continue
        rec = pm[(pm["date"] >= monday) & (pm["date"] <= sunday)]
        base = pm[(pm["date"] >= b_start) & (pm["date"] <= b_end)]
        p_r, n_r, _, _ = _r1_window(rec)
        p_b, n_b, r_series, n_series = _r1_window(base)
        detail.update({"r1_recent": None if n_r <= 0 else round(p_r, 4), "r1_base": None if n_b <= 0 else round(p_b, 4),
                       "new_user_recent": n_r, "new_user_base": n_b})
        if n_r < min_nu or n_b < min_nu:
            out[mkt] = {"state": QS.INSUFFICIENT, "week": wid,
                        "detail": {**detail, "reason": f"New User < {min_nu:.0f}"}}
            continue
        # φ: phân tán giữa ngày của nền so với nhị thức (đếm người giữ lại theo ngày)
        phi = stats.dispersion([r * n for r, n in zip(r_series, n_series)], [p_b * n for n in n_series])
        phi_bin = phi / max(1e-9, 1.0 - p_b)            # Pearson Poisson → nhị thức
        z = stats.two_prop_z(p_r, n_r, p_b, n_b, phi=max(1.0, phi_bin))
        rel = (p_r - p_b) / p_b if p_b > 0 else 0.0
        diff = p_r - p_b
        detail.update({"z": None if z is None else round(z, 2), "rel": round(rel, 4), "abs": round(diff, 4),
                       "phi": round(max(1.0, phi_bin), 3)})
        state = QS.GREEN
        if z is not None and rel <= float(red.get("rel", -0.20)) and z <= float(red.get("z", -3.0)):
            state = QS.RED
        elif z is not None and z <= float(amber.get("z", -2.0)) and (
                rel <= float(amber.get("rel", -0.10)) or diff <= -float(amber.get("abs_pp", 0.015))):
            state = QS.AMBER
        out[mkt] = {"state": state, "week": wid, "detail": detail}
    attribute(out, facts, bundle, monday, perf_android=perf_android)
    return out


def _plain(v: Any) -> Any:
    if isinstance(v, enum.Enum):
        return _plain(v.value)
    if isinstance(v, dict):
        return {str(k): _plain(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_plain(x) for x in v]
    if isinstance(v, (datetime, date)):
        return v.isoformat()
    if isinstance(v, float):
        return v if v == v and v not in (float("inf"), float("-inf")) else None
    if isinstance(v, (str, int, bool)) or v is None:
        return v
    if hasattr(v, "item"):
        try:
            return _plain(v.item())
        except Exception:  # noqa: BLE001
            pass
    return str(v)


def week_record(code: str, assessed: dict[str, dict], monday: date, bundle: M.Bundle, *, now: datetime) -> dict:
    """Bản ghi bền của một lần chấm tuần (dòng sổ QUALITY_WEEK + file JSON <YYYY-Www>.json)."""
    b_start, b_end = baseline_bounds(monday, baseline_weeks(bundle))
    return _plain({
        "product": code, "week": week_id(monday), "cohort_start": monday, "cohort_end": monday + timedelta(days=6),
        "baseline_start": b_start, "baseline_end": b_end, "assessed_at": now, "schedule": schedule(bundle),
        "markets": {m: {"state": r["state"], "detail": r.get("detail") or {}} for m, r in sorted(assessed.items())},
    })


def from_record(rec: Optional[dict]) -> dict[str, dict]:
    """Dòng QUALITY_WEEK → dict chất lượng dùng cho lượt hằng ngày (state là QualityState)."""
    out: dict[str, dict] = {}
    if not isinstance(rec, dict):
        return out
    for mkt, r in (rec.get("markets") or {}).items():
        r = r if isinstance(r, dict) else {}
        try:
            st = QS(str(r.get("state")))
        except ValueError:
            st = QS.DATA_MISSING
        out[str(mkt)] = {"state": st, "detail": r.get("detail") or {}, "week": rec.get("week"),
                         "assessed_at": rec.get("assessed_at")}
    return out


def current(ledger_state: Any, bundle: M.Bundle, today: date) -> tuple[dict[str, dict], dict]:
    """(chất lượng theo thị trường của tuần mới nhất trong sổ, cổng "quality_week")."""
    sched = schedule(bundle)
    due = due_week(today, sched)
    need = f"tuần {week_id(due)} ({due.isoformat()}..{(due + timedelta(days=6)).isoformat()})"
    job = f"job tuần {WEEKDAY_VI[sched['weekday']]} {sched['time_local']}"
    rec = getattr(ledger_state, "quality_week", None) if ledger_state is not None else None
    if not isinstance(rec, dict):
        return {}, {"ok": False, "detail": f"chưa có kết quả chất lượng {need} trong sổ — {job} chưa chạy/chưa ghi"}
    try:
        cs = date.fromisoformat(str(rec.get("cohort_start")))
    except ValueError:
        return {}, {"ok": False, "detail": f"dòng QUALITY_WEEK hỏng (cohort_start={rec.get('cohort_start')!r})"}
    ok = cs >= due
    detail = (f"kết quả chất lượng tuần {rec.get('week')} (chấm {rec.get('assessed_at')})"
              + ("" if ok else f" cũ hơn {need} đáng lẽ đã có — {job} chưa chạy/chưa ghi"))
    return from_record(rec), {"ok": ok, "detail": detail, "week": rec.get("week"), "due_week": week_id(due)}


def for_run(facts: M.Facts, ledger_state: Any, bundle: M.Bundle, today: date) -> dict[str, dict]:
    """Lượt hằng ngày: trạng thái tuần mới nhất từ sổ + gắn cổng toàn vẹn "quality_week" vào facts.integrity."""
    qa, gate = current(ledger_state, bundle, today)
    integ = facts.integrity if isinstance(facts.integrity, dict) else {}
    integ[GATE] = gate
    integ["_ok"] = all(bool(v.get("ok")) for k, v in integ.items()
                       if k != "_ok" and isinstance(v, dict) and not v.get("advisory"))
    facts.integrity = integ
    return qa


def up_blocked(qa: dict[str, dict], market: str) -> bool:
    """Chiều UP bị chặn ở thị trường: không GREEN hoặc lệch User Ads."""
    r = qa.get(market)
    if not r:
        return True
    return r["state"] != QS.GREEN or bool((r["detail"].get("user_ads_gap") or {}).get("flag"))
