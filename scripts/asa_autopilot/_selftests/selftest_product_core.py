"""selftest nhóm "product_core": ĐẶC TÍNH CỐT LÕI sản phẩm trong ASA Autopilot (SPEC v2 §A, rep_38 §4.2).

Phủ: nạp vào Bundle + băm chung với control + thiếu/sai file → SHADOW kèm lý do (không ConfigError); guard
G31_PRODUCT_CORE (dừng/negative/dừng camp-ad group làm độ phủ < min, sàn bid cốt lõi áp cả luật phanh, fail-closed
khi thiếu core, cặp S1, lệnh trước trong kế hoạch, luật hoàn, lệnh người); policy (R1 → hạ bid về sàn, R3/R6 kẹp
sàn cốt lõi, Q_REVERT không dừng độ phủ duy nhất); structure (S2 bỏ term cốt lõi, S6 giữ camp độ phủ duy nhất +
đề xuất MANUAL, S1 chặn chữ cấm, thiếu core → không hái); CORE_UNFUNDABLE + đề xuất kpi_cpi_by_market; mục báo cáo
"Keyword cốt lõi". Sản phẩm giả ZZ, thị trường M1/M2, gốc repo giả — không mạng, không ghi gì thật."""
from __future__ import annotations

import copy
import json
import os
from dataclasses import replace
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402
from asa_autopilot._selftests import selftest_decide as SD  # noqa: E402

K = M.EntityKind
R = M.RuleId
G31 = M.GuardId.G31_PRODUCT_CORE
CORE = fakes.CORE_TERM
CELL = "M1|GENERIC"


# ----------------------------------------------------------------------------------------------- dựng
def _world(two_core: bool = False, core_cpt: float = 0.5) -> tuple[SD.W, str, str]:
    """C1 (M1 Generic): A1 có keyword cốt lõi + 1 keyword thường; tuỳ chọn keyword cốt lõi thứ hai ở C7/A7."""
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    taps = 40
    kc = w.kw("C1", "A1", "K1", CORE, 1.0, d14=(core_cpt * taps, taps, 10, 2000))
    kn = w.kw("C1", "A1", "K2", "plain words", 1.0, d14=(20, 40, 14, 2000))
    if two_core:
        w.camp("C7", "M1", "GENERIC").ag("C7", "A7")
        w.kw("C7", "A7", "K7", CORE + " pro", 1.0, d14=(20, 40, 14, 2000))
    return w, kc, kn


def _bundle(fr, core=True, **ctl) -> M.Bundle:
    b = SD.mk_bundle(fr)
    if not core:
        b = replace(b, core=None, core_reason="thiếu file products/ZZ/…/product_core.json")
    if ctl:
        b = replace(b, control={**b.control, **ctl})
    return b


def _gctx(b, f, plan=(), memory=None):
    from asa_autopilot.guards import GuardContext
    from asa_autopilot._selftests import selftest_guards as SG
    return GuardContext(bundle=b, ctx=SD.mk_ctx(), facts=f, alloc=SD.mk_alloc(), quality=SD.GREEN,
                        ledger_state=SG._ledger(), memory=memory or M.Memory(), siblings=SG._siblings(),
                        today_counts={"by_entity": {}, "numeric": 0, "by_rule": {}, "total": 0}, org_count=0,
                        approvals={}, runner_ok=True, worktree_ok=True, plan_actions=list(plan),
                        live_fetched_at=SD.NOW, kill_file=Path(os.environ["CLAUDE_PROJECT_DIR"]) / "KILL")


def _act(rule, ref, fld, before, after, direction, cell=CELL, op=M.Op.SET, aid="AS-ZZ-20261107-01", **kw) -> M.Action:
    a = M.Action(action_id=aid, product=fakes.FAKE_CODE, rule_id=rule, entity=ref, field=fld, op=op, before=before,
                 after=after, direction=direction, cell=cell, **kw)
    return a


def _kref(kid="K1", text=CORE, cid="C1", ag="A1"):
    return M.EntityRef(K.KEYWORD, cid, ag, kid, text, "EXACT")


def _g31(b, f, a, plan=(), memory=None) -> M.GuardResult:
    from asa_autopilot import guards as GD
    res = GD.g31_product_core(a, _gctx(b, f, plan, memory), M.Phase.PLAN, None)
    return res


def _passed(a: M.Action) -> M.Action:
    a.guards = [M.GuardResult(g, M.GuardOutcome.PASS, "") for g in M.GuardId]
    return a


# ----------------------------------------------------------------------------------------------- phép thử
def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("product_core")
    with fakes.fake_root(tmp / "root") as fr:
        _load(h, fr)
        _brand_portfolio(h, fr)
        _guard(h, fr)
        _policy(h, fr)
        _structure(h, fr)
        _report(h, fr)
    return h.result()


