"""pcore — áp ĐẶC TÍNH CỐT LÕI sản phẩm (autopilot_core.product_core) vào ASA Autopilot (SPEC v2 §A, rep_38 §4.2).

Một chỗ duy nhất cho mọi phép "lệnh này có gỡ/giảm keyword cốt lõi không" — policy, structure, guard G31 và báo cáo
cùng gọi, để planner và guard không bao giờ lệch nhau:

    rows = keyword_rows(facts)                                  # keyword đang PHỤC VỤ (keyword + ad group + camp bật)
    scope = removal_scope(action, facts)                        # (thao tác, [key keyword bị gỡ]) | None
    viol = violations(core, facts, action, prior=[...])         # [{kind, id, market, before, after, min}] — rỗng = được
    fl = floor(core, facts, key, text, market, hard_cap=..)     # sàn bid cốt lõi (PC.Floor)
    rep = assess(core, facts, bundle, memory, alloc, hard)      # mục "Keyword cốt lõi" của báo cáo + CORE_UNFUNDABLE

Ngữ nghĩa (khớp autopilot_core.product_core):
- "Gỡ" = dừng keyword (`pause`), dừng ad group (`adgroup_pause`) / camp (`campaign_pause`) đang chứa keyword, tạo/bật
  negative (`negative`) trùng chữ keyword trong cùng camp (ad group). Vi phạm khi độ phủ SAU < min VÀ < TRƯỚC; phần
  keyword bảo vệ chỉ tính khi thao tác nằm trong `never` của luật, phần chủ đề luôn tính.
- Lệnh gỡ/tạo khác ĐÃ có trong kế hoạch hôm nay (`prior`) được tính trước (hai lệnh dừng mỗi lệnh một mình hợp lệ
  nhưng cộng lại xoá sạch độ phủ → lệnh sau bị chặn). Keyword TẠO cùng nhóm nguyên tử (S1 harvest, S3 Broad → Exact)
  được tính là độ phủ: nhóm chạy tuần tự, bước sau chỉ chạy khi bước tạo đã EXECUTED.
- Negative trúng keyword bảo vệ có `negative` trong `never` → cấm, TRỪ negative của S1 đi kèm keyword Exact cùng chữ
  cùng thị trường trong cùng nhóm (độ phủ dời sang Exact, không mất đi), và TRỪ khi cùng chữ đang phục vụ ở camp
  ADVANTAGE cùng thị trường (C6, SPEC v3 — `advantage_pair`).
- Sàn bid cốt lõi = max(x_cpt28 × CPT 28 ngày, min_usd) của các luật khớp, kẹp ≤ trần cứng writer; sàn > trần cứng →
  `unfundable` → cảnh báo CORE_UNFUNDABLE + đề xuất người khai `kpi_cpi_by_market`.

Không mã sản phẩm / thị trường / KPI nào trong file này."""
from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Any, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import diagnose as D  # noqa: E402

K = M.EntityKind
EPS = 1e-9
REMOVE_OPS = ("pause", "adgroup_pause", "campaign_pause", "negative")
# Luật người ra lệnh trực tiếp (DUNG HOAN): người quyết, đặc tính cốt lõi chỉ chặn MÁY.
HUMAN_RULES = frozenset({M.RuleId.CMD_REVERT, M.RuleId.MANUAL_ORDER})


def core_of(bundle: Any) -> Any:
    return getattr(bundle, "core", None)


def _pc():
    from autopilot_core import product_core as PC
    return PC


def norm(text: Any) -> str:
    return _pc().norm(text)


# ----------------------------------------------------------------------------------------------- dữ kiện keyword
def _status(v: Any) -> str:
    s = str(v or "").strip().upper()
    return "ENABLED" if s == "ACTIVE" else s


def keyword_text(e: M.EntityState) -> str:
    return norm(e.ref.text or e.name)


def serving(facts: M.Facts, e: Optional[M.EntityState]) -> bool:
    """Keyword đang phục vụ: chính nó + ad group (nếu biết) + camp đều bật, không bị xoá."""
    if not D.is_enabled(e):
        return False
    camp = D.campaign_of(facts, e.ref.campaign_id)
    if not D.is_enabled(camp):
        return False
    ag = D.adgroup_of(facts, e.ref.campaign_id, e.ref.adgroup_id) if e.ref.adgroup_id else None
    return ag is None or D.is_enabled(ag)


