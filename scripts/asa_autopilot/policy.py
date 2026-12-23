"""policy — luật số R0–R7 + chống dao động (plan §4.2) và phân lớp AUTO / NEEDS_APPROVAL / FORBIDDEN (plan §1, A1, §5).

    plan_numeric(facts, alloc, quality, diags, ledger_state, memory, bundle, ctx, *, id_start=1, skipped=None)
        -> list[model.Action]
    classify(actions, alloc, bundle, *, day=None) -> None     (gán cls / tier / group_id SCALE-<ngày>)

Nguyên tắc:
- Tối đa 1 action / thực thể; xét luật theo thứ tự R1 → R3 → R4 → R5 → R6 (từ khoá), R3-CPA (ad group),
  R1 → R5 → R7 (camp); gặp luật đầu tiên khớp thì dừng. R2 (chất lượng ĐỎ ⇒ Q_REVERT) chạy trước mọi luật.
  Chất lượng chấm theo TUẦN (quality.py): Q_REVERT phát MỘT lần cho mỗi tuần ĐỎ × thị trường (đã gửi thì không phát
  lại; bị chặn/không gửi được thì lượt sau thử lại), cửa sổ "lần tăng 7 ngày" neo ở lúc chấm tuần.
- R0 ĐÓNG BĂNG: claude-hold / control.hold / người vừa sửa → không đụng; cooldown, đang trong cửa sổ theo dõi,
  dao động → dừng thực thể (trừ luật an toàn R1/R7/Q_REVERT không vướng cooldown/dao động); trượt cổng toàn vẹn,
  regime CUT, chất lượng chưa XANH, lịch mùa vụ → chỉ chặn chiều UP.
- Giá trị đích làm tròn 0,01 USD về phía an toàn (tăng: XUỐNG; giảm: XUỐNG, rồi kẹp sàn làm tròn LÊN).
- reason_vi là câu tất định theo template, số kiểu Việt.
- Đặc tính cốt lõi sản phẩm (bundle.core, pcore.py): lệnh gỡ (dừng keyword/ad group/camp, negative) làm độ phủ cốt
  lõi < tối thiểu bị bỏ ở R0 (accept); R1 trên keyword cốt lõi giữ độ phủ duy nhất → HẠ BID VỀ SÀN thay vì dừng;
  sàn bid = max(sàn memory, sàn cốt lõi) cho R3/R4/R6. Thiếu core: planner như cũ, guard G31 chặn (fail-closed).
- action_id tạm "PENDING-<n>" (n từ id_start); run.py gán mã thật qua ledger.next_action_id và PHẢI ánh xạ lại
  parent_action_id của action con (nếu có).
- SPEC v3 §B.4 — nhánh NGÂN SÁCH của R5 dùng lõi autopilot_core/budget_ladder.py: hết ngân sách (≥ 4/7 ngày chạm
  0,95 × ngân sách TỪNG ngày, chỉ đếm ngày sau lần đổi gần nhất) + lần tăng trước có phản ứng chi ≥ 0,30; CPI7 ≤ KPI ô
  và < CPA goal hiệu lực, CPI14 ≤ KPI ô; Brand cần share hiển thị 14 ngày < 0,80; chế độ SCALE / HOLD. Bước +10% / +20%
  (mạnh) theo thang ≤ +30% so ngân sách thấp nhất 28 ngày, nhịp 3 / 7 ngày; luỹ kế 28 ngày ≤ × 1,5 AUTO, ≤ × 2,0
  LEADER, hơn nữa CẤM; cổng tiền lệ CPI biên; camp mixed / A17 → LEADER (camp UNKNOWN: máy không đụng — mục dưới).
  Giảm đối xứng R5_BUDGET_DOWN.
  Bỏ vế "CPI ô ≤ 0,9 × KPI" và "install/tap ô ≤ 1" của nhánh ngân sách cũ (nhánh bid R5 giữ nguyên).
- SPEC v3 §C.3 — keyword cốt lõi trong camp ADVANTAGE: tỉ trọng chi của phanh CORE_SPEND_SHARE chia cho chi non-brand
  14 ngày của cả thị trường. §D.5 — thực thể test (máy tạo, purpose = test) đóng băng R3–R6 + R5 ngân sách.
- Camp chưa phân loại (CampaignType.UNKNOWN — chủ sở hữu chốt 11/11/2026, thay luật 07/11 "vẫn được phanh"): máy
  KHÔNG đụng — không tăng, không giảm, không dừng, không đổi khung (kể cả phanh R1 / R3 CPA goal / cắt nhịp chi R7).
  Một chốt cho mọi luật: `_Planner.unclassified` (gọi ở accept + accept_budget của ngân sách v3 + structure.commit
  của luật đổi khung S5/S10/S11/S12 và test); chỉ luật hoàn lệnh cũ của chính
  máy và lệnh người được qua. Camp nguy hiểm (chi mà 0 install / CPI vượt xa KPI) → dòng việc người + cảnh báo
  (`unclassified_alerts`).
"""
from __future__ import annotations

import calendar
import json
import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import diagnose as D  # noqa: E402
from asa_autopilot import pcore as PCX  # noqa: E402
from asa_autopilot.diagnose import fnum, fint, fpct, round_down, round_up  # noqa: E402

R = M.RuleId
SAFETY_RULES = {R.R1_BRAKE, R.R7_PACING, R.Q_REVERT}
# Q_REVERT ở trạng thái này = ĐÃ PHÁT cho tuần ĐỎ đó (đã gửi Apple / đang chờ đối soát) → không phát lại.
Q_REVERT_ISSUED_STATES = frozenset({"INTENT", "EXECUTED", "ALREADY_APPLIED", "VERIFIED", "ROLLED_BACK",
                                    "REVERTED_BY_HUMAN", "UNKNOWN", "READBACK_MISMATCH"})
UP, DOWN, NONE = M.Direction.UP, M.Direction.DOWN, M.Direction.NONE
# SPEC v3 §B.4 — tham số budget_ladder KHÔNG có khoá riêng trong policy ASA (cùng số với khối scale_v3 của UAC, §B.3.9).
# Khoá có ở policy (rules.R5_scale.budget_*) đè lên các số này qua _Planner.bl_cfg; ở đây chỉ còn số cố định của luật.
BUDGET_V3_FIXED: dict[str, Any] = {
    "min_step_pct": 5, "ladder_gap_days": 7, "eval_window_days": 14, "response_window_days": 3,
    "response_block_days": 28,                 # ASA: "lần tăng trước (trong 28 ngày) có spend_response ≥ 0,30"
    "precedent_window_days": 365, "cpi7_lt_target": True, "cpi7_max_x_kpi": 1.0, "cpi14_max_x_kpi": 1.0,
    "strong_cpi7_hi80_max_x_kpi": 1.0, "strong_cpi14_max_x_kpi": 0.9, "propose_cpi7_hi80_max_x_kpi": 0.9,
    "use_budget_constrained": False, "constrained_min_hit_days": 2,
    "u7_min": 99.0,                            # ASA không có nhánh U7 / BUDGET_CONSTRAINED (§B.4 điều kiện A)
    "trim_after_days": 14, "trim_budget_x_spend": 1.5, "trim_to_x_spend": 1.25,
}
# Giảm đối xứng R5_BUDGET_DOWN (§B.4 → §B.3.8): CPI7 > 1,10 × min(CPA goal hiệu lực, KPI ô) và CPI14 > KPI ô → −10%;
# CPI7_lo80 > KPI ô → −20%. Chiều giảm (an toàn) — hằng số luật, không đọc policy.
BUDGET_DOWN_V3: dict[str, float] = {"cpi7_over_x_target": 1.10, "cpi14_over_x_kpi": 1.00, "step_pct": -10,
                                    "strong_step_pct": -20}


def _money(v: Any) -> Optional[float]:
    """Số tiền từ giá trị sổ / change history ({amount}, "12.5", 12.5); không đọc được → None."""
    if isinstance(v, dict):
        v = v.get("amount")
    if isinstance(v, bool) or v is None:
        return None
    try:
        x = float(str(v).replace(",", "").split()[0]) if isinstance(v, str) else float(v)
    except (TypeError, ValueError, IndexError):
        return None
    return x if math.isfinite(x) and x > 0 else None


def budget_cfg(bundle: Any) -> dict:
    """Tham số budget_ladder (tên khối scale_v3, % cho bước) dựng từ rules.R5_scale.budget_* (phân số) của policy ASA
    (policy.py và watch.py cùng dùng). Thiếu khoá → KeyError (không tự lùi về số mặc định); bí danh cũ:
    budget_capped_days = budget_hit_days_min, budget_step (dải tuning) siết budget_step_strong."""
    c = bundle.p("rules.R5_scale", {}) or {}

    def g(name: str, *alias: str) -> float:
        for n in (name, *alias):
            v = c.get(n)
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                return float(v)
        raise KeyError(f"rules.R5_scale.{name}")
    strong = g("budget_step_strong", "budget_step")
    if isinstance(c.get("budget_step"), (int, float)) and not isinstance(c.get("budget_step"), bool):
        strong = min(strong, float(c["budget_step"]))
    small = min(g("budget_step_small"), strong)
    cfg = dict(BUDGET_V3_FIXED)
    cfg.update({
        "hit_ratio": g("budget_hit_ratio"), "hit_days_min": int(g("budget_hit_days_min", "budget_capped_days")),
        "hit_days_strong": int(g("budget_hit_days_strong")), "min_data_days": int(g("budget_min_data_days")),
        "hit_days_min_post_change": int(g("budget_hit_days_min_post_change")),
        "step_pct": 100.0 * small, "strong_step_pct": 100.0 * strong,
        "quality_missing_max_step_pct": 100.0 * g("quality_missing_max_step"),
        "spacing_days_after_10": int(g("budget_spacing_small_days")),
        "spacing_days_after_20": int(g("budget_spacing_strong_days")),
        "ladder_max_pct": 100.0 * g("budget_ladder_max"), "ladder_hold_days": int(g("budget_ladder_hold_days")),
        "anchor_floor_days": int(g("budget_anchor_floor_days")),
        "min_spend_response": g("budget_min_spend_response"),
        "marginal_cpi_max_x_kpi": g("budget_marginal_cpi_max_x_kpi"),
        "precedent_min_events": int(g("budget_precedent_min_events")),
        "revert_rise_floor_pct": 100.0 * g("budget_revert_rise_floor"),
        "revert_rise_cap_pct": 100.0 * g("budget_revert_rise_cap"),
        "propose_step_pct": 100.0 * g("budget_propose_step"),
        "cum28_auto_x": g("budget_cum28_auto_x"), "cum28_approve_x": g("budget_cum28_approve_x"),
        "brand_max_impr_share": g("brand_max_impr_share"),
        "mcpi_full_revert_x_kpi": float(c.get("revert_full_marginal_x_kpi", 1.2)),
        "mcpi_half_revert_x_kpi": float(c.get("revert_half_marginal_x_kpi", 1.0))})
    modes = c.get("allow_modes")
    cfg["allow_modes"] = [str(m).upper() for m in (modes if isinstance(modes, list) else ["SCALE", "HOLD"])]
    return cfg


def budget_history(facts: M.Facts, ledger_state: Any, key: str, cid: str, tz: str
                   ) -> list[tuple[date, float, float, bool]]:
    """Các lần đổi ngân sách ngày của camp (ngày local, cũ, mới, của bot?) — change history Apple + sổ máy (bot).
    Trùng (cùng ngày, cùng mức mới) → bản sổ máy thắng (đánh dấu bot)."""
    out: dict[tuple, tuple[date, float, float, bool]] = {}
    ch = D.df_or_empty(getattr(facts, "changes", None))
    if not ch.empty and {"field", "old_value", "new_value"} <= set(ch.columns):
        for _, r in ch.iterrows():
            fld = D.FIELD_ALIASES.get(D.norm(r.get("field")).replace(" ", ""), str(r.get("field") or ""))
            if fld != M.Field.DAILY_BUDGET.value:
                continue
            ek, rc = str(r.get("entity_key") or ""), str(r.get("campaign_id") or "")
            if ek != key and not (rc == cid and str(r.get("entity_type") or "").lower() == "campaign"):
                continue
            t = D.parse_ts(r.get("ts")) or D.parse_ts(r.get("date"))
            o, n = _money(r.get("old_value")), _money(r.get("new_value"))
            if t is None or o is None or n is None or abs(o - n) < 0.005:
                continue
            d = local_today(t, tz)
            bot = r.get("is_bot") if "is_bot" in r else False
            out[(d, round(n, 2))] = (d, o, n, bool(bot) if not (isinstance(bot, float) and math.isnan(bot)) else False)
    for a in D.executed_actions(ledger_state):
        if D.action_entity_key(a) != key or str(D._val(a.get("field"))) != M.Field.DAILY_BUDGET.value:
            continue
        t = D.exec_time(a)
        o, n = _money(a.get("before")), _money(a.get("after"))
        if t is None or o is None or n is None or abs(o - n) < 0.005:
            continue
        d = local_today(t, tz)
        out[(d, round(n, 2))] = (d, o, n, True)
    return sorted(out.values(), key=lambda x: (x[0], x[2]))


def budget_at(d: date, events: list, now_budget: float) -> float:
    """Ngân sách ngày hiệu lực của ngày `d`, dựng ngược từ ngân sách hiện tại qua chuỗi lần đổi (ngày đổi mang mức
    MỚI — budget_ladder: ngày đổi chi lẫn hai mức nên không đếm)."""
    val = float(now_budget)
    for d0, o, _n, _bot in reversed(events):
        if d < d0:
            val = float(o)
        else:
            break
    return val
# Camp chưa phân loại: lý do in vào "cân nhắc nhưng không làm"; loại cảnh báo; luật được miễn (hoàn lệnh cũ của chính
# máy — trả về mức trước lệnh, thu nhỏ dấu chân máy — và lệnh người ra ở chính lượt đó).
UNCLASSIFIED_VI = "camp chưa phân loại loại camp (UNKNOWN) — máy không đụng (không tăng, không giảm, không dừng)"
UNCLASSIFIED_ALERT_KIND = "CHUA_PHAN_LOAI"
UNCLASSIFIED_EXEMPT = M.ROLLBACK_RULES | {R.MANUAL_ORDER}
UNCLASSIFIED_MANUAL_VI = ("khai loại camp (tên theo taxonomy trong config/paid_ads_engines.json hoặc "
                          "control.campaign_types theo campaign id) để máy quản lại, hoặc người tự giảm ngân sách / "
                          "tạm dừng tay")


