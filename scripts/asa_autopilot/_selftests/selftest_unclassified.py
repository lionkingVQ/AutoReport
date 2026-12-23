"""selftest_unclassified — camp chưa phân loại (CampaignType.UNKNOWN): máy KHÔNG đụng (gọi từ nhóm decide).

Quy ước chủ sở hữu 11/11/2026 (thay luật G07 07/11 "vẫn được phanh"): không tăng, không giảm, không dừng, không đổi khung —
kể cả phanh R1 ngân sách camp, R3 CPA goal, negative S2, Broad→Exact S3, Search Match S4, bật lại S9; S5 không mở camp
mới ở thị trường còn camp chưa phân loại. Chỉ luật hoàn lệnh cũ của chính máy (W/Q/CMD_REVERT) + lệnh người được qua.
Camp nguy hiểm (chi mà 0 install / CPI vượt xa KPI thị trường) → dòng việc người + cảnh báo thay cho lệnh.

Mỗi ca có ĐỐI CHỨNG cùng thế giới với camp đã phân loại (GENERIC) để chứng minh luật thật sự sẽ bắn nếu camp được
phân loại. Sản phẩm giả ZZ, thị trường M1/M2, Facts dựng tay (selftest_decide.W) — offline."""
from __future__ import annotations

from datetime import timedelta
from typing import Any

from asa_autopilot import model as M
from asa_autopilot._selftests import Harness
from asa_autopilot._selftests.selftest_decide import (GREEN, NOW, W, by_key, ls, mk_alloc, mk_ctx, plan,
                                                      struct_world)

K = M.EntityKind
R = M.RuleId


def _freeze_lines(sk: list, key: str) -> list[dict]:
    return [s for s in sk if s.get("entity_key") == key and s.get("rule_id") == R.R0_FREEZE.value
            and "chưa phân loại" in str(s.get("reason_vi"))]


def checks(h: Harness, b: M.Bundle) -> None:
    _numeric(h, b)
    _structure(h, b)


# ----------------------------------------------------------------------------------------------- luật số
def _r3_world(ct: str) -> W:
    w = W().camp("C9", "M2", ct).ag("C9", "A9", cpa=3.0)
    w.kw("C9", "A9", "K91", "omega", 1.0, d14=(36.4, 80, 14, 2000))   # CPI 2,60 = 1,3 × KPI 2,0
    w.kw("C9", "A9", "K92", "sigma", 1.0, d14=(36.4, 80, 14, 2000))
    return w