def keyword_rows(facts: M.Facts) -> list[dict]:
    """Mọi keyword (không xoá) của sản phẩm: {key, text, market, enabled, campaign_id, adgroup_id}."""
    out: list[dict] = []
    for key, e in D.entities_of(facts, K.KEYWORD):
        if e.deleted:
            continue
        mkt, _ct = D.entity_market_ctype(facts, e)
        out.append({"key": key, "text": keyword_text(e), "market": str(mkt or "").upper(),
                    "enabled": serving(facts, e), "campaign_id": str(e.ref.campaign_id),
                    "adgroup_id": str(e.ref.adgroup_id) if e.ref.adgroup_id else None, "bid": e.bid})
    return out


def action_market(a: M.Action, facts: M.Facts) -> Optional[str]:
    m = D.cell_market(a.cell) if a.cell else None
    if not m:
        c = D.campaign_of(facts, a.entity.campaign_id)
        m = c.market if c is not None else None
    if not m:
        cc = (a.create_payload or {}).get("countriesOrRegions") or (a.create_payload or {}).get("countries")
        if isinstance(cc, (list, tuple)) and len(cc) == 1:
            m = str(cc[0])
    return str(m).upper() if m else None


def action_text(a: M.Action, facts: M.Facts) -> str:
    t = a.entity.text or (a.create_payload or {}).get("text")
    if not t:
        e = (facts.entities or {}).get(a.entity.key())
        t = (e.ref.text or e.name) if e is not None else ""
    return norm(t)


def _is_pause(a: M.Action) -> bool:
    return a.op == M.Op.SET and a.field == M.Field.STATUS and _status(a.after) == "PAUSED"


def is_bid_down(a: M.Action) -> bool:
    if a.entity.kind != K.KEYWORD or a.field != M.Field.BID or a.op != M.Op.SET:
        return False
    try:
        return float(a.after) < float(a.before) - EPS
    except (TypeError, ValueError):
        return a.direction == M.Direction.DOWN


def is_negative(a: M.Action) -> bool:
    if a.entity.kind != K.NEGATIVE:
        return False
    return a.op == M.Op.CREATE or (a.op == M.Op.SET and a.field == M.Field.STATUS and _status(a.after) == "ENABLED")


def removal_scope(a: M.Action, facts: M.Facts) -> Optional[tuple[str, list[str]]]:
    """(thao tác theo `never`, key các keyword bị gỡ) — None khi lệnh không gỡ gì khỏi phục vụ."""
    kind = a.entity.kind
    if kind == K.KEYWORD and _is_pause(a):
        return "pause", [a.entity.key()]
    if kind in (K.ADGROUP, K.CAMPAIGN) and _is_pause(a):
        cid, agid = str(a.entity.campaign_id), a.entity.adgroup_id
        keys = [k for k, e in D.entities_of(facts, K.KEYWORD)
                if str(e.ref.campaign_id) == cid and (kind == K.CAMPAIGN or str(e.ref.adgroup_id) == str(agid))]
        return ("campaign_pause" if kind == K.CAMPAIGN else "adgroup_pause"), keys
    if is_negative(a):
        text = action_text(a, facts)
        cid, agid = str(a.entity.campaign_id), a.entity.adgroup_id
        keys = [k for k, e in D.entities_of(facts, K.KEYWORD)
                if str(e.ref.campaign_id) == cid and (not agid or str(e.ref.adgroup_id) == str(agid))
                and keyword_text(e) == text]
        return "negative", keys
    return None


def group_creates(a: M.Action, plan: Iterable[M.Action], facts: M.Facts) -> list[dict]:
    """Keyword TẠO trong cùng nhóm nguyên tử với `a` (bước trước nó) → dòng độ phủ mới."""
    out: list[dict] = []
    if not a.group_id:
        return out
    for x in plan or ():
        if x is a or x.group_id != a.group_id or x.op != M.Op.CREATE or x.entity.kind != K.KEYWORD:
            continue
        if x.group_seq >= a.group_seq:
            continue
        out.append({"key": f"new:{x.action_id or id(x)}", "text": action_text(x, facts),
                    "market": action_market(x, facts) or "", "enabled": True,
                    "campaign_id": str(x.entity.campaign_id), "adgroup_id": x.entity.adgroup_id})
    return out