def is_unclassified(facts: M.Facts, a: M.Action) -> bool:
    """Lệnh `a` chạm camp chưa phân loại: ô của lệnh là UNKNOWN (ô đọc không ra loại cũng tính) HOẶC camp trong facts
    có loại UNKNOWN — một trong hai là đủ (fail-closed). Camp tạo trong cùng nhóm ('new:…', chưa có trong facts) → chỉ
    xét ô."""
    if a.cell and "|" in str(a.cell):
        try:
            if M.CellKey.parse(str(a.cell)).ctype == M.CampaignType.UNKNOWN:
                return True
        except (ValueError, KeyError):
            return True
    c = D.campaign_of(facts, a.entity.campaign_id)
    return c is not None and D.entity_market_ctype(facts, c)[1] == M.CampaignType.UNKNOWN.value


def unclassified_alerts(skipped: Optional[list]) -> list[dict]:
    """Cảnh báo cho run.alerts từ các dòng planner đã ghi cho camp chưa phân loại nguy hiểm / thị trường S5 bị chặn
    (trường `alert` của dòng skipped — máy không ra lệnh nên người phải biết). Khử trùng theo `subject`."""
    out: list[dict] = []
    seen: set = set()
    for s in skipped or []:
        al = s.get("alert") if isinstance(s, dict) else None
        if isinstance(al, dict) and al.get("subject") not in seen:
            seen.add(al.get("subject"))
            out.append(dict(al))
    return out


# ===================================================================================== thời gian
def local_today(now: datetime, tz: str) -> date:
    try:
        from zoneinfo import ZoneInfo
        return now.astimezone(ZoneInfo(tz or "UTC")).date()
    except Exception:  # noqa: BLE001
        return now.astimezone(timezone.utc).date()


def days_remaining(now: datetime, tz: str) -> int:
    d = local_today(now, tz)
    return calendar.monthrange(d.year, d.month)[1] - d.day + 1