def _load(h: Harness, fr) -> None:
    from asa_autopilot import config
    code = fakes.FAKE_CODE
    b = config.load_bundle(code, now=SD.NOW)
    h.check("nạp: Bundle.core có, status DRAFT, không lý do", b.core is not None and b.core_status == "DRAFT"
            and b.core_reason == "", b.core_reason)
    act = SimpleNamespace(activations=[{"seq": 1, "hashes": dict(b.hashes)}], kills=[], killed=False,
                          kill_reason="", memory={}, approvals={}, actions={})
    h.check("nạp: 4 mã băm khớp + core hợp lệ → LIVE",
            config.load_bundle(code, now=SD.NOW, ledger_state=act).mode == M.Mode.LIVE)
    cp = fakes.core_path(code, fr.root)
    good = cp.read_text(encoding="utf-8")
    core2 = fakes.sample_core(code)
    core2["_sources"] = ["selftest — đổi nguồn"]
    fr.write_json(cp, core2)
    b2 = config.load_bundle(code, now=SD.NOW, ledger_state=act)
    h.check("băm: sửa product_core → mã băm control đổi → về SHADOW",
            b2.hashes["control"] != b.hashes["control"] and b2.mode == M.Mode.SHADOW and b2.core is not None)
    bad = fakes.sample_core(code)
    bad["protected_keywords"][0]["markets"] = []                 # thiếu thị trường → lỗi validate (mẫu khớp tên đối thủ
    #                                                               chỉ còn là CẢNH BÁO — lúc chạy tên đó tự bị trừ)
    fr.write_json(cp, bad)
    b3 = config.load_bundle(code, now=SD.NOW, ledger_state=SimpleNamespace(
        activations=[{"seq": 1, "hashes": dict(config.load_bundle(code, now=SD.NOW).hashes)}], kills=[],
        killed=False, kill_reason="", memory={}, approvals={}, actions={}))
    h.check("sai nội dung (keyword bảo vệ không có thị trường) → core None + lý do + SHADOW dù 4 mã băm khớp",
            b3.core is None and "markets" in b3.core_reason and b3.mode == M.Mode.SHADOW, b3.core_reason)
    cp.write_text("{ hỏng", encoding="utf-8")
    b4 = config.load_bundle(code, now=SD.NOW)
    h.check("JSON hỏng → không ConfigError, core None, lý do nêu JSON", b4.core is None and "JSON" in b4.core_reason,
            b4.core_reason)
    cp.unlink()
    b5 = config.load_bundle(code, now=SD.NOW)
    h.check("thiếu file → core None, lý do 'thiếu file', mã băm control khác bản có file",
            b5.core is None and "thiếu file" in b5.core_reason and b5.hashes["control"] != b.hashes["control"],
            b5.core_reason)
    cp.write_text(good, encoding="utf-8")
    b6 = config.load_bundle(code, now=SD.NOW)
    h.check("trả file về → mã băm control trở lại như cũ (băm tái lập được)", b6.hashes["control"] == b.hashes["control"])