def _apply_prior(rows: list[dict], prior: Iterable[M.Action], facts: M.Facts, a: M.Action) -> list[dict]:
    """Lệnh gỡ đã có trong kế hoạch (trước `a`) → coi keyword đó đã tắt; keyword tạo cùng nhóm → coi như có."""
    gone: set[str] = set()
    for x in prior or ():
        if x is a:
            continue
        sc = removal_scope(x, facts)
        if sc:
            gone.update(sc[1])
    out = [dict(r, enabled=r["enabled"] and r["key"] not in gone) for r in rows]
    return out + group_creates(a, prior, facts)


def s1_pair(a: M.Action, plan: Iterable[M.Action], facts: M.Facts) -> bool:
    """Negative của S1 đi kèm keyword Exact CÙNG chữ, CÙNG thị trường, trong cùng nhóm nguyên tử."""
    if a.rule_id != M.RuleId.S1_HARVEST or not a.group_id or not is_negative(a):
        return False
    text, mkt = action_text(a, facts), action_market(a, facts)
    for x in plan or ():
        if x is a or x.group_id != a.group_id or x.op != M.Op.CREATE or x.entity.kind != K.KEYWORD:
            continue
        if action_text(x, facts) == text and action_market(x, facts) == mkt:
            return True
    return False


def advantage_pair(a: M.Action, plan: Iterable[M.Action], facts: M.Facts) -> bool:
    """C6 (SPEC v3 §C.4.2 mục 3, N4): negative trùng keyword cốt lõi được phép khi CÙNG chữ đang PHỤC VỤ ở camp
    ADVANTAGE cùng thị trường (độ phủ nằm ở camp lợi thế — negative chéo ở Discovery / camp khác chỉ chống tự đấu giá),
    hoặc được TẠO trong kế hoạch hôm nay ở ô ADVANTAGE cùng thị trường (bước trước cùng nhóm / lệnh đã nhận)."""
    if not is_negative(a):
        return False
    text, mkt = action_text(a, facts), action_market(a, facts)
    if not text or not mkt:
        return False
    adv = M.CampaignType.ADVANTAGE.value
    for _k, e in D.entities_of(facts, K.KEYWORD):
        if e.deleted or keyword_text(e) != text or not serving(facts, e):
            continue
        m, ct = D.entity_market_ctype(facts, e)
        if str(m or "").upper() == mkt and ct == adv:
            return True
    for x in plan or ():
        if x is a or x.op != M.Op.CREATE or x.entity.kind != K.KEYWORD:
            continue
        if D.cell_ctype(x.cell) == adv and action_text(x, facts) == text and action_market(x, facts) == mkt:
            return True
    return False


def violations(core: Any, facts: M.Facts, a: M.Action, prior: Iterable[M.Action] = ()) -> list[dict]:
    """Vi phạm độ phủ của lệnh gỡ `a` (rỗng = được). `prior`: lệnh khác của kế hoạch hôm nay đã nhận trước `a`."""
    sc = removal_scope(a, facts)
    if sc is None or core is None:
        return []
    op, keys = sc
    mkt = action_market(a, facts)
    if not mkt:
        return [{"kind": "market", "id": "?", "market": "?", "before": None, "after": None, "min": None,
                 "op": op, "why": "không xác định được thị trường của lệnh"}]
    prior = list(prior or ())
    rows = _apply_prior(keyword_rows(facts), prior, facts, a)
    by_id = {r.id: r for r in core.rules}
    out = []
    for v in core.removal_violations(rows, mkt, keys):
        if v["kind"] == "keyword" and op not in by_id.get(v["id"]).never:
            continue
        out.append(dict(v, op=op))
    if op == "negative" and not s1_pair(a, prior, facts) and not advantage_pair(a, prior, facts):
        text = action_text(a, facts)
        for rid in core.blocks(text, mkt, "negative"):
            out.append({"kind": "negative", "id": rid, "market": mkt, "before": None, "after": None, "min": None,
                        "op": op, "why": f"'{text}' là keyword cốt lõi — cấm negative"})
    return out


def violation_text(v: dict) -> str:
    if v.get("why"):
        return str(v["why"])
    what = "keyword cốt lõi" if v.get("kind") == "keyword" else "chủ đề cốt lõi"
    return (f"{what} '{v.get('id')}' ở {v.get('market')}: còn {v.get('after')} từ khoá đang chạy sau lệnh "
            f"(trước {v.get('before')}, tối thiểu {v.get('min')})")


# ----------------------------------------------------------------------------------------------- sàn bid
def cpt28(facts: M.Facts, key: str, view: Any = None) -> Optional[float]:
    v = view if view is not None else D.View(facts)
    st = v.stat("keyword", key, 28)
    taps, spend = float(st.get("taps") or 0.0), float(st.get("spend") or 0.0)
    return spend / taps if taps > 0 and spend > 0 else None