def _numeric(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import policy as P
    # ---- R3 CPA goal ad group (lỗi 4E 11/11: AS-4E-20261111-03/04 lập trên camp UNKNOWN, chỉ G15 chặn "thiếu KPI ô")
    a = by_key(plan(_r3_world("GENERIC"), b)).get("C:C9/A:A9")
    h.check("UNKNOWN đối chứng: camp GENERIC → R3 hạ CPA goal ad group 3,00 → 2,70",
            a is not None and a.rule_id == R.R3_REPAIR and a.field == M.Field.CPA_GOAL and a.after == 2.70,
            str(a and (a.rule_id, a.after)))
    sk: list = []
    acts = plan(_r3_world("UNKNOWN"), b, skipped=sk)
    h.check("UNKNOWN: không lệnh nào trên camp chưa phân loại (R3 CPA goal ad group, R3 bid keyword)",
            not [x for x in acts if x.entity.campaign_id == "C9"],
            str([(x.rule_id.value, x.entity.key()) for x in acts]))
    h.check("UNKNOWN: ad group có dòng R0 'camp chưa phân loại — máy không đụng' (không phải 'thiếu KPI ô')",
            bool(_freeze_lines(sk, "C:C9/A:A9")) and all("máy không đụng" in s["reason_vi"]
                                                           for s in _freeze_lines(sk, "C:C9/A:A9")), str(sk[:6]))
    # ---- R1 phanh ngân sách cả camp 0 install (trước: R1_BRAKE 100 → 50 lọt đủ 31 guard ở LIVE)
    def r1_world(ct: str) -> W:
        w = W().camp("C8", "M2", ct, budget=100.0, name="M2_ZZ_misc").ag("C8", "A8")
        w.kw("C8", "A8", "K81", "nada", 1.0, d14=(140, 280, 0, 3000))
        return w
    a = by_key(plan(r1_world("GENERIC"), b)).get("C:C8")
    h.check("UNKNOWN đối chứng: camp GENERIC 0 install → R1 ngân sách 100 → 50",
            a is not None and a.rule_id == R.R1_BRAKE and a.after == 50.0, str(a and (a.rule_id, a.after)))
    sk = []
    acts = plan(r1_world("UNKNOWN"), b, skipped=sk)
    h.check("UNKNOWN: camp 0 install → KHÔNG phanh ngân sách, không dừng từ khoá",
            not [x for x in acts if x.entity.campaign_id == "C8"], str([(x.rule_id.value, x.entity.key()) for x in acts]))
    cl = _freeze_lines(sk, "C:C8")
    h.check("UNKNOWN nguy hiểm: MỘT dòng cho camp, có CẢNH BÁO + việc người (manual) + đo trên KPI THỊ TRƯỜNG",
            len(cl) == 1 and "CẢNH BÁO" in cl[0]["reason_vi"] and "0 install" in cl[0]["reason_vi"]
            and "KPI thị trường" in cl[0]["reason_vi"] and "KPI ô" not in cl[0]["reason_vi"]
            and bool(cl[0].get("manual")) and cl[0].get("unclassified") is True, str(cl))
    al = P.unclassified_alerts(sk)
    h.check("UNKNOWN nguy hiểm (chi mà 0 install): cảnh báo KHẨN CHUA_PHAN_LOAI, chủ thể ổn định theo camp",
            len(al) == 1 and al[0]["kind"] == P.UNCLASSIFIED_ALERT_KIND and al[0]["subject"] == "unclassified|C:C8"
            and al[0]["urgent"] is True and "M2_ZZ_misc" in al[0]["text"] and "Việc của người" in al[0]["text"], str(al))
    h.check("unclassified_alerts khử trùng theo subject", len(P.unclassified_alerts(sk + sk)) == 1)
    # ---- CPI vượt xa KPI (đủ install): cảnh báo KHÔNG khẩn
    w = W().camp("C7", "M2", "UNKNOWN", budget=100.0).ag("C7", "A7")
    w.kw("C7", "A7", "K71", "pricey", 1.0, d14=(70, 140, 14, 2000))        # CPI 5,00 = 2,5 × KPI 2,0
    sk = []
    acts = plan(w, b, skipped=sk)
    al = P.unclassified_alerts(sk)
    h.check("UNKNOWN CPI 5,00 = 2,5 × KPI thị trường: không lệnh, cảnh báo không khẩn kèm số",
            not [x for x in acts if x.entity.campaign_id == "C7"] and len(al) == 1 and al[0]["urgent"] is False
            and "CPI 14 ngày 5,00 USD = 2,50 × KPI thị trường M2" in al[0]["text"], str(al))
    # ---- camp chưa phân loại không nguy hiểm: một dòng lý do, không cảnh báo
    w = W().camp("C6", "M2", "UNKNOWN", budget=100.0).ag("C6", "A6")
    w.kw("C6", "A6", "K61", "fine", 1.0, d14=(20, 40, 14, 2000))           # CPI 1,43 < KPI
    sk = []
    plan(w, b, skipped=sk)
    h.check("UNKNOWN không nguy hiểm: một dòng 'máy không đụng', không cảnh báo",
            len(_freeze_lines(sk, "C:C6")) == 1 and not P.unclassified_alerts(sk), str(sk))
    # ---- chốt hai nguồn (ô của lệnh / loại camp trong facts) + miễn hoàn lệnh cũ của chính máy
    f = _r3_world("UNKNOWN").facts()
    g = W().camp("C1", "M1", "GENERIC").ag("C1", "A1").facts()

    def act(cid: str, cell: str, rule: R = R.R1_BRAKE) -> M.Action:
        return M.Action(action_id="", product=b.product, rule_id=rule, entity=M.EntityRef(K.CAMPAIGN, cid),
                        field=M.Field.DAILY_BUDGET, op=M.Op.SET, before=100.0, after=80.0,
                        direction=M.Direction.DOWN, cell=cell)
    h.check("is_unclassified: ô GENERIC nhưng camp trong facts UNKNOWN → True (phân loại trôi)",
            P.is_unclassified(f, act("C9", "M2|GENERIC")))
    h.check("is_unclassified: ô UNKNOWN trên camp GENERIC → True", P.is_unclassified(g, act("C1", "M1|UNKNOWN")))
    h.check("is_unclassified: ô đọc không ra loại → True (fail-closed)", P.is_unclassified(g, act("C1", "M1|LẠ")))
    h.check("is_unclassified: camp GENERIC, ô GENERIC → False", not P.is_unclassified(g, act("C1", "M1|GENERIC")))
    h.check("is_unclassified: camp mới trong nhóm ('new:…') ô DISCOVERY → False",
            not P.is_unclassified(g, act("new:M2_ZZ_Discovery_auto", "M2|DISCOVERY")))
    pl = P._Planner(f, mk_alloc(), GREEN, [], ls(), M.Memory(), b, mk_ctx(), 1, [])
    h.check("Chốt planner: luật hoàn (W_REVERT/W_HALF_REVERT/Q_REVERT/CMD_REVERT) + MANUAL_ORDER được miễn",
            all(pl.unclassified(act("C9", "M2|UNKNOWN", r)) is None
                for r in (R.W_REVERT, R.W_HALF_REVERT, R.Q_REVERT, R.CMD_REVERT, R.MANUAL_ORDER)))
    h.check("Chốt planner: mọi luật số / đổi khung khác bị chặn",
            all(pl.unclassified(act("C9", "M2|UNKNOWN", r)) for r in
                (R.R1_BRAKE, R.R3_REPAIR, R.R4_HEADROOM, R.R5_SCALE, R.R6_SQUEEZE, R.R7_PACING, R.S1_HARVEST,
                 R.S2_NEGATIVE, R.S3_MATCH_TYPE, R.S4_SEARCH_MATCH, R.S5_NEW_CAMPAIGN, R.S6_PAUSE_LOSER, R.S7_CPP,
                 R.S8_AUDIENCE, R.S9_REENABLE)))
    # ---- Q_REVERT (hoàn lần tăng của chính máy khi chất lượng ĐỎ) vẫn chạy trên camp nay chưa phân loại
    w = _r3_world("UNKNOWN")
    led = ls([{"action_id": "AS-ZZ-20261104-01", "rule_id": "R5_SCALE",
               "entity": {"kind": "KEYWORD", "campaign_id": "C9", "adgroup_id": "A9", "keyword_id": "K91"},
               "field": "bid", "op": "SET", "before": 0.9, "after": 1.0, "direction": "UP", "cell": "M2|GENERIC",
               "state": "EXECUTED", "executed_at": "2026-11-04T10:00:00+00:00", "month_spend_delta": 10.0,
               "eval_after_days": 7}])
    a = by_key(plan(w, b, ledger=led, quality={"M1": {"state": M.QualityState.GREEN},
                                               "M2": {"state": M.QualityState.RED}})).get("C:C9/A:A9/K:K91")
    h.check("UNKNOWN: Q_REVERT hoàn lần tăng cũ của máy (1,00 → 0,90) vẫn được lập (miễn)",
            a is not None and a.rule_id == R.Q_REVERT and a.after == 0.9, str(a and (a.rule_id, a.after)))


# ----------------------------------------------------------------------------------------------- luật đổi khung
def _st_world(ct: str) -> W:
    w = W()
    w.camp("C9", "M2", ct).ag("C9", "A9", name="broad group", sm=True)
    w.kw("C9", "A9", "K93", "vocab", 1.0, mt="BROAD", d14=(5, 10, 1, 500))
    w.st_row("C9", "A9", "K93", "vocab", "BROAD", "vocab", "TARGETED", 2, 4, 1)
    w.st_row("C9", "A9", "K93", "vocab", "BROAD", "vocab games", "TARGETED", 8, 10, 1)      # S3: lệch term
    w.st_row("C9", "A9", "K93", "vocab", "BROAD", "junk words", "TARGETED", 20, 30, 0)      # S2: phí
    w.st_row("C9", "A9", None, None, None, "auto term", "AUTO", 30, 40, 1)                 # S4: Search Match đắt
    return w


def _s_rules(acts: list, cid: str) -> set:
    return {a.rule_id for a in acts if a.entity.campaign_id == cid}


def _structure(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import policy as P, structure
    al = mk_alloc(experiment_cap=3000.0)
    got = _s_rules(structure.plan_structure(_st_world("GENERIC").facts(), al, GREEN, [], ls(), M.Memory(), b,
                                            mk_ctx()), "C9")
    h.check("UNKNOWN đối chứng: camp GENERIC → S2 negative + S3 Broad→Exact + S4 tắt Search Match",
            {R.S2_NEGATIVE, R.S3_MATCH_TYPE, R.S4_SEARCH_MATCH} <= got, str(sorted(r.value for r in got)))
    sk: list = []
    acts = structure.plan_structure(_st_world("UNKNOWN").facts(), al, GREEN, [], ls(), M.Memory(), b, mk_ctx(),
                                    skipped=sk)
    h.check("UNKNOWN: không S2 / S3 / S4 (hay luật đổi khung nào) trên camp chưa phân loại",
            not _s_rules(acts, "C9"), str([(a.rule_id.value, a.entity.key()) for a in acts]))
    rules = {s["reason_vi"].split(":", 1)[0] for s in sk if s.get("rule_id") == R.R0_FREEZE.value
             and "chưa phân loại" in s.get("reason_vi", "")}
    h.check("UNKNOWN: chốt structure.commit ghi lý do theo từng luật (S2/S3/S4)",
            {"S2_NEGATIVE", "S3_MATCH_TYPE", "S4_SEARCH_MATCH"} <= rules, str(sorted(rules)))
    # hai nguồn: dòng search term mang ctype GENERIC (phân loại trôi) nhưng camp trong facts UNKNOWN → vẫn không đụng
    w = _st_world("UNKNOWN")
    for r in w.st:
        r["ctype"] = "GENERIC"
    acts = structure.plan_structure(w.facts(), al, GREEN, [], ls(), M.Memory(), b, mk_ctx())
    h.check("UNKNOWN: search term ghi ô GENERIC nhưng camp trong facts UNKNOWN → không negative (hai nguồn)",
            not _s_rules(acts, "C9"), str([(a.rule_id.value, a.cell) for a in acts if a.entity.campaign_id == "C9"]))
    # S9: bật lại từ khoá máy đã dừng (chiều tăng) trên camp nay chưa phân loại → không
    def s9_world(ct: str) -> W:
        w = W().camp("C9", "M2", ct).ag("C9", "A9")
        w.kw("C9", "A9", "K95", "paused one", 1.0, status="PAUSED")
        return w
    led = ls([{"action_id": "AS-ZZ-20261020-01", "rule_id": "R1_BRAKE",
               "entity": {"kind": "KEYWORD", "campaign_id": "C9", "adgroup_id": "A9", "keyword_id": "K95"},
               "field": "status", "op": "SET", "before": "ENABLED", "after": "PAUSED", "direction": "DOWN",
               "cell": "M2|GENERIC", "state": "VERIFIED", "executed_at": (NOW - timedelta(days=15)).isoformat()}])
    got = _s_rules(structure.plan_structure(s9_world("GENERIC").facts(), al, GREEN, [], led, M.Memory(), b,
                                            mk_ctx()), "C9")
    h.check("UNKNOWN đối chứng: camp GENERIC → S9 bật lại từ khoá máy dừng 15 ngày", R.S9_REENABLE in got,
            str(sorted(r.value for r in got)))
    got = _s_rules(structure.plan_structure(s9_world("UNKNOWN").facts(), al, GREEN, [], led, M.Memory(), b,
                                            mk_ctx()), "C9")
    h.check("UNKNOWN: không S9 bật lại trên camp chưa phân loại", R.S9_REENABLE not in got,
            str(sorted(r.value for r in got)))
    # S5: thị trường còn camp chưa phân loại (kể cả đang tạm dừng) → không mở camp mới, cảnh báo thay vào.
    # Bản gộp 14/11/2026: S5 v3 là bộ dựng khuôn, chỉ chạy ở thị trường opt-in control.structure (SPEC v3 §C.5) → dùng
    # bundle có khối structure (M2 bật dựng khuôn, khuôn đòi BRAND) như ca S5 của nhóm decide.
    from asa_autopilot._selftests.selftest_decide import _struct_bundle
    b5 = _struct_bundle(b)

    def s5(extra: Any) -> tuple[list, list]:
        w = struct_world()
        if extra:
            extra(w)
        sk2: list = []
        acts2 = structure.plan_structure(w.facts(), al, GREEN, [], ls(), M.Memory(), b5, mk_ctx(), skipped=sk2)
        return [a for a in acts2 if a.rule_id == R.S5_NEW_CAMPAIGN], sk2
    base, _ = s5(None)
    h.check("UNKNOWN đối chứng: M2 thiếu Brand → S5 mở camp M2 Brand",
            any(a.entity.kind == K.CAMPAIGN and a.op == M.Op.CREATE and a.cell == "M2|BRAND" for a in base))
    for label, st in (("đang bật", "ENABLED"), ("đang tạm dừng", "PAUSED")):
        got5, sk = s5(lambda w, st=st: w.camp("C7", "M2", "UNKNOWN", name="M2_ZZ_misc", status=st))
        al5 = [x for x in P.unclassified_alerts(sk) if x["subject"] == "unclassified_s5|M2"]
        h.check(f"S5: M2 có camp chưa phân loại {label} → KHÔNG mở camp mới (fail-closed)",
                not any(a.cell and a.cell.startswith("M2|") for a in got5), str([(a.cell, a.op) for a in got5]))
        h.check(f"S5: M2 có camp chưa phân loại {label} → dòng việc người + cảnh báo nêu tên camp",
                len(al5) == 1 and "M2_ZZ_misc" in al5[0]["text"] and al5[0]["urgent"] is False
                and any(s.get("rule_id") == R.S5_NEW_CAMPAIGN.value and s.get("manual") for s in sk), str(al5))