def _brand_portfolio(h: Harness, fr) -> None:
    """Hồi quy (đồng bộ UAC): mã băm control băm CHUNG các khoá asa_portfolio mà bộ trừ tên đối thủ/app anh em của
    product_core đọc; thiếu/hỏng/trống → core không dùng được (fail-closed: SHADOW + G31 chặn gỡ/giảm), không âm thầm
    đếm keyword đối thủ vào độ phủ cốt lõi."""
    from asa_autopilot import config
    code = fakes.FAKE_CODE
    pf_path = fr.root / "config" / "asa_portfolio.json"
    good = fakes.sample_asa_portfolio()
    fr.write_json(pf_path, good)
    b = config.load_bundle(code, now=SD.NOW)
    act = SimpleNamespace(activations=[{"seq": 1, "hashes": dict(b.hashes)}], kills=[], killed=False,
                          kill_reason="", memory={}, approvals={}, actions={})
    h.check("portfolio: tiền đề — core dùng được, 4 mã băm khớp → LIVE",
            b.core is not None and config.load_bundle(code, now=SD.NOW, ledger_state=act).mode == M.Mode.LIVE,
            b.core_reason)
    try:
        pf = copy.deepcopy(good)
        pf["rival_brand_terms"] = "rivalco|rivalnew"
        fr.write_json(pf_path, pf)
        b1 = config.load_bundle(code, now=SD.NOW, ledger_state=act)
        h.check("portfolio: thêm một tên đối thủ → mã băm control đổi → về SHADOW",
                b1.hashes["control"] != b.hashes["control"] and b1.mode == M.Mode.SHADOW and b1.core is not None)
        pf = copy.deepcopy(good)
        pf["sibling_brand_aliases"] = {}
        fr.write_json(pf_path, pf)
        b1b = config.load_bundle(code, now=SD.NOW, ledger_state=act)
        h.check("portfolio: bỏ app anh em → mã băm control đổi → về SHADOW",
                b1b.hashes["control"] != b.hashes["control"] and b1b.mode == M.Mode.SHADOW)
        pf = copy.deepcopy(good)
        pf["_note_khac"] = "khoá không thuộc bộ trừ tên brand"
        pf["apps"] = {"ZZ": "bất kỳ"}
        fr.write_json(pf_path, pf)
        b2 = config.load_bundle(code, now=SD.NOW, ledger_state=act)
        h.check("portfolio: đổi khoá KHÁC (ngoài bộ trừ tên brand) → mã băm control không đổi, vẫn LIVE",
                b2.hashes["control"] == b.hashes["control"] and b2.mode == M.Mode.LIVE)
        pf_path.unlink()
        b3 = config.load_bundle(code, now=SD.NOW, ledger_state=act)
        h.check("portfolio: THIẾU file → core None (fail-closed) + lý do nêu asa_portfolio + mã băm đổi + SHADOW",
                b3.core is None and "asa_portfolio" in b3.core_reason and b3.hashes["control"] != b.hashes["control"]
                and b3.mode == M.Mode.SHADOW, b3.core_reason)
        # Thế giới có keyword cốt lõi thứ hai MANG TÊN ĐỐI THỦ: bộ trừ đúng → không tính vào độ phủ → dừng K1 BLOCK.
        # Trước vá: thiếu portfolio → bộ trừ rỗng → keyword đối thủ được đếm → G31 PASS (âm thầm nới).
        w, _kc, _kn = _world()
        w.camp("C7", "M1", "GENERIC").ag("C7", "A7")
        w.kw("C7", "A7", "K7", "rivalco " + CORE, 1.0, d14=(20, 40, 14, 2000))
        facts = w.facts()
        pause = _act(R.R1_BRAKE, _kref(), M.Field.STATUS, "ENABLED", "PAUSED", M.Direction.DOWN)
        r_ok = _g31(_bundle(fr), facts, pause)
        h.check("portfolio: tiền đề — keyword mang tên đối thủ KHÔNG tính vào độ phủ → dừng K1 BLOCK",
                r_ok.outcome == M.GuardOutcome.BLOCK, r_ok.detail)
        r_miss = _g31(replace(_bundle(fr), core=b3.core, core_reason=b3.core_reason), facts, pause)
        h.check("portfolio: THIẾU file → G31 vẫn chặn dừng keyword cốt lõi (không âm thầm đếm keyword đối thủ)",
                r_miss.outcome == M.GuardOutcome.BLOCK and "asa_portfolio" in r_miss.detail, r_miss.detail)
        pf_path.write_text("{ hỏng", encoding="utf-8")
        b4 = config.load_bundle(code, now=SD.NOW, ledger_state=act)
        h.check("portfolio: JSON hỏng → core None + SHADOW + mã băm khác bản tốt",
                b4.core is None and b4.mode == M.Mode.SHADOW and b4.hashes["control"] != b.hashes["control"],
                b4.core_reason)
        fr.write_json(pf_path, {"owner_brand_aliases": dict(good["owner_brand_aliases"])})
        b5 = config.load_bundle(code, now=SD.NOW, ledger_state=act)
        h.check("portfolio: không có tên đối thủ/app anh em nào (bộ trừ rỗng) → core None + lý do 'thiếu hoặc trống'",
                b5.core is None and "thiếu hoặc trống" in b5.core_reason and b5.mode == M.Mode.SHADOW, b5.core_reason)
    finally:
        fr.write_json(pf_path, good)
    b6 = config.load_bundle(code, now=SD.NOW)
    h.check("portfolio: trả file về → core dùng lại được + mã băm control như cũ",
            b6.core is not None and b6.hashes["control"] == b.hashes["control"])
    h.check("combine_control_hash: brand_sha None → cách băm cũ; có brand_sha → khác",
            config.combine_control_hash("x", "y") == config.combine_control_hash("x", "y", None)
            and config.combine_control_hash("x", "y", "z") != config.combine_control_hash("x", "y"))