def floor(core: Any, facts: M.Facts, key: str, text: str, market: Optional[str], *, hard_cap: Optional[float],
          mem_floor: Optional[float] = None, view: Any = None) -> Any:
    """PC.Floor của keyword (None khi không có core). Sàn đã kẹp ≤ hard_cap; core_floor là sàn cốt lõi chưa kẹp."""
    if core is None:
        return None
    return core.floor(text, market, cpt28=cpt28(facts, key, view), mem_floor=mem_floor, hard_cap=hard_cap)


def _r4(x: Any) -> Optional[float]:
    if x is None or isinstance(x, bool):
        return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return round(v, 4) if math.isfinite(v) else None


def need_kpi(core_floor: float, bid_x_kpi: float) -> float:
    """KPI thị trường tối thiểu để trần cứng (bid ≤ bid_x_kpi × KPI) chứa được sàn cốt lõi — làm tròn LÊN 0,01."""
    return math.ceil(float(core_floor) / float(bid_x_kpi) * 100 - 1e-9) / 100


# ----------------------------------------------------------------------------------------------- tổng hợp (báo cáo)
def assess(bundle: M.Bundle, facts: M.Facts, memory: Optional[M.Memory], alloc: Optional[M.Allocation],
           hard: Optional[dict] = None) -> dict:
    """Mục "Keyword cốt lõi": độ phủ theo thị trường, bid so với sàn, CPI so với KPI, CORE_UNFUNDABLE.

    Trả dict JSON được: {ok, status, reason, markets{mkt: {rules{id: {n, min}}, themes{tên: {n, min}}}},
    keywords[...], unfundable[{market, need_kpi, kpi_now, core_floor, cap, keywords}], gaps[...]}."""
    core = core_of(bundle)
    if core is None:
        return {"ok": False, "status": getattr(bundle, "core_status", None),
                "reason": getattr(bundle, "core_reason", "") or "thiếu đặc tính cốt lõi sản phẩm",
                "markets": {}, "keywords": [], "unfundable": [], "gaps": []}
    hard = hard or D.hard_limits()
    bx = float(hard["bid_x_kpi"])
    view = D.View(facts)
    rows = keyword_rows(facts)
    mkts = sorted({str(m).upper() for r in core.rules for m in r.markets}
                  | {r["market"] for r in rows if r["market"] and core.keyword_theme_hits(r["text"])})
    markets: dict[str, dict] = {}
    gaps: list[dict] = []
    by_id = {r.id: r for r in core.rules}
    for m in mkts:
        cov = core.coverage(rows, m)
        rr = {rid: {"n": n, "min": by_id[rid].min_enabled} for rid, n in cov["rules"].items()}
        tt = {th.name: {"n": cov["themes"].get(th.name, 0), "min": th.asa_min} for th in core.themes}
        markets[m] = {"rules": rr, "themes": tt}
        for rid, x in rr.items():
            if x["n"] < x["min"]:
                gaps.append({"market": m, "kind": "keyword", "id": rid, "n": x["n"], "min": x["min"]})
    kws: list[dict] = []
    unf: dict[str, dict] = {}
    cells14 = view.cell_stats(14)
    for r in rows:
        if not r["enabled"] or not r["market"]:
            continue
        rids = core.match(r["text"], r["market"])
        if not rids:
            continue
        e = (facts.entities or {}).get(r["key"])
        mkt, ct = D.entity_market_ctype(facts, e) if e is not None else (r["market"], M.CampaignType.UNKNOWN.value)
        cell = D.cell_key(mkt, ct)
        kpi_m = D.kpi_market(bundle, r["market"])
        cap = bx * kpi_m
        mem = (getattr(memory, "bid_floor", None) or {}).get(r["key"]) if memory is not None else None
        fl = core.floor(r["text"], r["market"], cpt28=cpt28(facts, r["key"], view), mem_floor=mem, hard_cap=cap)
        s28 = view.stat("keyword", r["key"], 28)
        s14 = view.stat("keyword", r["key"], 14)
        cpi28 = s28["spend"] / s28["installs"] if s28["installs"] > 0 else None
        cs = float((cells14.get(cell or "") or {}).get("spend") or 0.0)
        share = float(s14["spend"]) / cs if cs > 0 else None
        k_cell = D.kpi_cell(alloc, bundle, cell) if cell else kpi_m
        flags = core.escalation(r["text"], r["market"], cpi=cpi28, kpi=k_cell, spend_share_cell=share,
                                spend=s28["spend"], installs=s28["installs"])
        if fl.unfundable:
            flags.append("CORE_UNFUNDABLE")
            u = unf.setdefault(r["market"], {"market": r["market"], "core_floor": 0.0, "kpi_now": kpi_m, "cap": cap,
                                             "keywords": []})
            u["core_floor"] = max(u["core_floor"], float(fl.core_floor))
            u["keywords"].append(r["text"])
        kws.append({"key": r["key"], "text": r["text"], "market": r["market"], "rules": rids, "bid": r.get("bid"),
                    "floor": _r4(fl.value), "core_floor": _r4(fl.core_floor), "cap": _r4(cap),
                    "cpt28": _r4(cpt28(facts, r["key"], view)), "cpi28": _r4(cpi28), "kpi_cell": _r4(k_cell),
                    "share_cell14": _r4(share), "flags": flags,
                    "below_floor": bool(fl.value is not None and r.get("bid") is not None
                                        and float(r["bid"]) < float(fl.value) - 0.005)})
    for u in unf.values():
        u["need_kpi"] = need_kpi(u["core_floor"], bx)
        u["keywords"] = sorted(set(u["keywords"]))
        u["core_floor"], u["cap"], u["kpi_now"] = _r4(u["core_floor"]), _r4(u["cap"]), _r4(u["kpi_now"])
    return {"ok": True, "status": core.status, "reason": "", "markets": markets,
            "keywords": sorted(kws, key=lambda x: (x["market"], x["text"], x["key"])),
            "unfundable": [unf[m] for m in sorted(unf)], "gaps": gaps}