def seasonal_frozen_markets(today: date) -> set[str]:
    """Thị trường đang trong mốc mùa vụ (config/seasonal_calendar.json) → chặn chiều UP. Đọc lỗi → rỗng
    (guard G19 vẫn là lớp cuối)."""
    try:
        import registry  # type: ignore
        cfg = json.loads((registry.repo_root() / "config" / "seasonal_calendar.json").read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return set()
    out = set()
    for mkt, evs in (cfg.get("markets") or {}).items():
        for ev in evs or []:
            try:
                s = date.fromisoformat(str(ev.get("ngay_bat_dau")))
                e = date.fromisoformat(str(ev.get("ngay_ket_thuc") or ev.get("ngay_bat_dau")))
            except (TypeError, ValueError):
                continue
            if s <= today <= e:
                out.add(str(mkt))
    return out


def down_to(before: float, step: float, cap: Optional[float] = None) -> float:
    """Đích của bước GIẢM `step` (< 0), tròn 0,01 USD: làm tròn XUỐNG (về phía an toàn) trừ khi việc đó đẩy bước thực
    vượt `cap` — trần bước policy mà guard G14 đo (mặc định |step|). Không kẹp thì chính lệnh phanh bị G14 chặn (vd CPA
    goal 3,50 × 0,85 = 2,975 → 2,97 = −15,14% > trần 15% ⇒ phanh CPA goal không bao giờ chạy). Khi đó lấy mức tròn LÊN
    sát trần (bước nhỏ hơn danh định ≤ 1 xu, vẫn là giảm)."""
    cap = abs(float(step)) if cap is None else float(cap)
    after = round_down(float(before) * (1 + float(step)))
    if before > 0 and (before - after) / before > cap + 1e-9:
        after = round_up(float(before) * (1 - cap) - 1e-9)
    return after


def install_per_tap(st: dict) -> Optional[float]:
    """Install / tap của một cửa sổ (None khi không có tap). > 1 ⇒ cột install gồm tải lại / view-through — CPI không
    phản ánh lượt tải mới nhờ tap (A3: không dùng tap→install làm căn cứ; ở đây chỉ dùng làm CỜ chặn tăng chi)."""
    taps = float(st.get("taps") or 0.0)
    return float(st.get("installs") or 0.0) / taps if taps > 0 else None


def cpi_cause(now: dict, prev: dict) -> Optional[dict]:
    """Tách CPI = CPT ÷ (install/tap) giữa hai cửa sổ: CPI tăng do CPT (đấu giá đắt hơn → hạ bid là đúng đòn bẩy) hay
    do install/tap tụt (trang store / độ liên quan / CPP → hạ bid chỉ bớt lượng, người cần kiểm trang). None khi một
    cửa sổ thiếu tap/install/chi."""
    def parts(st: dict):
        t, i, sp = float(st.get("taps") or 0), float(st.get("installs") or 0), float(st.get("spend") or 0)
        return (sp / t, i / t) if t > 0 and i > 0 and sp > 0 else (None, None)
    cn, rn = parts(now)
    cp, rp = parts(prev)
    if None in (cn, rn, cp, rp):
        return None
    c_cpt, c_rate = math.log(cn / cp), -math.log(rn / rp)     # đóng góp vào Δlog CPI
    if abs(c_cpt) < 0.05 and abs(c_rate) < 0.05:
        driver = "flat"
    else:
        driver = "cpt" if c_cpt >= c_rate else "conversion"
    return {"cpt_now": round(cn, 4), "cpt_prev": round(cp, 4), "ipt_now": round(rn, 4), "ipt_prev": round(rp, 4),
            "d_cpt": round(cn / cp - 1, 4), "d_ipt": round(rn / rp - 1, 4), "driver": driver}


def cause_text(c: Optional[dict]) -> str:
    if not c:
        return ""
    sg = lambda x: "+" if x >= 0 else "-"  # noqa: E731
    head = (f"; tách CPI 14v14: CPT {fnum(c['cpt_prev'])} → {fnum(c['cpt_now'])} USD ({sg(c['d_cpt'])}"
            f"{fpct(c['d_cpt'])}%), install/tap {fnum(c['ipt_prev'])} → {fnum(c['ipt_now'])} ({sg(c['d_ipt'])}"
            f"{fpct(c['d_ipt'])}%)")
    if c["driver"] == "cpt":
        return head + " — chủ yếu do CPT tăng (đấu giá), hạ bid là đúng đòn bẩy"
    if c["driver"] == "conversion":
        return head + (" — chủ yếu do install/tap tụt (trang store / độ liên quan / CPP): hạ bid chỉ bớt lượng, "
                       "cần người kiểm trang")
    return head


def _disp(nominal: float, actual: float) -> str:
    """% in trong lý do: bước danh định khi làm tròn chỉ lệch < 1 điểm %, ngược lại bước thực."""
    return fpct(nominal if abs(actual - nominal) < 0.01 else actual)


# ===================================================================================== bộ lập kế hoạch
class _Planner:
    def __init__(self, facts: M.Facts, alloc: Optional[M.Allocation], quality: Optional[dict], diags: Any,
                 ledger_state: Any, memory: Optional[M.Memory], bundle: M.Bundle, ctx: M.RunContext,
                 id_start: int, skipped: Optional[list]):
        self.facts, self.alloc, self.quality, self.diags = facts, alloc, quality or {}, diags or []
        self.ls, self.memory, self.b, self.ctx = ledger_state, memory or M.Memory(), bundle, ctx
        self.now = ctx.now if ctx.now.tzinfo else ctx.now.replace(tzinfo=timezone.utc)
        self.today = local_today(self.now, bundle.timezone)
        self.days_rem = days_remaining(self.now, bundle.timezone)
        self.v = D.View(facts)
        self.cells14 = self.v.cell_stats(14)
        self.hard = D.hard_limits()
        self.used: set[str] = set()
        self.unk_noted: set[str] = set()     # camp chưa phân loại đã có dòng lý do (unclassified_camps)
        self.actions: list[M.Action] = []
        self.n = id_start
        self.skipped = skipped if isinstance(skipped, list) else []
        self.disabled = set()
        for rule, until in (self.memory.disabled_rules or {}).items():
            try:
                if date.fromisoformat(str(until)[:10]) >= self.today:
                    self.disabled.add(str(rule))
            except ValueError:
                self.disabled.add(str(rule))
        hf = bundle.p("human_freeze_days", {}) or {}
        self.h_same = int(hf.get("same_lever", 14))
        self.h_other = int(hf.get("other_lever", 3))
        self.human = D.human_edits(facts, ledger_state, self.now - timedelta(days=max(self.h_same, self.h_other)))
        self.seasonal = seasonal_frozen_markets(self.today) if bundle.p("schedule.seasonal_freeze_blocks_up", True) \
            else set()
        self.hold = [str(h) for h in ((bundle.control or {}).get("hold") or [])]
        # CPI bình quân tháng > KPI: siết ngưỡng sửa (R3) về 1,0 × KPI ô. KPI ô đã co theo λ nên từ khoá vượt KPI ô
        # 1,0–1,2 lần chính là phần kéo bình quân vượt; không siết thì không lệnh nào hạ CPI (chỉ còn cắt ngân sách)
        self.cpi_over = bool(alloc is not None and alloc.cpi_mtd is not None and alloc.kpi_cpi
                             and float(alloc.cpi_mtd) > float(alloc.kpi_target))
        # trần bước GIẢM mà guard G14 đo (guards._policy_step, chiều DOWN) — để làm tròn không đẩy phanh vượt trần
        r3 = self.p("rules.R3_repair", {}) or {}
        tiers = [abs(float(t[1])) for t in (self.p("rules.R4_headroom.tiers", []) or [])]
        self.down_cap_bid = min(self.hard["bid_step"], max([abs(float(r3.get("hard_step", -0.15))),
                                                            abs(float(r3.get("step", -0.10))),
                                                            abs(float(self.p("rules.R6_squeeze.step", -0.05))),
                                                            abs(float(self.p("rules.R7_pacing.cut_step", -0.20)))]
                                                           + tiers))
        self.down_cap_cpa = min(self.hard["cpa_step"], abs(float(r3.get("hard_step", -0.15))))
        # SPEC v3 §D.5: thực thể máy tạo cho test (camp / ad group / keyword) — R3–R6 bid + R5 ngân sách không đụng
        self.test_ids: set[str] = self._test_frozen_ids()
        self._router: Any = None
        self._nb_cache: dict[str, float] = {}

    # ---------------------------------------------------------------- SPEC v3: test đóng băng, định tuyến
    def _test_frozen_ids(self) -> set[str]:
        """id thực thể do máy tạo cho test (STRUCT_CREATED purpose = test qua facts.created, hoặc EntityState mang
        purpose = test / test_id). Policy không có sổ thô nên đóng băng mọi thực thể test còn trên Apple — test đã đóng
        thì thực thể đã tạm dừng, luật số không xét thực thể tạm dừng."""
        out: set[str] = set()
        for eid, rec in (getattr(self.facts, "created", None) or {}).items():
            rec = rec or {}
            if rec.get("purpose") != "test":
                continue
            out.add(str(eid))
            if rec.get("kind") in ("campaign_create", "campaign_clone") and rec.get("campaign_id"):
                out.add(str(rec["campaign_id"]))
        for _k, e in (self.facts.entities or {}).items():
            if getattr(e, "purpose", None) == "test" or getattr(e, "test_id", None):
                r = e.ref
                out.add(str(r.keyword_id or r.adgroup_id or r.campaign_id))
        return out

    def test_frozen(self, e: Optional[M.EntityState]) -> bool:
        if e is None or not self.test_ids:
            return False
        r = e.ref
        return any(str(x) in self.test_ids for x in (r.campaign_id, r.adgroup_id, r.keyword_id) if x)

    @property
    def router(self) -> Any:
        if self._router is None:
            try:
                self._router = D.make_router(self.facts, self.b, core=self.core)
            except Exception:  # noqa: BLE001 — không định tuyến được: không trừ term brand (mẫu số lớn hơn = phanh nhẹ hơn
                self._router = False   # chỉ ở keyword ADVANTAGE; CORE_CPI_ESCALATE vẫn chạy)
        return self._router or None

    def market_nonbrand_spend14(self, mkt: Optional[str]) -> float:
        """Chi non-brand 14 ngày của CẢ thị trường (§C.3, mẫu số phanh tỉ trọng của keyword trong camp ADVANTAGE): Σ chi
        14 ngày các ô của thị trường trừ ô BRAND, trừ tiếp phần chi search term mà route_term xếp vào BRAND ở các camp
        không phải BRAND (Discovery Search Match khớp truy vấn brand qua metadata app)."""
        m = str(mkt or "")
        if m in self._nb_cache:
            return self._nb_cache[m]
        tot = sum(float(s.get("spend", 0.0)) for cell, s in self.cells14.items()
                  if D.cell_market(cell) == m and D.cell_ctype(cell) != M.CampaignType.BRAND.value)
        rt = self.router
        st = self.v.st_window(14)
        if rt is not None and not st.empty and {"search_term", "market", "spend"} <= set(st.columns):
            sub = st[st["market"].astype(str) == m]
            if "ctype" in sub.columns:
                sub = sub[sub["ctype"].astype(str).str.upper() != M.CampaignType.BRAND.value]
            tot -= sum(float(sp) for t, sp in zip(sub["search_term"], sub["spend"]) if rt.is_brand(t, m))
        self._nb_cache[m] = max(tot, 0.0)
        return self._nb_cache[m]

    # ---------------------------------------------------------------- tiện ích
    def p(self, path: str, default: Any = None) -> Any:
        v = self.b.p(path, default)
        return default if v is None else v

    def rule_on(self, rule: M.RuleId) -> bool:
        return rule.value not in self.disabled

    def skip(self, key: str, rule: M.RuleId, why: str, **extra: Any) -> None:
        self.skipped.append({"entity_key": key, "rule_id": rule.value, "reason_vi": why, **extra})

    def unclassified(self, a: M.Action) -> Optional[str]:
        """CHỐT DUY NHẤT cho camp chưa phân loại (accept của luật số + structure.commit của luật đổi khung): trả lý do
        không làm, None = được xét tiếp. Miễn luật hoàn lệnh cũ của chính máy + lệnh người (UNCLASSIFIED_EXEMPT)."""
        if a.rule_id in UNCLASSIFIED_EXEMPT or not is_unclassified(self.facts, a):
            return None
        return f"{a.rule_id.value}: {UNCLASSIFIED_VI}"

    def kpi_cell(self, cell: Optional[str]) -> float:
        return D.kpi_cell(self.alloc, self.b, cell)

    def eps(self, cell: Optional[str]) -> float:
        e = (self.memory.elasticity or {}).get(cell or "")
        return float(e) if isinstance(e, (int, float)) and e > 0 else 1.0

    # ---------------------------------------------------------------- R0
    def hard_freeze(self, key: str, e: M.EntityState) -> Optional[str]:
        names = [e.name or ""]
        c = D.campaign_of(self.facts, e.ref.campaign_id)
        if c is not None and c is not e:
            names.append(c.name or "")
        if e.ref.adgroup_id and e.ref.kind != M.EntityKind.ADGROUP:
            ag = D.adgroup_of(self.facts, e.ref.campaign_id, e.ref.adgroup_id)
            if ag is not None:
                names.append(ag.name or "")
        if any(M.HOLD_TOKEN in n.lower() for n in names):
            return f"tên chứa {M.HOLD_TOKEN}"
        for h in self.hold:
            if key == h or key.startswith(h + "/"):
                return "nằm trong control.hold"
        return None

    def human_freeze(self, key: str, fld: str) -> Optional[str]:
        for h in self.human:
            if h["entity_key"] != key:
                continue
            age = (self.now - h["ts"]).total_seconds() / 86400
            if str(h["field"]) == fld and age < self.h_same:
                return f"người vừa sửa {fld} {fnum(age, 0)} ngày trước (đóng băng {self.h_same} ngày)"
            if age < self.h_other:
                return f"người vừa sửa thực thể {fnum(age, 0)} ngày trước (đóng băng {self.h_other} ngày)"
        return None

    def up_block(self, market: Optional[str]) -> Optional[str]:
        if not self.facts.integrity_ok:
            return "cổng toàn vẹn dữ liệu chưa đạt (chỉ được giảm)"
        if self.alloc is not None and self.alloc.regime == M.Regime.CUT:
            return "chế độ tháng CUT (chỉ được giảm)"
        qs = D.quality_state(self.quality, market)
        if qs != M.QualityState.GREEN:
            return f"chất lượng thị trường {market} là {qs.value} (không tăng)"
        if market in self.seasonal:
            return f"thị trường {market} đang trong mốc mùa vụ (không tăng)"
        return None

    def cooldown(self, key: str, fld: str) -> Optional[str]:
        cd = self.p("cooldown_days", {}) or {}
        days = int(cd.get(fld, 7))
        if D.executed_on(self.ls, key, fld, self.now - timedelta(days=days)):
            return f"cooldown {days} ngày trường {fld}"
        ar = int(cd.get("after_rollback", 14))
        for a in D.executed_on(self.ls, key, fld, self.now - timedelta(days=ar)):
            if str(D._val(a.get("rule_id"))) in {r.value for r in M.ROLLBACK_RULES}:
                return f"vừa hoàn trong {ar} ngày"
        return None

    def watching(self, key: str) -> Optional[str]:
        live_states = {M.ActionState.EXECUTED.value, M.ActionState.ALREADY_APPLIED.value}
        for a in D.executed_actions(self.ls):
            if D.action_entity_key(a) != key or str(D._val(a.get("state"))) not in live_states:
                continue
            t = D.exec_time(a)
            win = int(a.get("eval_after_days") or self.p("watch.window_days", 14))
            if t is not None and self.now < t + timedelta(days=win):
                return f"đang trong cửa sổ theo dõi của {a.get('action_id', '?')} ({win} ngày)"
        return None

    def oscillation(self, key: str, fld: str, direction: M.Direction, after: Any) -> Optional[str]:
        osc = self.p("rules.oscillation", {}) or {}
        nr = int(osc.get("no_reverse_days", 7))
        for a in D.executed_on(self.ls, key, fld, self.now - timedelta(days=nr)):
            d = str(D._val(a.get("direction")) or "")
            if d and d != direction.value and d != NONE.value and direction != NONE:
                return f"đổi ngược chiều trường {fld} trong {nr} ngày"
        if fld == M.Field.BID.value:
            mx = int(osc.get("max_bid_changes_14d", 2))
            if len(D.executed_on(self.ls, key, fld, self.now - timedelta(days=14))) >= mx:
                return f"đã đổi bid {mx} lần trong 14 ngày"
        if isinstance(after, (int, float)) and not isinstance(after, bool):
            days = int(osc.get("avoid_reverted_level_days", 28))
            levels = list((self.memory.reverted_levels or {}).get(f"{key}|{fld}", []))
            for a in D.executed_on(self.ls, key, fld, self.now - timedelta(days=days)):
                if str(D._val(a.get("rule_id"))) in {r.value for r in M.ROLLBACK_RULES}:
                    if isinstance(a.get("before"), (int, float)):
                        levels.append(float(a["before"]))
            if any(abs(float(after) - float(lv)) < 0.005 for lv in levels):
                return f"mức {fnum(after)} từng bị hoàn trong {days} ngày"
        return None

    # ---------------------------------------------------------------- dựng action
    def mk(self, rule: M.RuleId, ref: M.EntityRef, fld: M.Field, before: Any, after: Any, direction: M.Direction,
           cell: Optional[str], reason: str, evidence: dict, expectation: dict, rollback: dict,
           eval_days: Optional[int] = None, delta: float = 0.0, parent: Optional[str] = None) -> M.Action:
        step = None
        if fld in M.MONEY_FIELDS and isinstance(before, (int, float)) and before and isinstance(after, (int, float)):
            step = round(after / before - 1, 6)
        return M.Action(action_id="", product=self.b.product, rule_id=rule, entity=ref, field=fld, op=M.Op.SET,
                        before=before, after=after, direction=direction, cell=cell, step_pct=step, reason_vi=reason,
                        evidence={k: (round(v, 4) if isinstance(v, float) and not math.isinf(v) else v)
                                  for k, v in evidence.items()},
                        expectation=expectation, eval_after_days=int(eval_days or self.p("watch.window_days", 14)),
                        rollback_rule=rollback, month_spend_delta=round(float(delta), 2), parent_action_id=parent)

    def accept(self, a: M.Action, market: Optional[str]) -> bool:
        """R0 trên ứng viên. Trả True = thực thể dừng xét (đã nhận hoặc bị đóng băng); False = xét luật kế tiếp."""
        key, fld = a.entity.key(), a.field.value
        why = self.unclassified(a)
        if why:
            self.skip(key, R.R0_FREEZE, why)
            return True
        if a.direction == UP:
            why = self.up_block(market)
            if why:
                self.skip(key, a.rule_id, why)
                return False
        cv = self.core_violations(a)
        if cv:
            self.core_skip(key, a.rule_id, f"{a.rule_id.value}: không làm — " + "; ".join(cv))
            return False
        why = self.human_freeze(key, fld)
        if not why and a.rule_id not in SAFETY_RULES:
            why = self.cooldown(key, fld) or self.watching(key) or self.oscillation(key, fld, a.direction, a.after)
        if why:
            self.skip(key, R.R0_FREEZE, f"{a.rule_id.value}: {why}")
            return True
        a.action_id = f"PENDING-{self.n}"
        self.n += 1
        self.actions.append(a)
        self.used.add(key)
        return True

    # ---------------------------------------------------------------- đặc tính cốt lõi (pcore)
    @property
    def core(self) -> Any:
        return PCX.core_of(self.b)

    def core_violations(self, a: M.Action, extra_prior: Optional[list] = None) -> list[str]:
        """Câu vi phạm độ phủ cốt lõi của lệnh gỡ `a` (rỗng = được / không có core — guard G31 lo fail-closed).
        Lệnh gỡ đã nhận trước trong kế hoạch (self.actions + extra_prior) được tính trước."""
        if self.core is None or a.rule_id in PCX.HUMAN_RULES:
            return []
        prior = list(self.actions) + list(extra_prior or [])
        return [PCX.violation_text(v) for v in PCX.violations(self.core, self.facts, a, prior)]

    def core_skip(self, key: str, rule: M.RuleId, why: str, *, manual: str = "") -> None:
        """Dòng "cân nhắc nhưng không làm" vì đặc tính cốt lõi (core=True để báo cáo gom vào mục Keyword cốt lõi);
        `manual` = việc người nên làm (đề xuất MANUAL)."""
        self.skipped.append({"entity_key": key, "rule_id": rule.value, "reason_vi": why, "core": True,
                             "manual": manual})

    # ---------------------------------------------------------------- R2 — Q_REVERT
    def _q_week(self, mkt: str) -> tuple[Optional[str], datetime]:
        """(mã tuần ĐỎ, mốc neo cửa sổ) — mốc = lúc chấm tuần (không trễ hơn bây giờ); thiếu → bây giờ."""
        q = self.quality.get(mkt) if isinstance(self.quality, dict) else None
        q = q if isinstance(q, dict) else {}
        anchor = self.now
        try:
            t = datetime.fromisoformat(str(q.get("assessed_at")))
            anchor = min(self.now, t if t.tzinfo else t.replace(tzinfo=timezone.utc))
        except (TypeError, ValueError):
            pass
        wk = q.get("week")
        return (str(wk) if wk else None), anchor

    def _q_issued(self) -> set[tuple[str, str]]:
        out: set[tuple[str, str]] = set()
        for a in (getattr(self.ls, "actions", None) or {}).values():
            if str(D._val(a.get("rule_id"))) != R.Q_REVERT.value:
                continue
            if str(D._val(a.get("state"))) not in Q_REVERT_ISSUED_STATES:
                continue
            ev = a.get("evidence") or {}
            if ev.get("quality_week") and ev.get("market"):
                out.add((str(ev["quality_week"]), str(ev["market"])))
        return out

    def quality_reverts(self) -> None:
        red = {m for m in self.quality if D.quality_state(self.quality, m) == M.QualityState.RED}
        if not red or not self.rule_on(R.R2_QUALITY):
            return
        days = int(self.p("quality.red_reverts_ups_days", 7))
        issued = self._q_issued()
        weeks: dict[str, Optional[str]] = {}
        since: dict[str, datetime] = {}
        for m in sorted(red):
            wk, anchor = self._q_week(m)
            q = self.quality.get(m) if isinstance(self.quality, dict) else None
            att = (((q or {}).get("detail") or {}).get("attribution") or {}) if isinstance(q, dict) else {}
            if att.get("verdict") == "NGOAI_ASA":
                self.skip(f"market:{m}", R.Q_REVERT, f"R1 tuần {wk or '?'} ở {m} tụt nhưng không quy được cho traffic "
                                                     f"ASA ({str(att.get('reason') or '')[:160]}) — chặn tăng, không hoàn")
                continue
            if wk and (wk, m) in issued:
                self.skip(f"market:{m}", R.Q_REVERT, f"tuần {wk} ĐỎ ở {m} đã phát lệnh hoàn — không phát lại mỗi ngày")
                continue
            weeks[m], since[m] = wk, anchor - timedelta(days=days)
        red = set(weeks)
        if not red:
            return
        rb = {r.value for r in M.ROLLBACK_RULES}
        groups: dict[str, list[dict]] = {}
        for a in D.executed_actions(self.ls):
            t = D.exec_time(a)
            if t is None or str(D._val(a.get("direction"))) != UP.value:
                continue
            if str(D._val(a.get("rule_id"))) in rb or a.get("rolled_back_by") \
                    or str(D._val(a.get("state"))) == M.ActionState.ROLLED_BACK.value:
                continue
            mkt = D.cell_market(a.get("cell"))
            if mkt is None:
                e = (self.facts.entities or {}).get(D.action_entity_key(a) or "")
                mkt = D.entity_market_ctype(self.facts, e)[0] if e else None
            if mkt in red and t >= since[mkt]:
                groups.setdefault(D.action_entity_key(a) or "", []).append(a)
        for key in sorted(groups):
            ups = sorted(groups[key], key=lambda a: D.exec_time(a))
            first = ups[0]
            fld = str(D._val(first.get("field")))
            same = [a for a in ups if str(D._val(a.get("field"))) == fld]
            last = same[-1]
            ent = first.get("entity") or {}
            try:
                kind = M.EntityKind(D._val(ent.get("kind")))
            except ValueError:
                continue
            mkt = D.cell_market(first.get("cell"))
            ids = [a.get("action_id") for a in same]
            if str(D._val(first.get("op"))) == M.Op.CREATE.value:
                cid = first.get("created_id")
                if not cid:
                    self.skip(key, R.Q_REVERT, "lần tạo chưa có created_id — không hoàn được tự động")
                    continue
                if kind == M.EntityKind.CAMPAIGN:
                    ref = M.EntityRef(kind, str(cid))
                elif kind == M.EntityKind.ADGROUP:
                    ref = M.EntityRef(kind, str(ent.get("campaign_id")), str(cid))
                else:
                    ref = M.EntityRef(kind, str(ent.get("campaign_id")), ent.get("adgroup_id"), str(cid),
                                      ent.get("text"), ent.get("match_type"))
                fobj, before, after = M.Field.STATUS, "ENABLED", "PAUSED"
            else:
                ref = M.EntityRef(kind, str(ent.get("campaign_id")), ent.get("adgroup_id"), ent.get("keyword_id"),
                                  ent.get("text"), ent.get("match_type"))
                try:
                    fobj = M.Field(fld)
                except ValueError:
                    continue
                before, after = last.get("after"), first.get("before")
                if after is None:
                    continue
            if ref.key() in self.used:
                continue
            reason = (f"Chất lượng thị trường {mkt} ĐỎ → hoàn {len(same)} lần tăng trong {days} ngày "
                      f"({', '.join(str(i) for i in ids)}): {fobj.value} {self._fmtv(before)} → {self._fmtv(after)}")
            act = self.mk(R.Q_REVERT, ref, fobj, before, after, DOWN, first.get("cell"), reason,
                          {"market": mkt, "quality": M.QualityState.RED.value, "reverted_ids": ids,
                           "quality_week": weeks.get(mkt)},
                          {"metric": "spend", "direction": "down"}, {"type": "none"},
                          eval_days=int(self.p("watch.window_days", 14)),
                          delta=-sum(max(0.0, float(a.get("month_spend_delta") or 0)) for a in same),
                          parent=last.get("action_id"))
            self.accept(act, mkt)

    @staticmethod
    def _fmtv(x: Any) -> str:
        return fnum(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else str(x)

    # ---------------------------------------------------------------- từ khoá
    def keywords(self) -> None:
        sx = float(self.p("rules.R1_brake.spend_x_kpi_cell", 2.0))
        min_taps = float(self.p("rules.R1_brake.min_taps", 10))
        for key, e in D.entities_of(self.facts, M.EntityKind.KEYWORD):
            if key in self.used or not D.is_enabled(e) or e.bid is None:
                continue
            camp = D.campaign_of(self.facts, e.ref.campaign_id)
            ag = D.adgroup_of(self.facts, e.ref.campaign_id, e.ref.adgroup_id)
            if not D.is_enabled(camp) or (ag is not None and not D.is_enabled(ag)):
                continue
            why = self.hard_freeze(key, e)
            if why:
                self.skip(key, R.R0_FREEZE, why)
                continue
            mkt, ct = D.entity_market_ctype(self.facts, e)
            cell = D.cell_key(mkt, ct)
            if ct == M.CampaignType.UNKNOWN.value:
                self.skip(key, R.R0_FREEZE, UNCLASSIFIED_VI)
                continue
            k = self.kpi_cell(cell)
            s7, s14, s28 = (self.v.stat("keyword", key, d) for d in (7, 14, 28))
            ctx = dict(key=key, e=e, mkt=mkt, cell=cell, k=k, s7=s7, s14=s14, s28=s28, sx=sx, min_taps=min_taps)
            frozen = self.test_frozen(e)
            if frozen:
                self.skip(key, R.R0_FREEZE, "từ khoá thuộc test đang chạy — R3–R6 không đụng (SPEC v3 §D.5); chỉ phanh")
            for rule, fn in ((R.R1_BRAKE, self.kw_r1), (R.R3_REPAIR, self.kw_r3), (R.R1_BRAKE, self.kw_core_escalate),
                             (R.R4_HEADROOM, self.kw_r4), (R.R5_SCALE, self.kw_r5), (R.R6_SQUEEZE, self.kw_r6)):
                if not self.rule_on(rule) or (frozen and rule != R.R1_BRAKE):
                    continue
                a = fn(**ctx)
                if a is not None and self.accept(a, mkt):
                    break

    def _bid_floor(self, key: str, e: Optional[M.EntityState] = None, mkt: Optional[str] = None) -> Optional[float]:
        """Sàn bid = max(sàn memory, sàn cốt lõi product_core); sàn cốt lõi đã kẹp ≤ trần cứng (bid ≤ x × KPI)."""
        fl = (self.memory.bid_floor or {}).get(key)
        mem = float(fl) if isinstance(fl, (int, float)) and fl > 0 else None
        if self.core is None or e is None:
            return mem
        cf = self.core_floor(key, e, mkt)
        vals = [v for v in (mem, cf.value if cf is not None else None) if v is not None and v > 0]
        return max(vals) if vals else None

    def core_floor(self, key: str, e: M.EntityState, mkt: Optional[str]) -> Any:
        if self.core is None:
            return None
        cap = self.hard["bid_x_kpi"] * D.kpi_market(self.b, mkt)
        return PCX.floor(self.core, self.facts, key, PCX.keyword_text(e), mkt, hard_cap=cap, view=self.v)

    def kw_r1(self, key, e, mkt, cell, k, s7, s14, s28, sx, min_taps) -> Optional[M.Action]:
        rest = self.cells14.get(cell, {}).get("installs", 0.0) - s14["installs"]
        if s14["installs"] > 0 or s14["spend"] < sx * k or s14["taps"] < min_taps or rest <= 0:
            return None
        reason = (f"Chi 14 ngày {fnum(s14['spend'])} USD = {fnum(s14['spend'] / k)} × KPI ô, {fint(s14['taps'])} tap, "
                  f"0 install (phần còn lại của ô có {fint(rest)} install) → tạm dừng từ khoá")
        pause = self.mk(R.R1_BRAKE, e.ref, M.Field.STATUS, e.status or "ENABLED", "PAUSED", DOWN, cell, reason,
                        {"spend14": s14["spend"], "taps14": s14["taps"], "installs14": 0, "kpi_cell": k,
                         "cell_rest_installs14": rest},
                        {"metric": "spend", "direction": "down", "target": 0.0},
                        {"type": "reenable_after_days", "days": int(self.p("structure.reenable_after_days", 14)),
                         "revert_to": "ENABLED"},
                        delta=-(s7["spend"] / 7.0) * self.days_rem)
        cv = self.core_violations(pause)
        if not cv:
            return pause
        # Keyword cốt lõi giữ độ phủ duy nhất (rep_38 §4.2): KHÔNG dừng — hạ bid về sàn (bước ≤ trần bước giảm).
        fl = self._bid_floor(key, e, mkt)
        target = down_to(e.bid, -self.down_cap_bid, self.down_cap_bid)
        after = max(target, round_up(fl)) if fl is not None else target
        if after >= e.bid:
            self.core_skip(key, R.R1_BRAKE, f"R1_BRAKE: keyword cốt lõi '{PCX.keyword_text(e)}' ({'; '.join(cv)}) — "
                                            f"không dừng; bid {fnum(e.bid)} USD đã ở sàn {fnum(fl)} USD")
            return None
        reason = (f"Chi 14 ngày {fnum(s14['spend'])} USD = {fnum(s14['spend'] / k)} × KPI ô, {fint(s14['taps'])} tap, "
                  f"0 install; keyword cốt lõi giữ độ phủ duy nhất ở {mkt} → không dừng, hạ bid về sàn "
                  f"({fnum(e.bid)} → {fnum(after)} USD)")
        return self.mk(R.R1_BRAKE, e.ref, M.Field.BID, e.bid, after, DOWN, cell, reason,
                       {"spend14": s14["spend"], "taps14": s14["taps"], "installs14": 0, "kpi_cell": k,
                        "cell_rest_installs14": rest, "core_floor": fl, "core_keep": True},
                       {"metric": "spend", "direction": "down"},
                       {"type": "installs_return", "metric": "installs", "op": "gt", "value": 0, "revert_to": e.bid},
                       delta=(s7["spend"] / 7.0) * self.days_rem * self.eps(cell) * (after / e.bid - 1))

    def kw_core_escalate(self, key, e, mkt, cell, k, s7, s14, s28, **_) -> Optional[M.Action]:
        """Phanh của keyword CỐT LÕI tốn quá mức (product_core max_spend_share_cell / escalate_cpi_x_kpi, rep_38): G31
        cấm dừng nó, R1/R3 có thể không vào (1–9 install, hoặc 0 install mà chưa đủ tap) → máy đưa bid VỀ SÀN (mỗi lượt
        ≤ trần bước giảm), KHÔNG dừng; cảnh báo CORE_ESCALATE đi qua pcore.alerts. Bid đã ở sàn → ghi chú, không lệnh."""
        core = self.core
        txt = PCX.keyword_text(e)
        if core is None or e.bid is None or not txt or not core.match(txt, mkt):
            return None
        # SPEC v3 §C.3: keyword trong camp ADVANTAGE → mẫu số tỉ trọng = chi non-brand 14 ngày của CẢ thị trường (ô
        # ADVANTAGE chỉ còn keyword lợi thế nên keyword đầu bảng gần như luôn > max_spend_share_cell của ô)
        adv = D.cell_ctype(cell) == M.CampaignType.ADVANTAGE.value
        cs = self.market_nonbrand_spend14(mkt) if adv else self.cells14.get(cell, {}).get("spend", 0.0)
        share = s14["spend"] / cs if cs > 0 else None
        cpi28 = s28["spend"] / s28["installs"] if s28["installs"] > 0 else None
        flags = core.escalation(txt, mkt, cpi=cpi28, kpi=k, spend_share_cell=share, spend=s28["spend"],
                                installs=s28["installs"])
        if not flags:
            return None
        fl = self._bid_floor(key, e, mkt)
        target = down_to(e.bid, -self.down_cap_bid, self.down_cap_bid)
        after = max(target, round_up(fl)) if fl is not None else target
        parts = []
        if "CORE_SPEND_SHARE" in flags:
            parts.append(f"chiếm {fpct(share)}% " + ("chi non-brand 14 ngày của thị trường" if adv else "chi ô 14 ngày"))
        if "CORE_CPI_ESCALATE" in flags:
            parts.append(f"CPI 28 ngày {fnum(cpi28)} USD = {fnum(cpi28 / k)} × KPI ô" if cpi28 is not None
                         else f"chi 28 ngày {fnum(s28['spend'])} USD, 0 install")
        what = ", ".join(parts)
        if after >= e.bid:
            self.core_skip(key, R.R1_BRAKE, f"keyword cốt lõi '{txt}' tốn quá mức ({what}) — bid {fnum(e.bid)} USD "
                                             f"đã ở sàn {fnum(fl)} USD; không dừng (đặc tính cốt lõi)")
            return None
        reason = (f"Keyword cốt lõi '{txt}' tốn quá mức ({what}) → không dừng (đặc tính cốt lõi), đưa bid về sàn "
                  f"({fnum(e.bid)} → {fnum(after)} USD)")
        return self.mk(R.R1_BRAKE, e.ref, M.Field.BID, e.bid, after, DOWN, cell, reason,
                       {"core_escalate": flags, "cpi28": cpi28, "spend28": s28["spend"], "installs28": s28["installs"],
                        "share_of_cell_spend": share, "share_basis": "market_nonbrand" if adv else "cell",
                        "kpi_cell": k, "core_floor": fl, "core_keep": True},
                       {"metric": "spend", "direction": "down"},
                       {"type": "installs_drop", "metric": "installs", "op": "drop_pct_gt", "value": 0.30,
                        "revert_to": e.bid},
                       delta=(s7["spend"] / 7.0) * self.days_rem * self.eps(cell) * (after / e.bid - 1))

    def kw_r3(self, key, e, mkt, cell, k, s7, s14, s28, **_) -> Optional[M.Action]:
        c = self.p("rules.R3_repair", {}) or {}
        if s14["installs"] < float(c.get("min_installs", 10)) or s14["installs"] <= 0:
            return None
        cpi, lo, hi = D.cpi_ci(s14["spend"], s14["installs"])
        thr = 1.0 if self.cpi_over else float(c.get("cpi_x_kpi_cell", 1.2))
        if cpi is None or cpi <= thr * k:
            return None
        step = float(c.get("hard_step", -0.15)) if cpi > float(c.get("hard_cpi_x_kpi_cell", 1.5)) * k \
            else float(c.get("step", -0.10))
        after = down_to(e.bid, step, self.down_cap_bid)
        fl = self._bid_floor(key, e, mkt)
        if fl is not None:
            after = max(after, round_up(fl))
        if after >= e.bid:
            return None
        cs = self.cells14.get(cell, {}).get("spend", 0.0)
        share_cell = s14["spend"] / cs if cs > 0 else None
        cause = cpi_cause(s14, self.v.stat("keyword", key, 14, 14))
        tight = self.cpi_over and cpi <= float(c.get("cpi_x_kpi_cell", 1.2)) * k
        reason = (f"CPI 14 ngày {fnum(cpi)} USD = {fnum(cpi / k)} × KPI ô, {fint(s14['installs'])} install, "
                  f"chi {fnum(s14['spend'])} USD" + (f"; từ khoá chiếm {fpct(share_cell)}% chi ô" if share_cell else "")
                  + (" (CPI tháng > KPI: ngưỡng sửa siết về 1,0 × KPI ô)" if tight else "")
                  + f" → hạ bid {_disp(step, after / e.bid - 1)}% ({fnum(e.bid)} → {fnum(after)} USD)"
                  + cause_text(cause))
        return self.mk(R.R3_REPAIR, e.ref, M.Field.BID, e.bid, after, DOWN, cell, reason,
                       {"cpi14": cpi, "cpi14_lo80": lo, "cpi14_hi80": hi, "installs14": s14["installs"],
                        "spend14": s14["spend"], "kpi_cell": k, "ratio": cpi / k, "share_of_cell_spend": share_cell,
                        "threshold_x_kpi_cell": thr, "cause": cause},
                       {"metric": "cpi", "direction": "down", "target": k, "from": cpi},
                       {"type": "installs_drop", "metric": "installs", "op": "drop_pct_gt", "value": 0.30,
                        "unless_cpi_below": cpi, "revert_to": e.bid},
                       delta=(s7["spend"] / 7.0) * self.days_rem * self.eps(cell) * (after / e.bid - 1))

    def kw_r4(self, key, e, mkt, cell, k, s7, s14, s28, **_) -> Optional[M.Action]:
        c = self.p("rules.R4_headroom", {}) or {}
        sh = self.v.share(mkt, e.ref.text or e.name)
        if sh is None or s28["taps"] <= 0:
            return None
        cpt = s28["spend"] / s28["taps"]
        ratio = e.bid / cpt if cpt > 0 else 0.0
        if ratio < float(c.get("min_bid_over_cpt", 2.5)):
            return None
        tier = None
        for thr, st in sorted(((float(t[0]), float(t[1])) for t in (c.get("tiers") or [])), reverse=True):
            if sh >= thr:
                tier = (thr, st)
                break
        if tier is None:
            return None
        floor = round_up(float(c.get("floor_x_cpt", 1.3)) * cpt)
        after = max(down_to(e.bid, tier[1], self.down_cap_bid), floor)
        fl = self._bid_floor(key, e, mkt)
        if fl is not None:
            after = max(after, round_up(fl))
        if after >= e.bid:
            return None
        reason = (f"Share hiển thị {fpct(sh)}% ≥ {fpct(tier[0])}%, bid/CPT 28 ngày = {fnum(ratio)} (bid {fnum(e.bid)} USD, "
                  f"CPT {fnum(cpt)} USD) → hạ bid {fpct(after / e.bid - 1)}% ({fnum(e.bid)} → {fnum(after)} USD), "
                  f"sàn {fnum(floor)} USD")
        return self.mk(R.R4_HEADROOM, e.ref, M.Field.BID, e.bid, after, DOWN, cell, reason,
                       {"share": sh, "cpt28": cpt, "bid_over_cpt": ratio, "tier": tier[0], "floor": floor,
                        "installs14": s14["installs"], "spend14": s14["spend"]},
                       {"metric": "cpt", "direction": "down", "share_min": max(0.0, sh - 0.10)},
                       {"type": "share_drop", "metric": "share", "op": "drop_gt", "value": 0.10, "revert_to": e.bid},
                       delta=(s7["spend"] / 7.0) * self.days_rem * self.eps(cell) * (after / e.bid - 1))

    def kw_r5(self, key, e, mkt, cell, k, s7, s14, s28, **_) -> Optional[M.Action]:
        c = self.p("rules.R5_scale", {}) or {}
        if self.alloc is not None and self.alloc.regime != M.Regime.SCALE:
            return None
        sh = self.v.share(mkt, e.ref.text or e.name)
        if sh is None or sh >= float(c.get("share_max", 0.5)) or s7["installs"] <= 0 or s14["installs"] <= 0:
            return None
        cpi7 = s7["spend"] / s7["installs"]
        cpi14, lo, hi = D.cpi_ci(s14["spend"], s14["installs"])
        if cpi7 > float(c.get("cpi7_x_kpi_cell", 0.85)) * k or hi > k:
            return None
        ipt = install_per_tap(s14)
        if ipt is not None and ipt > 1.0:
            # install > tap: cột install gồm tải lại / view-through ⇒ CPI thấp giả (vd CPI = 10% bid CPT). Không tăng
            # bid vì "CPI còn dư" — bid CPT là giá trả mỗi TAP (đấu giá giá-thứ-hai, avgCPT ≤ bid), không so với CPI.
            self.skip(key, R.R5_SCALE, f"install/tap 14 ngày = {fnum(ipt)} > 1 (install gồm tải lại/view-through): "
                                       f"CPI {fnum(cpi14)} USD không phản ánh tải mới — không dùng để tăng bid")
            return None
        cap = min(k, self.hard["bid_x_kpi"] * D.kpi_market(self.b, mkt))
        after = round_down(min(e.bid * (1 + float(c.get("bid_step", 0.10))), cap))
        if after <= e.bid:
            self.skip(key, R.R5_SCALE, f"đủ điều kiện tăng (share {fpct(sh)}%, CPI 7 ngày {fnum(cpi7)} USD) nhưng bid "
                                       f"{fnum(e.bid)} USD đã ≥ trần {fnum(cap)} USD (KPI ô, ≤ 1,0 × KPI) — giữ nguyên")
            return None
        x = after / e.bid - 1
        delta = (s7["spend"] / 7.0) * self.days_rem * self.eps(cell) * x
        reason = (f"Share hiển thị {fpct(sh)}%, CPI 7 ngày {fnum(cpi7)} USD = {fnum(cpi7 / k)} × KPI ô, CPI 14 ngày "
                  f"cận trên {fnum(hi)} USD ≤ KPI ô {fnum(k)} USD → tăng bid {_disp(float(c.get('bid_step', 0.10)), x)}% ({fnum(e.bid)} → {fnum(after)} USD),"
                  f" Δ chi tháng ước {fnum(delta)} USD")
        return self.mk(R.R5_SCALE, e.ref, M.Field.BID, e.bid, after, UP, cell, reason,
                       {"share": sh, "cpi7": cpi7, "cpi14": cpi14, "cpi14_hi80": hi, "installs7": s7["installs"],
                        "installs14": s14["installs"], "spend7": s7["spend"], "kpi_cell": k, "elasticity": self.eps(cell)},
                       {"metric": "installs", "direction": "up", "marginal_cpi_max": k},
                       {"type": "marginal_cpi", "full_revert_x_kpi": float(c.get("revert_full_marginal_x_kpi", 1.2)),
                        "half_revert_x_kpi": float(c.get("revert_half_marginal_x_kpi", 1.0)), "kpi_cell": k,
                        "revert_to": e.bid},
                       eval_days=int(c.get("post_check_days", 7)), delta=delta)

    def kw_r6(self, key, e, mkt, cell, k, s7, s14, s28, **_) -> Optional[M.Action]:
        c = self.p("rules.R6_squeeze", {}) or {}
        if s14["installs"] < float(c.get("min_installs_14d", 30)):
            return None
        cpi = s14["spend"] / s14["installs"]
        if not (float(c.get("band_low_x_kpi_cell", 0.85)) * k < cpi <= k):
            return None
        every = int(c.get("every_days", 14))
        for a in D.executed_on(self.ls, key, M.Field.BID.value, self.now - timedelta(days=every)):
            if str(D._val(a.get("rule_id"))) == R.R6_SQUEEZE.value:
                return None
        after = down_to(e.bid, float(c.get("step", -0.05)), self.down_cap_bid)
        fl = self._bid_floor(key, e, mkt)
        if (fl is not None and after < fl) or after >= e.bid:
            return None
        reason = (f"{fint(s14['installs'])} install 14 ngày, CPI {fnum(cpi)} USD = {fnum(cpi / k)} × KPI ô → ép bid "
                  f"{_disp(float(c.get('step', -0.05)), after / e.bid - 1)}% ({fnum(e.bid)} → {fnum(after)} USD)")
        return self.mk(R.R6_SQUEEZE, e.ref, M.Field.BID, e.bid, after, DOWN, cell, reason,
                       {"cpi14": cpi, "installs14": s14["installs"], "spend14": s14["spend"], "kpi_cell": k},
                       {"metric": "cpi", "direction": "down", "installs_drop_max": abs(float(c.get("step", -0.05))) *
                        self.eps(cell)},
                       {"type": "installs_drop", "metric": "installs", "op": "drop_pct_gt",
                        "value": max(0.10, 2 * abs(float(c.get("step", -0.05))) * self.eps(cell)), "revert_to": e.bid},
                       delta=(s7["spend"] / 7.0) * self.days_rem * self.eps(cell) * (after / e.bid - 1))

    # ---------------------------------------------------------------- ad group — R3 CPA goal
    def adgroups(self) -> None:
        c = self.p("rules.R3_repair", {}) or {}
        for key, ag in D.entities_of(self.facts, M.EntityKind.ADGROUP):
            if key in self.used or not D.is_enabled(ag) or not ag.cpa_goal or not self.rule_on(R.R3_REPAIR):
                continue
            if not D.is_enabled(D.campaign_of(self.facts, ag.ref.campaign_id)):
                continue
            why = self.hard_freeze(key, ag)
            if why:
                self.skip(key, R.R0_FREEZE, why)
                continue
            if self.test_frozen(ag):
                self.skip(key, R.R0_FREEZE, "ad group thuộc test đang chạy — R3 CPA goal không đụng (SPEC v3 §D.5)")
                continue
            mkt, ct = D.entity_market_ctype(self.facts, ag)
            cell = D.cell_key(mkt, ct)
            if ct == M.CampaignType.UNKNOWN.value:
                # trước 11/11 R3 CPA goal vẫn tính trên KPI thị trường (lùi từ KPI ô không có) rồi bị G15 chặn
                # "thiếu KPI ô" — lý do sai, và lệnh phanh khác (R1) lọt hết guard
                self.skip(key, R.R0_FREEZE, UNCLASSIFIED_VI)
                continue
            k = self.kpi_cell(cell)
            s7, s14 = self.v.stat("adgroup", key, 7), self.v.stat("adgroup", key, 14)
            if s14["installs"] < float(c.get("min_installs", 10)) or s14["installs"] <= 0:
                continue
            cpi = s14["spend"] / s14["installs"]
            if cpi <= (1.0 if self.cpi_over else float(c.get("cpi_x_kpi_cell", 1.2))) * k:
                continue
            step = float(c.get("hard_step", -0.15)) if cpi > float(c.get("hard_cpi_x_kpi_cell", 1.5)) * k \
                else float(c.get("step", -0.10))
            after = down_to(ag.cpa_goal, step, self.down_cap_cpa)
            if after >= ag.cpa_goal:
                continue
            reason = (f"CPI 14 ngày ad group {fnum(cpi)} USD = {fnum(cpi / k)} × KPI ô, {fint(s14['installs'])} install, "
                      f"chi {fnum(s14['spend'])} USD → hạ CPA goal {_disp(step, after / ag.cpa_goal - 1)}% "
                      f"({fnum(ag.cpa_goal)} → {fnum(after)} USD)")
            a = self.mk(R.R3_REPAIR, ag.ref, M.Field.CPA_GOAL, ag.cpa_goal, after, DOWN, cell, reason,
                        {"cpi14": cpi, "installs14": s14["installs"], "spend14": s14["spend"], "kpi_cell": k},
                        {"metric": "cpi", "direction": "down", "target": k, "from": cpi},
                        {"type": "installs_drop", "metric": "installs", "op": "drop_pct_gt", "value": 0.30,
                         "unless_cpi_below": cpi, "revert_to": ag.cpa_goal},
                        delta=(s7["spend"] / 7.0) * self.days_rem * (after / ag.cpa_goal - 1))
            self.accept(a, mkt)

    # ---------------------------------------------------------------- camp — R1 / R5 ngân sách / R7
    def r7_targets(self) -> dict[str, dict]:
        a = self.alloc
        if a is None or a.budget_month <= 0 or not self.rule_on(R.R7_PACING):
            return {}
        allowed = a.allowed_ceiling_pct
        buf = float(self.p("budget.cpi_buffer_x_kpi", 0.95))
        if a.cpi_mtd is not None and a.cpi_mtd > buf * a.kpi_target:
            allowed = min(allowed, 1.0)
        excess = a.projection_month - allowed * a.budget_month
        force = a.cpi_mtd is not None and a.cpi_mtd > a.kpi_target
        if excess <= 0 and not force:
            return {}
        cut = float(self.p("rules.R7_pacing.cut_step", -0.20))
        by_cell: dict[str, list[tuple[str, M.EntityState, float]]] = {}
        for key, c in D.entities_of(self.facts, M.EntityKind.CAMPAIGN):
            if not D.is_enabled(c) or not c.daily_budget or self.hard_freeze(key, c):
                continue
            mkt, ct = D.entity_market_ctype(self.facts, c)
            if ct == M.CampaignType.UNKNOWN.value or D.cell_key(mkt, ct) is None:
                continue                      # camp chưa phân loại: máy không đụng (như luật từ khoá)
            avg7 = self.v.stat("campaign", key, 7)["spend"] / 7.0
            by_cell.setdefault(D.cell_key(mkt, ct) or "", []).append((key, c, avg7))

        def marginal(cell: str) -> float:
            m = a.cell_marginal_cpi.get(cell)
            if isinstance(m, (int, float)):
                return float(m)
            s = self.cells14.get(cell, {})
            return s["spend"] / s["installs"] if s.get("installs") else math.inf

        remaining = excess
        out: dict[str, dict] = {}
        for cell in sorted(by_cell, key=lambda c: (-marginal(c), c)):
            for key, c, avg7 in sorted(by_cell[cell], key=lambda t: (-t[2], t[0])):
                bud = float(c.daily_budget)
                base = min(bud, avg7) if avg7 > 0 else bud
                new = round_down(base * (1 + cut))
                # bước so với NGÂN SÁCH ĐANG ĐẶT ≤ |cut_step| (guard G14 đo trên bud, không trên chi TB 7 ngày)
                floor_step = round_up(bud * (1 - min(self.hard["budget_step"], abs(cut))))
                new = max(new, floor_step)
                if new >= bud:
                    continue
                red = max(0.0, min(bud, avg7) - new) * self.days_rem
                if red <= 0.0:
                    # Camp không tiêu hết ngân sách: ngân sách mới (≥ trần bước) vẫn trên mức chi thật ⇒ cắt không giảm
                    # đồng nào. Đòn bẩy đúng là bid/CPA goal (R3 — siết khi CPI tháng > KPI), không phải ngân sách.
                    self.skip(key, R.R7_PACING, f"camp chi TB 7 ngày {fnum(avg7)} USD < ngân sách ngày {fnum(bud)} USD:"
                                                f" cắt về {fnum(new)} USD không giảm chi — để R3 hạ bid/CPA goal")
                    continue
                out[key] = {"new": new, "reduction": red, "cell": cell, "marginal": marginal(cell), "excess": excess,
                            "allowed": allowed, "force": force}
                remaining -= red
            if remaining <= 0:
                break
        return out

    def campaigns(self) -> None:
        r1 = self.p("rules.R1_brake", {}) or {}
        r5 = self.p("rules.R5_scale", {}) or {}
        r7 = self.r7_targets()
        budgets_by_cell: dict[str, float] = {}
        for key, c in D.entities_of(self.facts, M.EntityKind.CAMPAIGN):
            if D.is_enabled(c) and c.daily_budget:
                mkt, ct = D.entity_market_ctype(self.facts, c)
                cl = D.cell_key(mkt, ct) or ""
                budgets_by_cell[cl] = budgets_by_cell.get(cl, 0.0) + float(c.daily_budget)
        for key, c in D.entities_of(self.facts, M.EntityKind.CAMPAIGN):
            if key in self.used or not D.is_enabled(c) or not c.daily_budget:
                continue
            why = self.hard_freeze(key, c)
            if why:
                self.skip(key, R.R0_FREEZE, why)
                continue
            mkt, ct = D.entity_market_ctype(self.facts, c)
            cell = D.cell_key(mkt, ct)
            if ct == M.CampaignType.UNKNOWN.value:
                # không R1 phanh ngân sách / R5 / R7 — dòng lý do (+ cảnh báo nếu nguy hiểm) do unclassified_camps ghi
                if key not in self.unk_noted:
                    self.skip(key, R.R0_FREEZE, UNCLASSIFIED_VI)
                continue
            k = self.kpi_cell(cell)
            bud = float(c.daily_budget)
            s7, s14 = self.v.stat("campaign", key, 7), self.v.stat("campaign", key, 14)
            avg7 = s7["spend"] / 7.0
            cands: list[tuple[M.RuleId, Any]] = []
            # R1 — cả camp 0 install mà vẫn chi
            if self.rule_on(R.R1_BRAKE) and s14["installs"] <= 0 \
                    and s14["spend"] >= float(r1.get("spend_x_kpi_cell", 2.0)) * k:
                new = max(0.5 * avg7, float(r1.get("campaign_zero_install_budget_x_kpi", 5.0)) * k)
                new = max(round_down(new), round_up(bud * (1 - self.hard["budget_step"])))
                if new < bud:
                    reason = (f"Cả camp 0 install 14 ngày, chi {fnum(s14['spend'])} USD, chi TB 7 ngày {fnum(avg7)} USD "
                              f"→ ngân sách ngày {fnum(bud)} → {fnum(new)} USD")
                    cands.append((R.R1_BRAKE, self.mk(
                        R.R1_BRAKE, c.ref, M.Field.DAILY_BUDGET, bud, new, DOWN, cell, reason,
                        {"spend14": s14["spend"], "installs14": 0, "avg_spend7": avg7, "kpi_cell": k},
                        {"metric": "spend", "direction": "down"},
                        {"type": "installs_return", "metric": "installs", "op": "gt", "value": 0, "revert_to": bud},
                        delta=-max(0.0, min(bud, avg7) - new) * self.days_rem)))
            # R7 — nhịp chi (chạy TRƯỚC nhánh ngân sách R5 — SPEC v3 §B.4)
            if key in r7:
                t = r7[key]
                a = self.alloc
                head = (f"Dự phóng chi tháng {fnum(a.projection_month)} USD = {fpct(a.projection_pct)}% ngân sách, vượt "
                        f"mức đang được phép {fpct(t['allowed'])}%" if t["excess"] > 0 else
                        f"CPI bình quân tháng {fnum(a.cpi_mtd)} USD > KPI {fnum(a.kpi_target)} USD")
                mtxt = "—" if math.isinf(t["marginal"]) else fnum(t["marginal"])
                reason = (f"{head}; ô {t['cell']} có CPI biên cao nhất {mtxt} USD → cắt ngân sách ngày "
                          f"{fpct(t['new'] / bud - 1)}% ({fnum(bud)} → {fnum(t['new'])} USD)")
                cands.append((R.R7_PACING, self.mk(
                    R.R7_PACING, c.ref, M.Field.DAILY_BUDGET, bud, t["new"], DOWN, cell, reason,
                    {"projection_month": a.projection_month, "projection_pct": a.projection_pct,
                     "allowed_pct": t["allowed"], "excess": t["excess"], "cell_marginal_cpi": t["marginal"],
                     "avg_spend7": avg7, "cpi_mtd": a.cpi_mtd},
                    {"metric": "projection_pct", "direction": "down", "target": t["allowed"]},
                    {"type": "none"}, delta=-t["reduction"])))
            # R5 v3 — ngân sách theo luật chủ sở hữu (§B.4): giảm đối xứng R5_BUDGET_DOWN rồi tăng R5_SCALE (budget_ladder)
            if key not in r7:
                if self.test_frozen(c):
                    self.skip(key, R.R0_FREEZE, "camp thuộc test đang chạy — R5 ngân sách không đụng (SPEC v3 §D.5)")
                else:
                    cands.extend(self.budget_v3(key, c, mkt, ct, cell, k, bud, s7, s14, avg7, budgets_by_cell))
            for _rule, a in cands:
                ok = self.accept_budget(a, mkt) if a.evidence.get("budget_v3") else self.accept(a, mkt)
                if ok:
                    break

    # ---------------------------------------------------------------- SPEC v3 §B.4 — ngân sách camp (budget_ladder)
    def bl_cfg(self) -> dict:
        return budget_cfg(self.b)

    def camp_days(self, key: str) -> dict[date, tuple[float, float]]:
        """Ngày → (chi, install) của dòng cấp camp."""
        cache = self.__dict__.setdefault("_camp_days", {})
        if key in cache:
            return cache[key]
        df = self.v.daily
        out: dict[date, tuple[float, float]] = {}
        if not df.empty and {"entity_key", "_d", "spend", "installs"} <= set(df.columns):
            sub = df[df["entity_key"] == key]
            if "level" in sub.columns:
                sub = sub[sub["level"].astype(str).str.lower() == "campaign"]
            for d, g in sub.groupby("_d"):
                if d is None or (isinstance(d, float) and math.isnan(d)):
                    continue
                out[d] = (float(g["spend"].sum()), float(g["installs"].sum()))
        cache[key] = out
        return out

    def window(self, key: str, lo: date, hi: date) -> tuple[float, float, int]:
        """(Σ chi, Σ install, số ngày có dữ liệu) của camp trong [lo, hi]."""
        s = i = 0.0
        n = 0
        for d, (sp, ins) in self.camp_days(key).items():
            if lo <= d <= hi:
                s, i, n = s + sp, i + ins, n + 1
        return s, i, n

    def budget_events(self, key: str, cid: str) -> list[tuple[date, float, float, bool]]:
        return budget_history(self.facts, self.ls, key, cid, self.b.timezone)

    @staticmethod
    def budget_at(d: date, events: list, now_budget: float) -> float:
        return budget_at(d, events, now_budget)

    def budget_points(self, key: str, events: list, bud: float, lookback: int = 42) -> tuple[list, list]:
        """(điểm có dữ liệu tới as_of — điều kiện A; điểm tới hôm nay — mốc thang / luỹ kế 28 ngày)."""
        from autopilot_core import budget_ladder as BL
        days = self.camp_days(key)
        end = self.v.as_of
        data = [BL.DayPoint(d, days[d][0] if d in days else None, self.budget_at(d, events, bud),
                            days[d][1] if d in days else None)
                for d in (end - timedelta(days=i) for i in range(lookback - 1, -1, -1))]
        full = list(data)
        d = end + timedelta(days=1)
        while d <= self.today:
            full.append(BL.DayPoint(d, None, self.budget_at(d, events, bud), None))
            d += timedelta(days=1)
        return data, full

    def eff_cpa_goal(self, c: M.EntityState) -> Optional[float]:
        """CPA goal hiệu lực của camp = bình quân gia quyền theo chi 14 ngày của CPA goal các ad group đang chi có đặt
        CPA goal (§B.4). Không ad group nào → None (bỏ vế này)."""
        num = den = 0.0
        for key, ag in D.entities_of(self.facts, M.EntityKind.ADGROUP):
            if str(ag.ref.campaign_id) != str(c.ref.campaign_id) or not D.is_enabled(ag) or not ag.cpa_goal:
                continue
            sp = self.v.stat("adgroup", key, 14)["spend"]
            if sp > 0:
                num += sp * float(ag.cpa_goal)
                den += sp
        return num / den if den > 0 else None

    def brand_share14(self, c: M.EntityState, mkt: Optional[str]) -> Optional[float]:
        """Share hiển thị 14 ngày của camp Brand = bình quân theo hiển thị 14 ngày của share các keyword ENABLED (None =
        không có số share)."""
        vals: list[tuple[float, float]] = []
        for key, e in D.entities_of(self.facts, M.EntityKind.KEYWORD):
            if str(e.ref.campaign_id) != str(c.ref.campaign_id) or not D.is_enabled(e):
                continue
            sh = self.v.share(mkt, e.ref.text or e.name, 14)
            if sh is not None:
                vals.append((float(sh), max(0.0, self.v.stat("keyword", key, 14)["impressions"])))
        if not vals:
            return None
        tw = sum(w for _s, w in vals)
        return sum(s * w for s, w in vals) / tw if tw > 0 else sum(s for s, _w in vals) / len(vals)

    def camp_days_long(self, key: str) -> dict[date, tuple[float, float]]:
        """budget BUD-1: ngày → (chi, install) cấp camp trên chuỗi DÀI (facts.precedent_daily, ~365 + 14 ngày) — chỉ cho
        cổng tiền lệ. Facts không dựng chuỗi dài (fixture cũ) → lùi về camp_days (60 ngày)."""
        cache = self.__dict__.setdefault("_camp_days_long", {})
        if key in cache:
            return cache[key]
        df = getattr(self.facts, "precedent_daily", None)
        if df is None:
            cache[key] = self.camp_days(key)
            return cache[key]
        out: dict[date, tuple[float, float]] = {}
        if len(df) and {"entity_key", "date", "spend", "installs"} <= set(df.columns):
            sub = df[df["entity_key"] == key]
            for d, g in sub.groupby("date"):
                if d is None or (isinstance(d, float) and math.isnan(d)):
                    continue
                out[d] = (float(g["spend"].sum()), float(g["installs"].sum()))
        cache[key] = out
        return out

    def window_long(self, key: str, lo: date, hi: date) -> tuple[float, float, int]:
        s = i = 0.0
        n = 0
        for d, (sp, ins) in self.camp_days_long(key).items():
            if lo <= d <= hi:
                s, i, n = s + sp, i + ins, n + 1
        return s, i, n

    def precedent_budget_events(self, key: str, cid: str, events: list) -> list[tuple[date, float, float, bool]]:
        """budget BUD-1: lần đổi ngân sách cho cổng tiền lệ — change history DÀI (facts.precedent_changes) + sổ máy;
        không có bảng dài → dùng `events` (60 ngày)."""
        ch = getattr(self.facts, "precedent_changes", None)
        if ch is None:
            return events
        return budget_history(SimpleNamespace(changes=ch), self.ls, key, cid, self.b.timezone)

    def precedent_events(self, key: str, events: list) -> list[tuple[float, float]]:
        """(CPI trước, CPI biên) của các lần NGƯỜI tăng ngân sách trong 365 ngày (14 ngày trước / 14 ngày sau lần đổi;
        bước của bot theo sổ máy bị trừ). Đọc chuỗi DÀI (camp_days_long) — `events` nên là precedent_budget_events."""
        out: list[tuple[float, float]] = []
        from autopilot_core import budget_ladder as BL
        lim = self.today - timedelta(days=int(BUDGET_V3_FIXED["precedent_window_days"]))
        for d, o, n, bot in events:
            if bot or n <= o or d < lim or self.v.as_of < d + timedelta(days=14):
                continue
            sb, ib, nb = self.window_long(key, d - timedelta(days=14), d - timedelta(days=1))
            sa, ia, na = self.window_long(key, d + timedelta(days=1), d + timedelta(days=14))
            if nb < 10 or na < 10 or ib <= 0:
                continue
            m = BL.implied_mcpi(sb, ib, sa, ia)
            if m is not None:
                out.append((sb / ib, m))
        return out

    def step_response(self, key: str, ev: tuple) -> Optional[float]:
        """Phản ứng chi 3 ngày của một lần tăng: (chi TB 3 ngày sau − 3 ngày trước) ÷ (ngân sách sau − trước); chưa đủ
        3 ngày sau / thiếu số → None."""
        from autopilot_core import budget_ladder as BL
        d, o, n, _bot = ev
        w = int(BUDGET_V3_FIXED["response_window_days"])
        if self.v.as_of < d + timedelta(days=w):
            return None
        sb, _ib, nb = self.window(key, d - timedelta(days=w), d - timedelta(days=1))
        sa, _ia, na = self.window(key, d + timedelta(days=1), d + timedelta(days=w))
        if nb <= 0 or na <= 0:
            return None
        return BL.spend_response(sb / nb, sa / na, o, n)

    def ladder_of(self, key: str, events: list, full: list, cfg: dict, k: float, cpi7: Optional[float]) -> tuple:
        """(thang hiện hành, phán quyết thang) — phán quyết chỉ để biết thang trước được KEEP (bước mạnh / đề xuất)."""
        from autopilot_core import budget_ladder as BL
        bot = [(d, o, n) for d, o, n, b in events if b]
        lad = BL.current_ladder(bot, full, now=self.today, gap_days=int(cfg["ladder_gap_days"]),
                                floor_days=int(cfg["anchor_floor_days"]), ladder_max_pct=float(cfg["ladder_max_pct"]))
        if lad is None or not lad.steps:
            return lad, None
        st = lad.start
        sb, ib, nb = self.window(key, st - timedelta(days=14), st - timedelta(days=1))
        sa, ia, na = self.window(key, st + timedelta(days=1), min(self.v.as_of, st + timedelta(days=14)))
        pre = sb / ib if ib > 0 else None
        post = sa / ia if ia > 0 else None
        ds = (sa / na) / (sb / nb) - 1.0 if na and nb and sb > 0 else None
        last = next((e for e in reversed(events) if e[3] and e[2] > e[1] and e[0] == lad.steps[-1][0]), None)
        resp = self.step_response(key, last) if last else None
        v = BL.ladder_verdict(lad, now=self.today, cpi7_after=cpi7, cpi14_pre=pre, cpi14_after=post, delta_spend=ds,
                              kpi=k, response3=resp, mcpi_lo80=None, mcpi_usable=False, cfg=cfg)
        return lad, v

    def budget_v3(self, key: str, c: M.EntityState, mkt: Optional[str], ct: str, cell: Optional[str], k: float,
                  bud: float, s7: dict, s14: dict, avg7: float, budgets_by_cell: dict) -> list[tuple[M.RuleId, Any]]:
        """Nhánh ngân sách R5 v3 (§B.4) — trả ứng viên [(luật, action)] (giảm đối xứng hoặc tăng, tối đa một)."""
        from autopilot_core import budget_ladder as BL
        try:
            cfg = self.bl_cfg()
        except KeyError as e:
            self.skip(key, R.R5_SCALE, f"policy thiếu khoá ngân sách v3 ({e}) — không tăng / giảm ngân sách")
            return []
        cid = str(c.ref.campaign_id or "")
        events = self.budget_events(key, cid)
        data, full = self.budget_points(key, events, bud)
        held = BL.budget_held(data, ratio=float(cfg["hit_ratio"]), min_days=int(cfg["hit_days_min"]),
                              strong_days=int(cfg["hit_days_strong"]), min_data_days=int(cfg["min_data_days"]),
                              min_days_post_change=int(cfg["hit_days_min_post_change"]), constrained_flag=False,
                              u7=None, u7_min=float(cfg["u7_min"]),
                              constrained_min_hit_days=int(cfg["constrained_min_hit_days"]))
        cpi7, lo7, hi7 = D.cpi_ci(s7["spend"], s7["installs"]) if s7["installs"] > 0 else (None, None, None)
        cpi14 = s14["spend"] / s14["installs"] if s14["installs"] > 0 else None
        target = self.eff_cpa_goal(c)
        thr = BL.threshold(k, target)
        bot_steps = [e for e in events if e[3]]
        last_bot = (bot_steps[-1][0], bot_steps[-1][2] / bot_steps[-1][1] - 1.0) if bot_steps else None
        base_ev = {"budget_v3": True, "hit_days": held.hits, "data_days": held.days, "held_why": held.why,
                   "since_change": held.since.isoformat() if held.since else None, "cpi7": cpi7, "cpi7_lo80": lo7,
                   "cpi7_hi80": hi7, "cpi14": cpi14, "kpi_cell": k, "cpa_goal_eff": target, "threshold": thr,
                   "avg_spend7": avg7}
        # ---- giảm đối xứng (§B.3.8 qua §B.4): camp đang hết ngân sách mà CPI vượt min(CPA goal hiệu lực, KPI ô)
        if held.held and self.rule_on(R.R5_BUDGET_DOWN):
            ds = BL.down_step(held=held, cpi7=cpi7, cpi7_lo80=lo7, cpi14=cpi14, kpi=k, target=target,
                              cfg=BUDGET_DOWN_V3)
            if ds is not None:
                if last_bot is not None and not BL.spacing_ok((last_bot[0], abs(last_bot[1])), now=self.today,
                                                              cfg=cfg):
                    self.skip(key, R.R5_BUDGET_DOWN, f"đủ điều kiện giảm {fpct(ds)}% nhưng bot vừa đổi ngân sách "
                                                     f"ngày {last_bot[0].isoformat()} (nhịp 3 / 7 ngày)")
                    return []
                cap = min(self.hard["budget_step"], abs(float(self.p("rules.R7_pacing.cut_step", -0.20))))
                after = down_to(bud, ds, cap)
                if after < bud:
                    red = max(0.0, min(bud, avg7) - after) * self.days_rem
                    why = (f"CPI 7 ngày cận dưới {fnum(lo7)} USD > KPI ô {fnum(k)} USD" if lo7 is not None and lo7 > k
                           else f"CPI 7 ngày {fnum(cpi7)} USD > {fnum(BUDGET_DOWN_V3['cpi7_over_x_target'])} × "
                                f"min(CPA goal, KPI ô) {fnum(thr)} USD và CPI 14 ngày {fnum(cpi14)} USD > KPI ô")
                    reason = (f"Camp hết ngân sách ({held.why}) mà {why} → giảm ngân sách ngày "
                              f"{_disp(ds, after / bud - 1)}% ({fnum(bud)} → {fnum(after)} USD)")
                    return [(R.R5_BUDGET_DOWN, self.mk(
                        R.R5_BUDGET_DOWN, c.ref, M.Field.DAILY_BUDGET, bud, after, DOWN, cell, reason,
                        {**base_ev, "step": ds}, {"metric": "cpi", "direction": "down", "target": thr},
                        {"type": "installs_drop", "metric": "installs", "op": "drop_pct_gt", "value": 0.30,
                         "unless_cpi_below": cpi7, "revert_to": bud},
                        eval_days=int(self.p("watch.window_days", 14)), delta=-red))]
        # ---- tăng (R5_SCALE nhánh ngân sách v3)
        if not self.rule_on(R.R5_SCALE):
            return []
        regime = self.alloc.regime.value if self.alloc is not None else None
        if regime is not None and regime not in cfg["allow_modes"]:
            if held.held:
                self.skip(key, R.R5_SCALE, f"chế độ tháng {regime} — không tăng ngân sách")
            return []
        if not held.held:
            if held.hits > 0:
                self.skip(key, R.R5_SCALE, f"chưa hết ngân sách: {held.why}")
            return []
        recent_up = [e for e in events if e[2] > e[1] and (self.today - e[0]).days <= int(cfg["response_block_days"])]
        if recent_up:
            r = self.step_response(key, recent_up[-1])
            if r is None or r < float(cfg["min_spend_response"]) - 1e-9:
                self.skip(key, R.R5_SCALE, "lần tăng ngân sách ngày " + recent_up[-1][0].isoformat() + (
                    " chưa đo được phản ứng chi 3 ngày" if r is None else
                    f" chỉ làm chi tăng {fpct(r)}% phần ngân sách thêm (< {fpct(cfg['min_spend_response'])}%)")
                    + " — chưa xác minh camp còn bị ngân sách giữ, không tăng")
                return []
        ok_b, why_b = BL.cpi_gate(cpi7=cpi7, cpi14=cpi14, kpi=k, target=target, cfg=cfg)
        if not ok_b:
            self.skip(key, R.R5_SCALE, f"camp hết ngân sách ({held.why}) nhưng {why_b} — không tăng ngân sách")
            return []
        if ct == M.CampaignType.BRAND.value:
            sh = self.brand_share14(c, mkt)
            if sh is None or sh >= float(cfg["brand_max_impr_share"]) - 1e-9:
                self.skip(key, R.R5_SCALE, ("camp Brand chưa có số share hiển thị 14 ngày" if sh is None else
                                            f"camp Brand share hiển thị 14 ngày {fpct(sh)}% ≥ "
                                            f"{fpct(cfg['brand_max_impr_share'])}%") + " — tăng ngân sách không ăn "
                                                                                       "thêm, không tăng")
                return []
            base_ev["brand_share14"] = sh
        qs = D.quality_state(self.quality, mkt)
        quality = {M.QualityState.GREEN: "GREEN", M.QualityState.AMBER: "AMBER",
                   M.QualityState.RED: "RED"}.get(qs, "MISSING")
        sat = (self.memory.budget_saturation or {}).get(cid)
        saturated = sat is not None and bud >= float(sat) - 0.005
        lad, verdict = self.ladder_of(key, events, full, cfg, k, cpi7)
        vkind = verdict.kind if verdict is not None else None
        if vkind in ("REVERT_FULL", "REVERT_HALF"):
            self.skip(key, R.R5_SCALE, f"thang ngân sách đang bị chấm hoàn ({verdict.why}) — không tăng")
            return []
        prev_v = "KEEP" if vkind == "KEEP" else (None if lad is None else vkind)
        strong = BL.strong_ok(held=held, cpi7_hi80=hi7, cpi14=cpi14, kpi=k, quality=quality, saturated=saturated,
                              prev_verdict=prev_v if prev_v in (None, "KEEP") else prev_v, cfg=cfg)
        prop = BL.propose_step(held=held, ladder=lad, verdict_last=vkind, cfg=cfg, cpi7_hi80=hi7, kpi=k,
                               saturated=saturated)
        needs: list[str] = []
        # camp UNKNOWN không tới được đây (campaigns() bỏ trước — máy không đụng); vế UNKNOWN giữ làm lưới phòng hờ:
        # có lọt thì vẫn thành LEADER, rồi chốt unclassified ở accept_budget + G07 chặn
        unknown = ct == M.CampaignType.UNKNOWN.value or bool(getattr(c, "mixed", False)) or \
            cid in D.a17_campaigns(self.diags or [])
        if prop is not None and quality != "GREEN":
            # budget BUD-5 (vòng chốt): đề xuất vượt thang (+30%) đòi chất lượng XANH — G17 chỉ cho MẤT DỮ LIỆU bước
            # ≤ quality_missing_max_step, nên đề xuất ở đây chắc chắn bị chặn (lệnh chết, chiếm suất của camp)
            self.skip(key, R.R5_SCALE, f"thang đã chạm trần mà chất lượng thị trường {mkt} là "
                                       f"{getattr(qs, 'value', qs)} — không đề xuất vượt thang (+30% đòi XANH)")
            return []
        if prop is not None:
            step = prop
            needs.append("propose")
        else:
            if saturated:
                self.skip(key, R.R5_SCALE, f"ngân sách ngày {fnum(bud)} USD đã ở điểm bão hoà {fnum(sat)} USD (lần tăng "
                                           "trước bị chấm BIÊN/HOÀN) — vượt chỉ qua đề xuất duyệt khi đủ điều kiện mạnh")
                return []
            step = BL.choose_step(strong=strong, quality=quality, cfg=cfg)
            if step is None:
                self.skip(key, R.R5_SCALE, f"chất lượng thị trường {mkt} là {qs.value} — không tăng ngân sách")
                return []
            last_up = next(((e[0], e[2] / e[1] - 1.0) for e in reversed(bot_steps) if e[2] > e[1]), None)
            if not BL.spacing_ok(last_up, now=self.today, cfg=cfg):
                self.skip(key, R.R5_SCALE, f"bot vừa tăng ngân sách ngày {last_up[0].isoformat()} (+{fpct(last_up[1])}%)"
                                           f" — chờ đủ {cfg['spacing_days_after_10']} / {cfg['spacing_days_after_20']} "
                                           "ngày")
                return []
            s2 = BL.clamp_to_ladder(step, lad, bud, cfg)
            if s2 is None:
                self.skip(key, R.R5_SCALE, f"thang ngân sách đã chạm +{fnum(cfg['ladder_max_pct'], 0)}% so mốc "
                                           f"{fnum(lad.next_anchor if lad is not None else bud)} USD — giữ "
                                           f"{cfg['ladder_hold_days']} ngày rồi chấm thang")
                return []
            step = s2
            if sat is not None:
                s3 = BL.clamp_to_ceiling(step, bud, float(sat), cfg)
                if s3 is None:
                    self.skip(key, R.R5_SCALE, f"điểm bão hoà {fnum(sat)} USD sát ngân sách hiện tại — không tăng")
                    return []
                step = s3
        new = round_down(bud * (1 + step))
        if not unknown and "propose" not in needs:
            cap = self.alloc.cell_daily_cap.get(cell or "") if self.alloc is not None else None
            # ô không có trần ngân sách ngày → không tăng tự động (không bao giờ coi là "vô hạn")
            headroom = (float(cap) - budgets_by_cell.get(cell or "", 0.0)) if cap is not None else 0.0
            if new > bud + headroom:
                new = round_down(bud + max(0.0, headroom))
                if new <= bud or new / bud - 1 < float(cfg["min_step_pct"]) / 100.0 - 1e-9:
                    self.skip(key, R.R5_SCALE, f"ô {cell} hết trần ngân sách ngày (còn {fnum(max(0.0, headroom))} USD)"
                                               " — không tăng")
                    return []
            base_ev["cell_headroom"] = headroom
        if new <= bud:
            return []
        x = BL.cum28_x(new, full, now=self.today, days=int(cfg["anchor_floor_days"]))
        gate = BL.cum28_gate(x, auto_x=float(cfg["cum28_auto_x"]), approve_x=float(cfg["cum28_approve_x"]))
        floor = BL.floor28(full, now=self.today, days=int(cfg["anchor_floor_days"]))
        if gate == "FORBIDDEN":
            self.skip(key, R.R5_SCALE, ("không tính được ngân sách thấp nhất 28 ngày" if x is None else
                                        f"luỹ kế 28 ngày {fnum(x)} × ngân sách thấp nhất {fnum(floor)} USD > "
                                        f"{fnum(cfg['cum28_approve_x'])} ×") + " — CẤM (writer chặn), không đề xuất")
            return []
        if gate == "APPROVE":
            needs.append("cum28")
        pg = BL.precedent_gate(cpi7=cpi7, events=self.precedent_events(
            key, self.precedent_budget_events(key, cid, events)), kpi=k, cfg=cfg)
        if pg["block"]:
            needs.append("precedent_block")
        if unknown:
            needs.append("unknown_type")
        x_step = new / bud - 1
        delta = (new - bud) * self.days_rem
        parts = [f"Camp hết ngân sách ({held.why}), CPI 7 ngày {fnum(cpi7)} USD ≤ min(CPA goal, KPI ô) "
                 f"{fnum(thr)} USD, CPI 14 ngày {fnum(cpi14)} USD → tăng ngân sách ngày {fpct(x_step)}% "
                 f"({fnum(bud)} → {fnum(new)} USD), Δ chi tháng ước {fnum(delta)} USD; luỹ kế 28 ngày "
                 f"{fnum(x)} × ngân sách thấp nhất {fnum(floor)} USD"]
        implied = None
        if "propose" in needs:
            parts.append("đề xuất bước lớn (thang đã giữ đủ và được chấm GIỮ" + (", đang ở điểm bão hoà"
                                                                                  if saturated else "") + ") — cần LEADER duyệt")
            if lad is not None and lad.steps:
                # §B.3.5 (qua §B.4): mọi đề xuất ngân sách in CPI biên NGẦM ĐỊNH của thang vừa xong (14 ngày trước / sau)
                st = lad.start
                sb, ib, _nb = self.window(key, st - timedelta(days=14), st - timedelta(days=1))
                sa, ia, _na = self.window(key, st + timedelta(days=1), min(self.v.as_of, st + timedelta(days=14)))
                implied = BL.implied_mcpi(sb, ib, sa, ia)
                parts.append(f"CPI biên ngầm định của thang vừa xong {fnum(implied)} USD" if implied is not None
                             else "CPI biên ngầm định của thang dưới ngưỡng đo được (install không tăng rõ)")
        if "cum28" in needs:
            parts.append(f"luỹ kế > {fnum(cfg['cum28_auto_x'])} × — cần LEADER duyệt")
        if pg["block"]:
            parts.append(f"cổng tiền lệ: {pg['why']} — không tự tăng, cần LEADER duyệt")
        elif pg.get("m_camp") is None:
            parts.append(f"CPI biên chưa có tiền lệ riêng ({pg['n']} lần đo)")
        if unknown:
            parts.append("camp chưa khai loại / trộn loại / tên lệch keyword — cần LEADER duyệt; nên khai "
                         "campaigns[].type")
        ev = {**base_ev, "step": round(x_step, 4), "strong": bool(strong), "quality": quality,
              "ladder_anchor": lad.anchor if lad is not None else None,
              "ladder_state": lad.state if lad is not None else None, "ladder_verdict": vkind,
              "cum28_x": x, "floor28": floor, "precedent": {k2: v for k2, v in pg.items() if k2 != "why"},
              "saturation": sat, "needs_approval": needs, "propose": "propose" in needs,
              "precedent_block": bool(pg["block"]), "implied_mcpi": implied}
        return [(R.R5_SCALE, self.mk(
            R.R5_SCALE, c.ref, M.Field.DAILY_BUDGET, bud, new, UP, cell, "; ".join(parts), ev,
            {"metric": "installs", "direction": "up", "marginal_cpi_max": k},
            {"type": "budget_ladder", "full_revert_x_kpi": float(cfg["mcpi_full_revert_x_kpi"]),
             "half_revert_x_kpi": float(cfg["mcpi_half_revert_x_kpi"]), "kpi_cell": k, "revert_to": bud,
             "anchor": lad.next_anchor if lad is not None else bud},
            eval_days=int(self.p("rules.R5_scale.post_check_days", 7)), delta=delta))]

    def up_block_budget(self, market: Optional[str]) -> Optional[str]:
        """Như up_block nhưng chất lượng MẤT DỮ LIỆU KHÔNG chặn (§B.3.3 qua §B.4: +10% khi thiếu dữ liệu chất lượng;
        bước đã do choose_step kẹp; G17 có cùng ngoại lệ) — VÀNG / ĐỎ / THIẾU MẪU vẫn chặn."""
        if not self.facts.integrity_ok:
            return "cổng toàn vẹn dữ liệu chưa đạt (chỉ được giảm)"
        if self.alloc is not None and self.alloc.regime == M.Regime.CUT:
            return "chế độ tháng CUT (chỉ được giảm)"
        qs = D.quality_state(self.quality, market)
        if qs in (M.QualityState.AMBER, M.QualityState.RED):
            return f"chất lượng thị trường {market} là {qs.value} (không tăng)"
        if qs == M.QualityState.INSUFFICIENT:
            # budget BUD-5: chỉ MẤT DỮ LIỆU được +10% (§B.3.3 qua §B.4); THIẾU MẪU vẫn chỉ cho chiều giảm — cùng nghĩa
            # với G17 (guard chặn chiều tăng) để không đề xuất lệnh mà guard chắc chắn chặn
            return f"chất lượng thị trường {market} thiếu mẫu (INSUFFICIENT) — không tăng ngân sách"
        if market in self.seasonal:
            return f"thị trường {market} đang trong mốc mùa vụ (không tăng)"
        return None

    def accept_budget(self, a: M.Action, market: Optional[str]) -> bool:
        """R0 cho lệnh ngân sách v3: nhịp thang (3 / 7 ngày) đã kiểm trong budget_v3 nên KHÔNG áp cooldown 7 ngày /
        cửa sổ theo dõi (§B.3.6) — vẫn áp: camp chưa phân loại (chốt chung `unclassified`, như accept), chiều UP, người
        vừa sửa, vừa hoàn (cooldown sau hoàn), đổi ngược chiều."""
        key, fld = a.entity.key(), a.field.value
        why = self.unclassified(a)
        if why:
            self.skip(key, R.R0_FREEZE, why)
            return True
        if a.direction == UP:
            why = self.up_block_budget(market)
            if why:
                self.skip(key, a.rule_id, why)
                return False
        why = self.human_freeze(key, fld)
        if not why:
            ar = int((self.p("cooldown_days", {}) or {}).get("after_rollback", 14))
            for x in D.executed_on(self.ls, key, fld, self.now - timedelta(days=ar)):
                if str(D._val(x.get("rule_id"))) in {r.value for r in M.ROLLBACK_RULES}:
                    why = f"vừa hoàn trong {ar} ngày"
                    break
        if not why:
            why = self.oscillation(key, fld, a.direction, a.after)
        if why:
            self.skip(key, R.R0_FREEZE, f"{a.rule_id.value}: {why}")
            return True
        a.action_id = f"PENDING-{self.n}"
        self.n += 1
        self.actions.append(a)
        self.used.add(key)
        return True
    # ---------------------------------------------------------------- camp chưa phân loại — cảnh báo thay lệnh
    def unclassified_camps(self) -> None:
        """Camp chưa phân loại đang bật (không claude-hold): MỘT dòng "cân nhắc nhưng không làm"/camp — máy không đụng.
        Camp nguy hiểm mà máy KHÔNG được phanh — chi 14 ngày ≥ R1 spend_x_kpi_cell × KPI thị trường mà 0 install (cảnh
        báo khẩn), hoặc CPI 14 ngày > R3 hard_cpi_x_kpi_cell × KPI thị trường với ≥ R3 min_installs install — thành việc
        người (`manual`) + cảnh báo (`alert`, gom bằng unclassified_alerts). Ngưỡng đo trên KPI THỊ TRƯỜNG (kpi_target):
        ô UNKNOWN không có KPI ô (allocate không cấp), nên không gọi số này là "KPI ô"."""
        sx = float(self.p("rules.R1_brake.spend_x_kpi_cell", 2.0))
        r3 = self.p("rules.R3_repair", {}) or {}
        hard_x, min_inst = float(r3.get("hard_cpi_x_kpi_cell", 1.5)), float(r3.get("min_installs", 10))
        for key, c in D.entities_of(self.facts, M.EntityKind.CAMPAIGN):
            if not D.is_enabled(c) or self.hard_freeze(key, c):
                continue
            mkt, ct = D.entity_market_ctype(self.facts, c)
            if ct != M.CampaignType.UNKNOWN.value:
                continue
            self.unk_noted.add(key)
            km = D.kpi_target(self.alloc, self.b, mkt)
            s = self.v.stat("campaign", key, 14)
            sp, ins = s["spend"], s["installs"]
            danger, urgent = "", False
            if km > 0 and ins <= 0 and sp >= sx * km:
                danger, urgent = (f"chi 14 ngày {fnum(sp)} USD = {fnum(sp / km)} × KPI thị trường {mkt} "
                                  f"({fnum(km)} USD) mà 0 install — máy KHÔNG phanh camp chưa phân loại"), True
            elif km > 0 and ins >= min_inst and sp / ins > hard_x * km:
                danger = (f"CPI 14 ngày {fnum(sp / ins)} USD = {fnum(sp / ins / km)} × KPI thị trường {mkt} "
                          f"({fnum(km)} USD), {fint(ins)} install, chi {fnum(sp)} USD — máy KHÔNG hạ bid / CPA goal, "
                          "không cắt ngân sách camp chưa phân loại")
            if not danger:
                self.skip(key, R.R0_FREEZE, f"{UNCLASSIFIED_VI}; chi 14 ngày {fnum(sp)} USD, {fint(ins)} install",
                          unclassified=True)
                continue
            self.skip(key, R.R0_FREEZE, f"{UNCLASSIFIED_VI} — CẢNH BÁO: {danger}; việc của người: "
                                        f"{UNCLASSIFIED_MANUAL_VI}",
                      unclassified=True, manual=UNCLASSIFIED_MANUAL_VI,
                      alert={"kind": UNCLASSIFIED_ALERT_KIND, "subject": f"unclassified|{key}", "urgent": urgent,
                             "text": f"Camp {c.name or c.ref.campaign_id} ({mkt or '?'}) chưa phân loại loại camp: "
                                     f"{danger}. Việc của người: {UNCLASSIFIED_MANUAL_VI}"})

    def run(self) -> list[M.Action]:
        self.quality_reverts()
        self.unclassified_camps()
        self.keywords()
        self.adgroups()
        self.campaigns()
        if self.alloc is not None and self.alloc.regime == M.Regime.CUT:
            self.actions = [a for a in self.actions if a.direction == DOWN]
        return self.actions


def plan_numeric(facts: M.Facts, alloc: Optional[M.Allocation], quality: Optional[dict], diags: Any,
                 ledger_state: Any, memory: Optional[M.Memory], bundle: M.Bundle, ctx: M.RunContext, *,
                 id_start: int = 1, skipped: Optional[list] = None) -> list[M.Action]:
    """Lập lệnh số. `skipped` (tuỳ chọn): list nhận các dòng {entity_key, rule_id, reason_vi} bị R0/chiều UP chặn
    — cho mục "máy đã cân nhắc nhưng không làm" của báo cáo."""
    return _Planner(facts, alloc, quality, diags, ledger_state, memory, bundle, ctx, id_start, skipped).run()


# ===================================================================================== phân lớp
def _forbidden_reason(a: M.Action, bundle: M.Bundle, hard: dict[str, float], brands: Optional[D.Brands]) -> Optional[str]:
    kind = a.entity.kind
    if a.op == M.Op.SET and a.field == M.Field.STATUS and str(a.after).upper() not in ("ENABLED", "PAUSED", "ACTIVE"):
        return f"trạng thái đích {a.after} (xoá/ lạ) — CẤM"
    if str(a.after).upper() in ("DELETED", "REMOVED") or (a.create_payload or {}).get("delete"):
        return "xoá thực thể — CẤM"
    if a.op == M.Op.CREATE:
        if kind in (M.EntityKind.CAMPAIGN, M.EntityKind.ADGROUP) and \
                str((a.create_payload or {}).get("status", "")).upper() != "PAUSED":
            return f"tạo {kind.value} không ở trạng thái PAUSED — CẤM"
        text = D.norm(a.entity.text or (a.create_payload or {}).get("text"))
        if kind == M.EntityKind.NEGATIVE:
            if brands is None:
                return "không đọc được alias brand — không tạo negative"
            if text and brands.is_family(text):
                return f"negative '{text}' khớp brand chính mình/anh em — CẤM"
    text = D.norm(a.entity.text)
    if kind == M.EntityKind.KEYWORD and text and a.direction == UP and brands is not None \
            and brands.is_sibling(text) and not brands.is_owner(text):
        return f"bid/thêm từ khoá brand app anh em '{text}' — CẤM"
    if a.field in M.MONEY_FIELDS and a.op == M.Op.SET:
        b, v = a.before, a.after
        if not isinstance(v, (int, float)) or isinstance(v, bool) or v <= 0:
            return "giá trị tiền đích không hợp lệ"
        kpi = D.kpi_market(bundle, D.cell_market(a.cell))
        # Hạ dần về phía an toàn (giá trị cũ đang trên trần) được phép — khớp writer (asa_update: toward_safety).
        toward_safety = isinstance(b, (int, float)) and v < b - 1e-9
        if a.field in (M.Field.BID, M.Field.DEFAULT_BID) and v > hard["bid_x_kpi"] * kpi + 1e-9 and not toward_safety:
            return f"bid {fnum(v)} USD > {fnum(hard['bid_x_kpi'])} × KPI {fnum(kpi)} USD — vượt trần cứng"
        if a.field == M.Field.CPA_GOAL and v > hard["cpa_x_kpi"] * kpi + 1e-9 and not toward_safety:
            return f"CPA goal {fnum(v)} USD > {fnum(hard['cpa_x_kpi'])} × KPI — vượt trần cứng"
        if isinstance(b, (int, float)) and b > 0:
            r = v / b
            cap = {M.Field.BID: hard["bid_step"], M.Field.DEFAULT_BID: hard["bid_step"],
                   M.Field.CPA_GOAL: hard["cpa_step"], M.Field.DAILY_BUDGET: hard["budget_step"]}[a.field]
            if abs(r - 1) > cap + 1e-6:
                return f"bước {fpct(r - 1)}% > trần {fpct(cap)}% — vượt trần cứng"
            if r < hard["mag_min"] or r > hard["mag_max"]:
                return "độ lớn ngoài 0,02–50 × giá trị cũ"
    return None


def classify(actions: list[M.Action], alloc: M.Allocation, bundle: M.Bundle, *, day: Optional[date] = None) -> None:
    """Gán cls/tier. FORBIDDEN: vi phạm trần cứng hiển nhiên / xoá / tạo camp-ad group không PAUSED / negative brand /
    brand anh em; spend tháng dự phóng sau hành động > owner ceiling. NEEDS_APPROVAL: sau hành động dự phóng nằm trong
    (auto_ceiling; owner_ceiling] và chưa có mức duyệt đủ — LEADER tới leader_ceiling_pct, OWNER tới owner_ceiling_pct.
    Các action UP NEEDS_APPROVAL không thuộc nhóm nguyên tử nào được gom vào MỘT group_id "SCALE-<YYYYMMDD>"."""
    hard = D.hard_limits()
    try:
        brands: Optional[D.Brands] = D.load_brands(bundle.product)
    except Exception:  # noqa: BLE001 — fail-closed cho negative ở _forbidden_reason
        brands = None
    auto = float(alloc.auto_ceiling_pct)
    # Mức đã duyệt KHÔNG nâng trần chung: chỉ áp cho đúng action/nhóm có trong phạm vi thư DUYET (guard G21/G22 qua
    # _approval). Lệnh mới chưa ai xem trên mức tự vượt luôn là NEEDS_APPROVAL.
    leader = float(bundle.p("budget.leader_ceiling_pct", 1.35) or 1.35)
    owner = min(float(bundle.p("budget.owner_ceiling_pct", 1.50) or 1.50), hard["month_x_budget"])
    budget = float(alloc.budget_month)
    tol = 1e-9

    for a in actions:
        why = _forbidden_reason(a, bundle, hard, brands)
        a.cls, a.tier = M.ActionClass.AUTO, M.ApprovalTier.NONE
        if why:
            a.cls, a.state = M.ActionClass.FORBIDDEN, M.ActionState.FORBIDDEN
            a.evidence["forbidden_reason"] = why
    live = [a for a in actions if a.cls != M.ActionClass.FORBIDDEN]
    # KHÔNG trừ trước phần giảm của lệnh DOWN: lệnh giảm có thể bị guard chặn/hoãn — cộng dồn bảo thủ, cùng cách
    # guard G21 và run.guard_plan tính (tránh lệnh tăng AUTO mà guard lại chặn vì vượt trần).
    cum = float(alloc.projection_month)
    group_tier: dict[str, M.ApprovalTier] = {}
    for a in live:
        if a.direction == DOWN:
            continue
        d = max(0.0, float(a.month_spend_delta or 0.0))
        if d <= 0 or budget <= 0:
            continue
        pct = (cum + d) / budget
        if pct <= auto + tol:
            a.cls = M.ActionClass.AUTO
        elif pct <= leader + tol:
            a.cls, a.tier = M.ActionClass.NEEDS_APPROVAL, M.ApprovalTier.LEADER
        elif pct <= owner + tol:
            a.cls, a.tier = M.ActionClass.NEEDS_APPROVAL, M.ApprovalTier.OWNER
        else:
            a.cls, a.state = M.ActionClass.FORBIDDEN, M.ActionState.FORBIDDEN
            a.evidence["forbidden_reason"] = (f"dự phóng chi tháng sau hành động {fpct(pct)}% > trần "
                                              f"{fpct(owner)}% — CẤM")
            continue
        a.evidence["projection_pct_after"] = round(pct, 4)
        cum += d
        # SPEC v3 §B.4: lệnh ngân sách cần người dù dự phóng còn trong mức tự vượt — bước > 20% (đề xuất), luỹ kế 28
        # ngày > × 1,5, cổng tiền lệ CPI biên, camp chưa khai loại / trộn / tên lệch keyword → ít nhất LEADER
        if a.cls == M.ActionClass.AUTO and a.evidence.get("needs_approval"):
            a.cls, a.tier = M.ActionClass.NEEDS_APPROVAL, M.ApprovalTier.LEADER
        if a.cls == M.ActionClass.NEEDS_APPROVAL:
            a.state = M.ActionState.PENDING_APPROVAL
            if a.group_id:
                prev = group_tier.get(a.group_id, M.ApprovalTier.NONE)
                if prev != M.ApprovalTier.OWNER:
                    group_tier[a.group_id] = a.tier
    # nhóm nguyên tử: cả nhóm cùng bậc cao nhất
    for a in live:
        if a.group_id and a.group_id in group_tier and a.cls != M.ActionClass.FORBIDDEN:
            a.cls, a.tier, a.state = M.ActionClass.NEEDS_APPROVAL, group_tier[a.group_id], M.ActionState.PENDING_APPROVAL
    scale = [a for a in live if a.cls == M.ActionClass.NEEDS_APPROVAL and not a.group_id and a.direction != DOWN]
    if scale:
        d0 = day or local_today(datetime.now(timezone.utc), bundle.timezone)
        gid = f"SCALE-{d0.strftime('%Y%m%d')}"
        top = M.ApprovalTier.OWNER if any(a.tier == M.ApprovalTier.OWNER for a in scale) else M.ApprovalTier.LEADER
        for a in scale:
            a.group_id, a.group_seq, a.tier = gid, 0, top