def _guard(h: Harness, fr) -> None:
    b = _bundle(fr)
    w, kc, kn = _world()
    f = w.facts()
    pause = lambda kid="K1", text=CORE, rule=R.R1_BRAKE, **kw: _act(  # noqa: E731
        rule, _kref(kid, text), M.Field.STATUS, "ENABLED", "PAUSED", M.Direction.DOWN, **kw)
    r = _g31(b, f, pause())
    h.check("G31 dừng keyword cốt lõi DUY NHẤT ở M1 → BLOCK", r.outcome == M.GuardOutcome.BLOCK
            and "core-xx-dict" in r.detail, r.detail)
    r = _g31(b, f, pause("K2", "plain words"))
    h.check("G31 dừng keyword thường → PASS", r.outcome == M.GuardOutcome.PASS, r.detail)
    w2, _, _ = _world(two_core=True)
    f2 = w2.facts()
    r = _g31(b, f2, pause())
    h.check("G31 còn keyword cốt lõi thứ hai đang chạy → dừng một cái PASS", r.outcome == M.GuardOutcome.PASS, r.detail)
    prior = _passed(_act(R.R1_BRAKE, _kref("K7", CORE + " pro", "C7", "A7"), M.Field.STATUS, "ENABLED", "PAUSED",
                         M.Direction.DOWN, aid="AS-ZZ-20261107-09"))
    r = _g31(b, f2, pause(), plan=[prior])
    h.check("G31 lệnh dừng trước trong kế hoạch đã gỡ cái kia → lệnh sau BLOCK", r.outcome == M.GuardOutcome.BLOCK,
            r.detail)
    camp = _act(R.S6_PAUSE_LOSER, M.EntityRef(K.CAMPAIGN, "C1"), M.Field.STATUS, "ENABLED", "PAUSED", M.Direction.DOWN)
    r = _g31(b, f, camp)
    h.check("G31 dừng camp chứa độ phủ cốt lõi duy nhất → BLOCK", r.outcome == M.GuardOutcome.BLOCK, r.detail)
    agp = _act(R.S6_PAUSE_LOSER, M.EntityRef(K.ADGROUP, "C1", "A1"), M.Field.STATUS, "ENABLED", "PAUSED",
               M.Direction.DOWN)
    h.check("G31 dừng ad group chứa độ phủ cốt lõi duy nhất → BLOCK",
            _g31(b, f, agp).outcome == M.GuardOutcome.BLOCK)
    budget = _act(R.R7_PACING, M.EntityRef(K.CAMPAIGN, "C1"), M.Field.DAILY_BUDGET, 100.0, 80.0, M.Direction.DOWN)
    r = _g31(b, f, budget)
    h.check("G31 cắt ngân sách camp → n/a (PASS)", r.outcome == M.GuardOutcome.PASS and r.detail.startswith("n/a"),
            r.detail)
    neg = _act(R.S2_NEGATIVE, M.EntityRef(K.NEGATIVE, "C9", None, None, CORE, "EXACT"), M.Field.EXISTENCE, None, None,
               M.Direction.DOWN, op=M.Op.CREATE, create_payload={"text": CORE, "matchType": "EXACT"})
    r = _g31(b, f, neg)
    h.check("G31 negative trùng keyword cốt lõi (never: negative) → BLOCK", r.outcome == M.GuardOutcome.BLOCK
            and "cấm negative" in r.detail, r.detail)
    kw_new = _act(R.S1_HARVEST, M.EntityRef(K.KEYWORD, "C1", "A1", None, CORE + " app", "EXACT"), M.Field.EXISTENCE,
                  None, None, M.Direction.UP, op=M.Op.CREATE, aid="AS-ZZ-20261107-05", group_id="S1-M1-x",
                  group_seq=0, create_payload={"text": CORE + " app", "matchType": "EXACT", "bidAmount": 0.5})
    neg_pair = _act(R.S1_HARVEST, M.EntityRef(K.NEGATIVE, "C9", None, None, CORE + " app", "EXACT"),
                    M.Field.EXISTENCE, None, None, M.Direction.DOWN, op=M.Op.CREATE, aid="AS-ZZ-20261107-06",
                    group_id="S1-M1-x", group_seq=1, create_payload={"text": CORE + " app", "matchType": "EXACT"})
    r = _g31(b, f, neg_pair, plan=[_passed(kw_new)])
    h.check("G31 negative S1 đi cặp keyword Exact cùng chữ cùng thị trường → PASS (độ phủ dời sang Exact)",
            r.outcome == M.GuardOutcome.PASS, r.detail)
    neg_alone = replace(neg_pair, group_id="S1-M1-y")
    h.check("G31 negative S1 KHÔNG có keyword cặp → BLOCK", _g31(b, f, neg_alone).outcome == M.GuardOutcome.BLOCK)
    # ---- sàn bid cốt lõi (CPT 28 ngày = 0,5 → sàn 0,5): áp CẢ luật phanh
    down = lambda after, rule=R.R3_REPAIR, kid="K1", text=CORE: _act(  # noqa: E731
        rule, _kref(kid, text), M.Field.BID, 1.0, after, M.Direction.DOWN)
    r = _g31(b, f, down(0.45))
    h.check("G31 R3 hạ bid keyword cốt lõi xuống dưới sàn cốt lõi (0,45 < 0,50) → BLOCK (luật phanh không miễn)",
            r.outcome == M.GuardOutcome.BLOCK and "sàn cốt lõi" in r.detail, r.detail)
    h.check("G31 R6 hạ bid về đúng sàn 0,50 → PASS", _g31(b, f, down(0.50, R.R6_SQUEEZE)).outcome == M.GuardOutcome.PASS)
    h.check("G31 hạ bid keyword THƯỜNG dưới mọi sàn → PASS",
            _g31(b, f, down(0.10, R.R3_REPAIR, "K2", "plain words")).outcome == M.GuardOutcome.PASS)
    h.check("G31 luật hoàn (W_REVERT) trả bid về mức cũ dưới sàn → PASS (miễn sàn)",
            _g31(b, f, down(0.40, R.W_REVERT)).outcome == M.GuardOutcome.PASS)
    up = _act(R.R5_SCALE, _kref(), M.Field.BID, 1.0, 1.1, M.Direction.UP)
    h.check("G31 tăng bid → n/a", _g31(b, f, up).detail.startswith("n/a"))
    # ---- KPI thị trường thấp: sàn cốt lõi 0,50 > trần cứng 0,30 → sàn kẹp ở trần, nêu CORE_UNFUNDABLE
    bl = _bundle(fr, kpi_cpi_by_market={"M1": 0.30})
    r = _g31(bl, f, down(0.25))
    h.check("G31 sàn cốt lõi > trần cứng: hạ dưới trần 0,30 → BLOCK kèm CORE_UNFUNDABLE",
            r.outcome == M.GuardOutcome.BLOCK and "CORE_UNFUNDABLE" in r.detail, r.detail)
    h.check("G31 sàn cốt lõi > trần cứng: hạ về 0,30 (trần) → PASS", _g31(bl, f, down(0.30)).outcome
            == M.GuardOutcome.PASS)
    # ---- thiếu core: fail-closed với gỡ/giảm từ khoá, lệnh khác không ảnh hưởng
    bn = _bundle(fr, core=False)
    r = _g31(bn, f, pause("K2", "plain words"))
    h.check("G31 thiếu core: dừng keyword (kể cả thường) → BLOCK nêu lý do", r.outcome == M.GuardOutcome.BLOCK
            and "product_core" in r.detail, r.detail)
    h.check("G31 thiếu core: hạ bid keyword → BLOCK",
            _g31(bn, f, down(0.9, R.R3_REPAIR, "K2", "plain words")).outcome == M.GuardOutcome.BLOCK)
    h.check("G31 thiếu core: negative → BLOCK", _g31(bn, f, neg).outcome == M.GuardOutcome.BLOCK)
    h.check("G31 thiếu core: cắt ngân sách → PASS", _g31(bn, f, budget).outcome == M.GuardOutcome.PASS)
    h.check("G31 thiếu core: tăng bid → PASS", _g31(bn, f, up).outcome == M.GuardOutcome.PASS)
    h.check("G31 thiếu core: luật hoàn bid → PASS", _g31(bn, f, down(0.9, R.W_REVERT)).outcome == M.GuardOutcome.PASS)
    h.check("G31 lệnh người (DUNG HOAN) dừng keyword cốt lõi → n/a",
            _g31(b, f, pause(rule=R.CMD_REVERT)).detail.startswith("n/a"))
    # ---- chủ đề: keyword 'dictionary' KHÔNG thuộc luật bảo vệ nhưng là độ phủ chủ đề duy nhất ở M2
    wt = SD.W()
    wt.camp("C2", "M2", "GENERIC").ag("C2", "A2")
    wt.kw("C2", "A2", "K5", "dictionary words", 1.0, d14=(10, 20, 5, 500))
    wt.kw("C2", "A2", "K6", "plain words", 1.0, d14=(10, 20, 5, 500))
    ft = wt.facts()
    r = _g31(b, ft, _act(R.R1_BRAKE, _kref("K5", "dictionary words", "C2", "A2"), M.Field.STATUS, "ENABLED", "PAUSED",
                         M.Direction.DOWN, cell="M2|GENERIC"))
    h.check("G31 dừng keyword mang chủ đề cốt lõi duy nhất của thị trường → BLOCK (chủ đề)",
            r.outcome == M.GuardOutcome.BLOCK and "chủ đề" in r.detail, r.detail)
    # ---- đủ 33 guard qua check(): G31 cuối nhóm G01–G31 (sau đó G32 / G33 của SPEC v3)
    from asa_autopilot import guards as GD
    res = GD.check(pause(), _gctx(b, f), M.Phase.PLAN)
    h.check("check() trả 33 kết quả, G31 ở vị trí 31 và BLOCK lệnh dừng keyword cốt lõi duy nhất",
            len(res) == 33 and res[30].gid == G31 and res[30].outcome == M.GuardOutcome.BLOCK)