def alerts(rep: dict) -> list[dict]:
    """Cảnh báo cho run.alerts (không khẩn — đi trong báo cáo ngày; người làm theo đề xuất MANUAL)."""
    out: list[dict] = []
    if not rep:
        return out
    if not rep.get("ok"):
        out.append({"kind": "CORE_MISSING", "subject": "core_missing",
                    "text": f"Đặc tính cốt lõi sản phẩm không dùng được ({str(rep.get('reason') or '')[:300]}) — máy chỉ "
                            "chạy SHADOW và không gỡ/giảm từ khoá nào tới khi file hợp lệ"})
        return out
    for u in rep.get("unfundable") or []:
        out.append({"kind": "CORE_UNFUNDABLE", "subject": f"core_unfundable|{u['market']}",
                    "text": (f"Keyword cốt lõi ở {u['market']} không có tiền để chạy: sàn bid cốt lõi "
                             f"{D.fnum(u['core_floor'])} USD > trần cứng {D.fnum(u['cap'])} USD (KPI thị trường "
                             f"{D.fnum(u['kpi_now'])} USD) — cần người khai kpi_cpi_by_market.{u['market']} ≥ "
                             f"{D.fnum(u['need_kpi'])} USD trong control (máy không tự nâng KPI)")})
    lbl = {"CORE_SPEND_SHARE": "chiếm quá tỉ trọng chi ô", "CORE_CPI_ESCALATE": "CPI vượt ngưỡng nâng cấp"}
    for k in rep.get("keywords") or []:
        fl = [f for f in (k.get("flags") or []) if f in lbl]
        if not fl:
            continue
        cpi_s = D.fnum(k.get("cpi28")) + " USD" if k.get("cpi28") is not None else "chưa có install"
        floor_s = D.fnum(k.get("floor")) + " USD" if k.get("floor") is not None else "(chưa có sàn)"
        out.append({"kind": "CORE_ESCALATE", "subject": f"core_escalate|{k.get('market')}|{k.get('key')}",
                    "text": (f"Keyword cốt lõi '{k.get('text')}' ở {k.get('market')}: " + ", ".join(lbl[f] for f in fl)
                             + f" (CPI 28 ngày {cpi_s}, KPI ô {D.fnum(k.get('kpi_cell'))} USD) — máy đưa bid về sàn "
                             f"{floor_s}, KHÔNG dừng keyword; người xem lại nếu cần")})
    return out


__all__ = ["keyword_rows", "removal_scope", "violations", "violation_text", "floor", "cpt28", "assess", "alerts",
           "is_bid_down", "is_negative", "s1_pair", "need_kpi", "HUMAN_RULES", "REMOVE_OPS"]