def _policy(h: Harness, fr) -> None:
    from asa_autopilot import policy
    b = _bundle(fr)
    # ---- R1 trên keyword cốt lõi duy nhất: hạ bid về sàn, không dừng
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K2", "plain words", 1.0, d14=(20, 40, 14, 2000))
    kc = w.kw("C1", "A1", "K1", CORE, 1.0, d14=(7, 14, 0, 300))       # CPT 0,5 → sàn cốt lõi 0,50
    skipped: list = []
    acts = SD.by_key(SD.plan(w, b, skipped=skipped))
    a = acts.get(kc)
    h.check("R1 keyword cốt lõi duy nhất → HẠ BID (không dừng), bước ≤ trần bước, ≥ sàn 0,50",
            a is not None and a.rule_id == R.R1_BRAKE and a.field == M.Field.BID and a.after >= 0.5
            and a.after < 1.0 and a.evidence.get("core_keep") is True, str(a and (a.field, a.after)))
    from asa_autopilot import guards as GD
    h.check("R1 hạ bid về sàn qua G31", a is not None and GD.g31_product_core(a, _gctx(b, w.facts()), M.Phase.PLAN,
                                                                            None).outcome == M.GuardOutcome.PASS)
    # ---- hồi quy (phản biện A): keyword brand chủ chứa cụm cốt lõi KHÔNG được tính là độ phủ của keyword chung
    wb = SD.W()
    wb.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    wb.kw("C1", "A1", "K2", "plain words", 1.0, d14=(20, 40, 14, 2000))
    kcb = wb.kw("C1", "A1", "K1", CORE, 1.0, d14=(7, 14, 0, 300))
    wb.camp("C8", "M1", "BRAND").ag("C8", "A8")
    wb.kw("C8", "A8", "K8", "zzapp " + CORE, 1.0, d14=(20, 40, 14, 2000))
    ab = SD.by_key(SD.plan(wb, b)).get(kcb)
    h.check("R1 keyword cốt lõi chung + keyword brand chủ 'zzapp <cụm cốt lõi>' đang bật → vẫn HẠ BID, không dừng",
            ab is not None and ab.rule_id == R.R1_BRAKE and ab.field == M.Field.BID, str(ab and (ab.field, ab.after)))
    pz = _act(R.R1_BRAKE, _kref("K1", CORE), M.Field.STATUS, "ENABLED", "PAUSED", M.Direction.DOWN)
    rz = GD.g31_product_core(pz, _gctx(b, wb.facts()), M.Phase.PLAN, None)
    h.check("G31 dừng keyword cốt lõi chung cuối cùng khi chỉ còn keyword brand chủ → BLOCK",
            rz.outcome == M.GuardOutcome.BLOCK, rz.detail)
    w.ents[kc].bid = 0.5
    skipped = []
    acts = SD.by_key(SD.plan(w, b, skipped=skipped))
    h.check("R1 keyword cốt lõi bid đã ở sàn → không lệnh, ghi 'cân nhắc' core=True",
            kc not in acts and any(s.get("core") and s.get("entity_key") == kc for s in skipped), str(skipped))
    # keyword thường vẫn bị R1 dừng như cũ
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K2", "plain words", 1.0, d14=(20, 40, 14, 2000))
    k3 = w.kw("C1", "A1", "K3", "zero", 1.0, d14=(7, 14, 0, 300))
    a = SD.by_key(SD.plan(w, b)).get(k3)
    h.check("R1 keyword thường vẫn PAUSED", a is not None and a.after == "PAUSED")
    # còn keyword cốt lõi khác đang chạy → R1 dừng bình thường
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K2", "plain words", 1.0, d14=(20, 40, 14, 2000))
    w.kw("C1", "A1", "K7", CORE + " pro", 1.0, d14=(20, 40, 14, 2000))
    kc = w.kw("C1", "A1", "K1", CORE, 1.0, d14=(7, 14, 0, 300))
    a = SD.by_key(SD.plan(w, b)).get(kc)
    h.check("R1 keyword cốt lõi KHÔNG phải duy nhất → vẫn PAUSED", a is not None and a.after == "PAUSED",
            str(a and a.after))
    # ---- R3 bị kẹp ở sàn cốt lõi (CPT 28 ngày 0,95 → sàn 0,95; R3 −15% sẽ ra 0,85)
    w = SD.base_world()
    k1 = w.kw("C1", "A1", "K1", CORE, 1.0, d14=(38, 40, 10, 2000))
    a = SD.by_key(SD.plan(w, b)).get(k1)
    h.check("R3 trên keyword cốt lõi kẹp ở sàn cốt lõi 0,95 (không về 0,85)", a is not None and a.after == 0.95,
            str(a and a.after))
    w = SD.base_world()
    k1 = w.kw("C1", "A1", "K1", CORE, 0.96, d14=(38, 40, 10, 2000))
    h.check("R3 khi bid đã sát sàn cốt lõi (bước < 1 xu) → không lệnh", (lambda a: a is None or a.after >= 0.95)(
        SD.by_key(SD.plan(w, b)).get(k1)))
    w = SD.base_world()
    k1 = w.kw("C1", "A1", "K1", "alpha", 1.0, d14=(38, 40, 10, 2000))
    a = SD.by_key(SD.plan(w, b)).get(k1)
    h.check("R3 keyword thường vẫn −15% (0,85)", a is not None and a.after == 0.85, str(a and a.after))
    # ---- Q_REVERT: keyword cốt lõi duy nhất do máy tạo trong tuần ĐỎ → không dừng
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K2", "plain words", 1.0, d14=(20, 40, 14, 2000))
    w.kw("C1", "A1", "KN", CORE, 0.5, d14=(5, 10, 2, 200))
    red = {"M1": {"state": M.QualityState.RED, "week": "2026-W44", "assessed_at": SD.NOW.isoformat()},
           "M2": {"state": M.QualityState.GREEN}}
    created = {"action_id": "AS-ZZ-20261105-01", "rule_id": "S1_HARVEST", "op": "CREATE", "field": "existence",
               "direction": "UP", "cell": CELL, "state": "EXECUTED", "created_id": "KN",
               "entity": {"kind": "KEYWORD", "campaign_id": "C1", "adgroup_id": "A1", "text": CORE,
                          "match_type": "EXACT"}, "executed_at": (SD.NOW - timedelta(days=2)).isoformat(),
               "month_spend_delta": 10.0}
    skipped = []
    acts = SD.plan(w, b, quality=red, ledger=SD.ls([created]), skipped=skipped)
    h.check("Q_REVERT không dừng keyword cốt lõi duy nhất (ghi cân nhắc core=True)",
            not any(x.rule_id == R.Q_REVERT for x in acts)
            and any(s.get("core") and s.get("rule_id") == R.Q_REVERT.value for s in skipped),
            str([(x.rule_id, x.entity.key()) for x in acts]) + str(skipped))


def _structure(h: Harness, fr) -> None:
    from asa_autopilot import structure
    b = _bundle(fr)
    # ---- S2: term cốt lõi chi mà 0 install → không negative
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "glyph", 1.0, d14=(10, 20, 8, 1000))
    w.st_row("C1", "A1", "K1", "glyph", "EXACT", CORE + " free", "TARGETED", 5, 25, 0)
    w.st_row("C1", "A1", "K1", "glyph", "EXACT", "free games", "TARGETED", 5, 25, 0)
    skipped: list = []
    acts = structure.plan_structure(w.facts(), SD.mk_alloc(), SD.GREEN, [], SD.ls(), M.Memory(), b, SD.mk_ctx(),
                                    skipped=skipped)
    negs = [a.entity.text for a in acts if a.rule_id == R.S2_NEGATIVE]
    h.check("S2 bỏ term cốt lõi, vẫn negative term phí thường", "free games" in negs and CORE + " free" not in negs,
            str(negs))
    h.check("S2 ghi lý do keyword cốt lõi vào 'cân nhắc'", any(s.get("core") and s.get("rule_id") == "S2_NEGATIVE"
                                                               for s in skipped))
    # ---- S6: camp thua chứa độ phủ cốt lõi duy nhất → giữ + đề xuất MANUAL
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "glyph", 1.0, d14=(10, 20, 8, 1000))
    w.camp("C6", "M1", "COMPETITOR").ag("C6", "A6")
    w.kw("C6", "A6", "K6", CORE, 1.0, d14=(20, 40, 0.5, 1000))
    w.camp("C8", "M2", "COMPETITOR").ag("C8", "A8")
    w.kw("C8", "A8", "K8", "rival words", 1.0, d14=(20, 40, 0.5, 1000))
    w.camp("C9", "M2", "GENERIC").ag("C9", "A9")       # CPI thị trường M2 rẻ → C8 là ngoại lai (qua trần 30% ô)
    w.kw("C9", "A9", "K9", "glyph", 1.0, d14=(10, 20, 8, 1000))
    skipped = []
    acts = structure.plan_structure(w.facts(), SD.mk_alloc(cell_kpi={"M1|COMPETITOR": 2.0, "M2|COMPETITOR": 2.0,
                                                                     "M1|GENERIC": 2.0}),
                                    SD.GREEN, [], SD.ls(), M.Memory(), b, SD.mk_ctx(), skipped=skipped)
    s6 = {a.entity.key() for a in acts if a.rule_id == R.S6_PAUSE_LOSER}
    h.check("S6 không dừng camp giữ keyword cốt lõi duy nhất, vẫn dừng camp thua thường",
            "C:C6" not in s6 and "C:C8" in s6, str(s6))
    held = [s for s in skipped if s.get("core") and s.get("rule_id") == "S6_PAUSE_LOSER"]
    h.check("S6 giữ camp → dòng cân nhắc kèm đề xuất MANUAL cho người", held and "tách keyword cốt lõi"
            in held[0].get("manual", ""), str(held))
    # ---- S1: chữ cấm + thiếu core
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1", name="M1 exact")
    w.kw("C1", "A1", "K1", "glyph", 1.0, d14=(10, 20, 8, 1000))
    w.camp("C2", "M1", "DISCOVERY").ag("C2", "A2", name="search match", sm=True)
    w.st_row("C2", "A2", None, None, None, "learn words", "AUTO", 8, 16, 8)
    w.st_row("C2", "A2", None, None, None, fakes.CORE_FORBIDDEN + " words", "AUTO", 8, 16, 8)
    w.st_row("C2", "A2", None, None, None, CORE + " plus", "AUTO", 8, 16, 8)
    skipped = []
    acts = structure.plan_structure(w.facts(), SD.mk_alloc(experiment_cap=3000.0), SD.GREEN, [], SD.ls(),
                                    M.Memory(), b, SD.mk_ctx(), skipped=skipped)
    harv = {a.entity.text for a in acts if a.rule_id == R.S1_HARVEST and a.entity.kind == K.KEYWORD}
    h.check("S1 không hái term trúng chữ cấm, vẫn hái term thường",
            "learn words" in harv and fakes.CORE_FORBIDDEN + " words" not in harv, str(harv))
    pair = [a for a in acts if a.rule_id == R.S1_HARVEST and a.entity.text == CORE + " plus"]
    h.check("S1 hái term cốt lõi: cặp keyword Exact + negative Discovery vẫn lập (độ phủ dời sang Exact)",
            {a.entity.kind for a in pair} == {K.KEYWORD, K.NEGATIVE}, str([(a.entity.kind, a.group_seq) for a in pair]))
    bn = _bundle(fr, core=False)
    skipped = []
    acts = structure.plan_structure(w.facts(), SD.mk_alloc(experiment_cap=3000.0), SD.GREEN, [], SD.ls(),
                                    M.Memory(), bn, SD.mk_ctx(), skipped=skipped)
    h.check("S1 thiếu core → không hái (không kiểm được chữ cấm)", not any(a.rule_id == R.S1_HARVEST for a in acts)
            and any("thiếu đặc tính cốt lõi" in s.get("reason_vi", "") for s in skipped))


def _report(h: Harness, fr) -> None:
    from asa_autopilot import pcore as PCX, report
    w, kc, _ = _world(core_cpt=0.5)
    f = w.facts()
    b = _bundle(fr, kpi_cpi_by_market={"M1": 0.30})
    rep = PCX.assess(b, f, M.Memory(), SD.mk_alloc())
    u = (rep.get("unfundable") or [{}])[0]
    h.check("assess: sàn 0,50 > trần 0,30 → CORE_UNFUNDABLE M1, đề xuất KPI ≥ 0,50",
            rep["ok"] and u.get("market") == "M1" and u.get("need_kpi") == 0.5 and CORE in u.get("keywords", []),
            json.dumps(rep, ensure_ascii=False)[:300])
    h.check("assess: độ phủ M1 keyword cốt lõi 1 (tối thiểu 1), M2 0 → thiếu",
            rep["markets"]["M1"]["rules"]["core-xx-dict"] == {"n": 1, "min": 1}
            and any(g["market"] == "M2" for g in rep["gaps"]), str(rep["markets"]))
    al = PCX.alerts(rep)
    h.check("alerts: CORE_UNFUNDABLE nêu kpi_cpi_by_market.M1 và số kiểu Việt",
            al and al[0]["kind"] == "CORE_UNFUNDABLE" and "kpi_cpi_by_market.M1" in al[0]["text"]
            and "0,5" in al[0]["text"], str(al))
    run = {"product": "ZZ", "name": "Synthetic ZZ", "today": "2026-11-07", "as_of": "2026-11-05", "mode": "SHADOW",
           "kpi_cpi": 2.0, "budget_month": 3000.0, "alloc": {}, "cards": {}, "actions": [], "skipped": [
               {"entity_key": "C:C6", "rule_id": "S6_PAUSE_LOSER", "reason_vi": "S6_PAUSE_LOSER: không làm — x",
                "core": True, "manual": "tách keyword cốt lõi"}], "alerts": al, "product_core": rep}
    md = report.build_daily(run)
    text = md.get("markdown") or md.get("md") or json.dumps(md, ensure_ascii=False)
    h.check("báo cáo: có mục '1d. Keyword cốt lõi' + P1 khai KPI + dòng giữ lệnh kèm đề xuất",
            "## 1d. Keyword cốt lõi" in text and "Cần quyết (P1)" in text and "kpi_cpi_by_market.M1" in text
            and "tách keyword cốt lõi" in text, text[:400])
    h.check("báo cáo: không còn 'Cần quyết: Không' khi có P1 cốt lõi", "Cần quyết:** Không" not in text)
    missing = {"ok": False, "reason": "thiếu file products/ZZ/…/product_core.json", "markets": {}, "keywords": [],
               "unfundable": [], "gaps": []}
    md2 = report.build_daily(dict(run, product_core=missing, alerts=PCX.alerts(missing), skipped=[]))
    t2 = md2.get("markdown") or md2.get("md") or json.dumps(md2, ensure_ascii=False)
    h.check("báo cáo: core thiếu → P1 'không dùng được — máy chỉ SHADOW' + lý do", "chỉ SHADOW" in t2
            and "thiếu file" in t2, t2[:400])
    h.check("alerts: core thiếu → CORE_MISSING", PCX.alerts(missing)[0]["kind"] == "CORE_MISSING")
    _escalate(h, fr)


def _escalate(h: Harness, fr) -> None:
    """Phản biện v2 (F5 + correctness F3): keyword cốt lõi tốn quá mức → máy đưa bid về sàn (không dừng) + cảnh báo;
    có chi mà 0 install cũng là CPI vượt ngưỡng."""
    from asa_autopilot import pcore as PCX
    b = _bundle(fr)
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K2", "plain words", 1.0, d14=(24, 40, 14, 2000))
    kc = w.kw("C1", "A1", "K1", CORE, 2.0, d14=(24, 48, 4, 2000))      # CPI 6 = 3 × KPI 2, 50% chi ô
    acts = SD.plan(w, b, skipped=[])
    a = next((x for x in acts if x.entity.key() == kc), None)
    h.check("keyword cốt lõi CPI 3 × KPI, 50% chi ô, 4 install → hạ bid (không dừng), bậc phanh, có cờ nâng cấp",
            a is not None and a.field == M.Field.BID and a.after < a.before and a.rule_id == M.RuleId.R1_BRAKE
            and "CORE_CPI_ESCALATE" in ((a.evidence or {}).get("core_escalate") or []),
            str([(x.entity.key(), x.rule_id, x.field, x.before, x.after) for x in acts]))
    rep = PCX.assess(b, w.facts(), M.Memory(), SD.mk_alloc())
    al = [x for x in PCX.alerts(rep) if x["kind"] == "CORE_ESCALATE"]
    h.check("cảnh báo CORE_ESCALATE gửi kèm (không chỉ là cột báo cáo)", al and "KHÔNG dừng" in al[0]["text"], str(al))
    core = b.core
    h.check("chi > ngưỡng × KPI mà 0 install → CORE_CPI_ESCALATE (CPI vô cực không bị bỏ im)",
            "CORE_CPI_ESCALATE" in core.escalation(CORE, "M1", cpi=None, kpi=2.0, spend=300.0, installs=0)
            and "CORE_CPI_ESCALATE" not in core.escalation(CORE, "M1", cpi=None, kpi=2.0, spend=1.0, installs=0),
            str(core.escalation(CORE, "M1", cpi=None, kpi=2.0, spend=300.0, installs=0)))
