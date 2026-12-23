"""selftest_template — SPEC v3 §G.3 area `template` (gói A3): khuôn 5 nhóm × thị trường và các luật cấu trúc mới.

- Loại camp: khai báo thắng tên; camp máy tạo lấy loại từ sổ; MIXED chỉ giảm (post_classify) + là nguồn S10; A17 (§C.4.2
  mục 6 "A14 tên nói X, keyword nói Y") hạ camp tên sai về chỉ giảm.
- route_term: <đối thủ> <từ cốt lõi> → COMPETITOR; brand chủ → BRAND; anh em → bỏ; keyword bảo vệ chưa có ADVANTAGE →
  CATEGORY + hàng chờ; loại term BRAND khỏi phép chấm; nguồn hái = ad group Broad / Search Match ở mọi ô.
- Dựng khuôn: thứ tự ưu tiên; thiếu hạt giống → không dựng; Discovery 2 ad group + N1 (không negative brand chủ); chỗ
  giữ chỗ theo NHÃN qua executor (2 ad group, id khác nhau, thứ tự đảo vẫn đúng) + STRUCT_CREATED; người đã dừng camp
  loại T → không dựng lại; dựng lại sau thua trong 90 ngày → không.
- S12 chỉ tạm dừng bản trùng khi bản giữ có hiển thị. S10: tạo bản Exact → chờ settle_days → tạm dừng keyword / ad
  group / camp gốc; di trú ngân sách hạ gốc → đọc lại khớp → bật camp mới bằng đúng phần đã hạ, hạ lệch → không bật,
  không tiêu quỹ thử. S11: trần 50 / ngày; đồng bộ hai chiều (tạm dừng / bật lại negative).
- KILL còn thực thể máy tạo đang bật → P1. S8 có bước chép keyword + bật trong cùng nhóm (tắt bằng policy). C6. G28 /
  F1 khớp dài nhất.

Sản phẩm giả ZZ (anh em YY), thị trường M1/M2, gốc repo giả (fakes.fake_root), client / writer giả trong bộ nhớ."""
from __future__ import annotations

import copy
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Optional

import pandas as pd

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402
from asa_autopilot._selftests import selftest_decide as SD  # noqa: E402

K, R, CT = M.EntityKind, M.RuleId, M.CampaignType
NOW, AS_OF = SD.NOW, SD.AS_OF
ALL_REQ = {"BRAND": "required", "COMPETITOR": "required", "CATEGORY": "required", "ADVANTAGE": "required",
           "DISCOVERY": "required"}
M1_ALL = {"M1": {"allow_create": True, "allow_split": True, "allow_cross_negative": True}}


# ----------------------------------------------------------------------------------------------- dựng fixture
def _ctl(markets: Optional[dict] = None, template: Optional[dict] = None, competitor: Any = None,
         rebuild: bool = False) -> dict:
    c = fakes.sample_control()
    c["structure"] = {"markets": copy.deepcopy(markets if markets is not None else M1_ALL),
                      "template_default": dict(template or ALL_REQ),
                      "competitor_markets": [] if competitor is None else competitor,
                      "rebuild_after_human_pause": rebuild}
    return c


def _bundle(fr, *, policy: Optional[dict] = None, **ctl_kw: Any) -> M.Bundle:
    b = SD.mk_bundle(fr)
    b.control = _ctl(**ctl_kw)
    b.hashes = {"control": "c", "policy": "p", "engine": "h-engine", "approvers": "a"}
    if policy:
        b.policy = copy.deepcopy(b.policy)
        for path, v in policy.items():
            cur = b.policy
            parts = path.split(".")
            for p in parts[:-1]:
                cur = cur.setdefault(p, {})
            cur[parts[-1]] = v
    return b


def _plan(w: SD.W, b: M.Bundle, *, lines: Optional[list] = None, ledger: Any = None, alloc: Any = None,
          diags: Optional[list] = None, skipped: Optional[list] = None, facts: Any = None) -> list[M.Action]:
    from asa_autopilot import structure as S
    f = facts if facts is not None else w.facts()
    return S.plan_structure(f, alloc or SD.mk_alloc(experiment_cap=3000.0), SD.GREEN, [] if diags is None else diags,
                            ledger or SD.ls(), M.Memory(), b, SD.mk_ctx(), lines=lines or [],
                            skipped=skipped if skipped is not None else [])


def _creates(acts: list, kind: M.EntityKind, rule: Optional[M.RuleId] = None) -> list[M.Action]:
    return [a for a in acts if a.op == M.Op.CREATE and a.entity.kind == kind and (rule is None or a.rule_id == rule)]


def _sets(acts: list, kind: M.EntityKind, rule: Optional[M.RuleId] = None) -> list[M.Action]:
    return [a for a in acts if a.op == M.Op.SET and a.entity.kind == kind and (rule is None or a.rule_id == rule)]


def _neg(w: SD.W, cid: str, nid: str, text: str, status: str = "ENABLED") -> str:
    c = w.ents[f"C:{cid}"]
    r = M.EntityRef(K.NEGATIVE, cid, None, nid, text, "EXACT")
    w.ents[r.key()] = M.EntityState(r, name=text, status=status, market=c.market, ctype=c.ctype)
    return r.key()


def _skips(sk: list, rule: M.RuleId) -> list[str]:
    return [str(s.get("reason_vi") or s.get("reason") or "") for s in sk
            if str(s.get("rule_id")) == rule.value or s.get("rule_id") == rule]


def _exec(aid: str, rule: M.RuleId, kind: M.EntityKind, *, days_ago: float, op: str = "CREATE", after: Any = None,
          **ent: Any) -> dict:
    return {"action_id": aid, "rule_id": rule.value, "op": op, "state": "EXECUTED", "after": after,
            "entity": {"kind": kind.value, **ent}, "executed_at": (NOW - timedelta(days=days_ago)).isoformat(),
            "history": [{"event": "INTENT"}, {"event": "EXECUTED"}]}


def _struct_line(rec: dict, ts: datetime) -> dict:
    return {"event": "STRUCT_CREATED", "ts": ts.isoformat(), "product": fakes.FAKE_CODE, **rec}


# ----------------------------------------------------------------------------------------------- chạy
def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("template")
    with fakes.fake_root(tmp / "root") as fr:
        _ctype(h, fr)
        _route(h, fr)
        _template(h, fr)
        _executor_labels(h, fr, tmp)
        _s12(h, fr)
        _s10(h, fr, tmp)
        _s11(h, fr)
        _kill_p1(h, fr)
        _reconcile_remove(h, fr)
        _s8(h, fr)
        _c6(h, fr)
        _fix_review(h, fr)
    with fakes.fake_root(tmp / "root_f1") as fr2:
        _f1(h, fr2)
    return h.result()


# ----------------------------------------------------------------------------------------------- loại camp
def _ctype(h: Harness, fr) -> None:
    from asa_autopilot import diagnose as D, facts as F, structure as S
    ct, src = F.resolve_ctype("100", label="Discovery", name="M1_ZZ_Discovery", declared={"100": {"ctype": CT.GENERIC}})
    h.check("loại camp: khai báo thắng tên (tên Discovery, khai CATEGORY → GENERIC, nguồn declared)",
            ct == CT.GENERIC and src == M.CtypeSource.DECLARED.value, f"{ct} {src}")
    rec = fakes.struct_created(campaign_id="200", ctype="BRAND", market="M1")
    camps, _reg = F.created_campaigns([_struct_line(rec, NOW)], adam_id=fakes.FAKE_ADAM, org_id=fakes.FAKE_ORG)
    ct, src = F.resolve_ctype("200", label="Discovery", name="whatever", created=camps)
    h.check("loại camp: camp máy tạo lấy loại từ sổ STRUCT_CREATED (BRAND, nguồn created)",
            ct == CT.BRAND and src == M.CtypeSource.CREATED.value, f"{ct} {src}")
    ct, src = F.resolve_ctype("300", label="Brand", name="M1_ZZ_Brand")
    h.check("loại camp: chưa khai → suy từ tên, đánh dấu nguồn name", ct == CT.BRAND and src == M.CtypeSource.NAME.value,
            f"{ct} {src}")

    b = _bundle(fr)
    # MIXED: lệnh tăng chi (không phải đổi khung) → NEEDS_APPROVAL LEADER; phanh giữ AUTO
    w = SD.W()
    w.camp("CX", "M1", "GENERIC").ag("CX", "AX")
    kx = w.kw("CX", "AX", "KX", "learn words", 1.0, d14=(28, 40, 20, 400))
    w.ents["C:CX"].mixed = True
    f = w.facts()
    up = M.Action(action_id="AS-ZZ-20261107-01", product="ZZ", rule_id=R.R5_SCALE, entity=w.ents[kx].ref,
                  field=M.Field.BID, op=M.Op.SET, before=1.0, after=1.1, direction=M.Direction.UP, cell="M1|GENERIC",
                  month_spend_delta=10.0, cls=M.ActionClass.AUTO)
    down = M.Action(action_id="AS-ZZ-20261107-02", product="ZZ", rule_id=R.R1_BRAKE, entity=w.ents[kx].ref,
                    field=M.Field.BID, op=M.Op.SET, before=1.0, after=0.9, direction=M.Direction.DOWN,
                    cell="M1|GENERIC", month_spend_delta=-5.0, cls=M.ActionClass.AUTO)
    S.post_classify([up, down], b, f, [], day=NOW.date())
    h.check("MIXED: tăng bid trong camp khai mixed → NEEDS_APPROVAL bậc LEADER (gom nhóm SCALE-)",
            up.cls == M.ActionClass.NEEDS_APPROVAL and up.tier == M.ApprovalTier.LEADER
            and str(up.group_id or "").startswith("SCALE-"), f"{up.cls} {up.tier} {up.group_id}")
    h.check("MIXED: phanh trong camp mixed vẫn AUTO", down.cls == M.ActionClass.AUTO)

    # A17: camp loại suy TỪ TÊN (Generic) mà ≥ 60% chi keyword là đối thủ → Diag A17 → chỉ được giảm
    w = SD.W()
    w.camp("CN", "M1", "GENERIC").ag("CN", "AN")
    w.kw("CN", "AN", "KN1", "rivalco app", 1.0, d14=(70, 70, 10, 700))
    kn2 = w.kw("CN", "AN", "KN2", "learn words", 1.0, d14=(30, 30, 10, 300))
    w.ents["C:CN"].ctype_source = M.CtypeSource.NAME.value
    f = w.facts()
    diags = D.name_type_mismatch(f, b)
    h.check("A17: camp tên Generic, 70% chi keyword là đối thủ → Diag A17 (P2) đề xuất khai campaigns[].type",
            len(diags) == 1 and diags[0].code == "A17" and diags[0].detail.get("keyword_type") == "COMPETITOR",
            str([(d.code, d.detail) for d in diags]))
    up2 = M.Action(action_id="AS-ZZ-20261107-03", product="ZZ", rule_id=R.R5_SCALE, entity=w.ents[kn2].ref,
                   field=M.Field.BID, op=M.Op.SET, before=1.0, after=1.1, direction=M.Direction.UP, cell="M1|GENERIC",
                   month_spend_delta=10.0, cls=M.ActionClass.AUTO)
    S.post_classify([up2], b, f, diags, day=NOW.date())
    h.check("A17: lệnh tăng trong camp A17 → NEEDS_APPROVAL (chỉ được giảm khi tự quyết)",
            up2.cls == M.ActionClass.NEEDS_APPROVAL, str(up2.cls))
    w.ents["C:CN"].ctype_source = M.CtypeSource.DECLARED.value
    h.check("A17: camp có loại KHAI BÁO không bị xét (khai báo thắng keyword)", D.name_type_mismatch(w.facts(), b) == [])


# ----------------------------------------------------------------------------------------------- route_term
def _route(h: Harness, fr) -> None:
    from asa_autopilot import diagnose as D
    b = _bundle(fr)
    w = SD.W()
    w.camp("CA", "M2", "ADVANTAGE").ag("CA", "AV")
    w.kw("CA", "AV", "KA", fakes.CORE_TERM, 1.0)
    w.camp("CC", "M1", "COMPETITOR").ag("CC", "AC")
    w.kw("CC", "AC", "KC", "kotoba pro", 1.0)
    w.ents["C:CC"].ctype_source = M.CtypeSource.DECLARED.value
    f = w.facts()
    rt = D.make_router(f, b)

    def ct(term, mkt="M1"):
        r = D.route_term(term, mkt, rt)
        return (r.ctype.value if r.ctype is not None else None), r

    c, r = ct(f"rivalco {fakes.CORE_TERM}")
    h.check("route_term: '<đối thủ> <từ cốt lõi>' → COMPETITOR (bước đối thủ đứng trước keyword bảo vệ)",
            c == CT.COMPETITOR.value and r.step == 4, f"{c} bước {r.step}")
    h.check("route_term: brand chủ → BRAND", ct("zzapp")[0] == CT.BRAND.value)
    h.check("route_term: brand app anh em → bỏ (None)", ct("yyapp lessons")[0] is None)
    h.check("route_term: chữ cấm của sản phẩm → bỏ", ct(f"{fakes.CORE_FORBIDDEN} words")[0] is None)
    c, r = ct(fakes.CORE_TERM, "M1")
    h.check("route_term: keyword bảo vệ khi thị trường CHƯA có camp ADVANTAGE → CATEGORY + hàng chờ",
            c == CT.GENERIC.value and r.queued, f"{c} queued={r.queued}")
    h.check("route_term: keyword bảo vệ ở thị trường có camp ADVANTAGE đang chạy → ADVANTAGE",
            ct(fakes.CORE_TERM, "M2")[0] == CT.ADVANTAGE.value)
    h.check("route_term: keyword của camp COMPETITOR đã khai → COMPETITOR", ct("kotoba pro")[0] == CT.COMPETITOR.value)
    c, r = ct("learn words")
    h.check("route_term: còn lại → CATEGORY (không hàng chờ)", c == CT.GENERIC.value and not r.queued)
    df = pd.DataFrame({"search_term": ["zzapp", "zzapp dictionary", "learn words"], "market": ["M1", "M1", "M1"],
                       "spend": [1.0, 2.0, 3.0]})
    kept = D.exclude_brand_terms(df, rt)
    h.check("KPI Discovery / chấm test: loại term route_term xếp vào BRAND",
            list(kept["search_term"]) == ["learn words"], str(list(kept["search_term"])))
    st = pd.DataFrame({"ctype": ["GENERIC", "GENERIC", "GENERIC", "DISCOVERY"], "source": ["", "AUTO", "", ""],
                       "match_type": ["EXACT", "", "BROAD", "EXACT"], "_term": ["a", "b", "c", "d"]})
    hs = D.harvest_source(st)
    h.check("nguồn hái: Search Match + Broad ở MỌI ô + camp Discovery; dòng Exact ô thường không phải nguồn",
            list(hs["_term"]) == ["b", "c", "d"], str(list(hs["_term"])))


# ----------------------------------------------------------------------------------------------- dựng khuôn
def _template(h: Harness, fr) -> None:
    from autopilot_core import structops as SO
    b = _bundle(fr)
    # (1) thị trường chỉ có camp Category: thứ tự BRAND → ADVANTAGE (trần 2 camp / tuần)
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(20, 30, 15, 300))
    w.st_row("C1", "A1", "K1", "learn words", "BROAD", fakes.CORE_TERM, "", 6.0, 8, 6)
    sk: list = []
    acts = _plan(w, b, skipped=sk)
    camps = _creates(acts, K.CAMPAIGN, R.S5_NEW_CAMPAIGN)
    names = [str(a.create_payload.get("name")) for a in camps]
    h.check("khuôn: thứ tự ưu tiên BRAND rồi ADVANTAGE (trần 2 camp / tuần)",
            len(names) == 2 and "_BRAND_ap" in names[0] and "_ADVANTAGE_ap" in names[1], str(names))
    h.check("khuôn: tên camp do Python dựng <MKT>_<MÃ>_<LOẠI>_ap<intent8> khớp intent_key + payload _intent_key",
            all(a.create_payload["name"].endswith("_ap" + a.intent_key[:8]) and a.create_payload.get("_intent_key")
                == a.intent_key and a.create_payload["name"].startswith("M1_ZZ_") for a in camps), str(names))
    h.check("khuôn: camp tạo PAUSED, bật camp là bước CUỐI của nhóm",
            all(a.create_payload.get("status") == "PAUSED" for a in camps)
            and all(max((x for x in acts if x.group_id == a.group_id), key=lambda x: x.group_seq).field == M.Field.STATUS
                    for a in camps))
    brand_kw = [a for a in _creates(acts, K.KEYWORD) if a.group_id == camps[0].group_id] if camps else []
    h.check("khuôn BRAND: hạt giống = brand_tokens (Exact)",
            [a.create_payload.get("text") for a in brand_kw] == ["zzapp"]
            and all(a.create_payload.get("matchType") == "EXACT" for a in brand_kw), str(brand_kw))
    adv_kw = [a for a in _creates(acts, K.KEYWORD) if len(camps) > 1 and a.group_id == camps[1].group_id]
    h.check("khuôn ADVANTAGE: hạt giống = search term khớp keyword bảo vệ có install",
            [a.create_payload.get("text") for a in adv_kw] == [fakes.CORE_TERM], str([a.create_payload for a in adv_kw]))
    h.check("khuôn: lệnh tạo camp mang ý định chuẩn tắc + thế hệ 1 (G32 kiểm lại)",
            all(SO.intent_key({**a.evidence["intent"], "generation": a.evidence["generation"]}) == a.intent_key
                and a.evidence["generation"] == 1 for a in camps))

    # (2) chỉ thiếu CATEGORY: 2 hạt (< 3) → không dựng; 3 hạt → dựng
    def cat_world(n_terms: int) -> SD.W:
        w = SD.W()
        for cid, ct in (("CB", "BRAND"), ("CA", "ADVANTAGE"), ("CD", "DISCOVERY")):
            w.camp(cid, "M1", ct).ag(cid, "A" + cid)
        w.kw("CB", "ACB", "KB", "zzapp", 0.5, d14=(5, 10, 10, 100))
        w.kw("CA", "ACA", "KA", fakes.CORE_TERM, 0.5, d14=(5, 10, 10, 100))
        for i, t in enumerate(["grammar xx", "glyph xx", "vocab xx"][:n_terms]):
            w.st_row("CD", "ACD", None, None, "", t, "AUTO", 6.0, 8, 6)
        return w
    sk = []
    acts = _plan(cat_world(2), b, skipped=sk)
    h.check("khuôn CATEGORY: 2 hạt giống (< 3) → không tạo camp rỗng / mỏng",
            not _creates(acts, K.CAMPAIGN) and any("thiếu hạt giống" in s for s in _skips(sk, R.S5_NEW_CAMPAIGN)),
            str(_skips(sk, R.S5_NEW_CAMPAIGN)))
    acts = _plan(cat_world(3), b)
    camps = _creates(acts, K.CAMPAIGN, R.S5_NEW_CAMPAIGN)
    h.check("khuôn CATEGORY: đủ 3 hạt giống → dựng camp CATEGORY",
            len(camps) == 1 and "_CATEGORY_ap" in camps[0].create_payload["name"],
            str([a.create_payload.get("name") for a in camps]))

    # (3) chỉ thiếu DISCOVERY: 2 ad group (Broad + Search Match) + N1, không negative brand chủ
    w = SD.W()
    for cid, ct in (("CB", "BRAND"), ("CA", "ADVANTAGE"), ("C1", "GENERIC")):
        w.camp(cid, "M1", ct).ag(cid, "A" + cid)
    w.kw("CB", "ACB", "KB", "zzapp", 0.5, d14=(5, 10, 10, 100))
    w.kw("CA", "ACA", "KA", fakes.CORE_TERM, 0.5, d14=(5, 10, 10, 100))
    w.kw("C1", "AC1", "K1", "learn words", 0.5, d14=(5, 10, 10, 100))
    acts = _plan(w, b)
    camps = _creates(acts, K.CAMPAIGN, R.S5_NEW_CAMPAIGN)
    gid = camps[0].group_id if camps else None
    ags = [a for a in _creates(acts, K.ADGROUP) if a.group_id == gid]
    kws = [a for a in _creates(acts, K.KEYWORD) if a.group_id == gid]
    negs = [a for a in _creates(acts, K.NEGATIVE) if a.group_id == gid]
    h.check("khuôn DISCOVERY: một camp, 2 ad group (Broad + Search Match)",
            len(camps) == 1 and "_DISCOVERY_ap" in camps[0].create_payload["name"] and len(ags) == 2
            and sorted(bool(a.create_payload.get("automatedKeywordsOptIn")) for a in ags) == [False, True],
            str([a.create_payload for a in ags]))
    h.check("khuôn DISCOVERY: Broad = bản Broad của keyword Exact đang chạy, BỎ brand chủ",
            sorted(a.create_payload["text"] for a in kws) == sorted([fakes.CORE_TERM, "learn words"])
            and all(a.create_payload["matchType"] == "BROAD" for a in kws), str([a.create_payload for a in kws]))
    h.check("khuôn DISCOVERY: negative N1 Exact cho keyword đang chạy ở camp khác (keyword cốt lõi có bản ADVANTAGE — "
            "C6), KHÔNG negative brand chủ",
            sorted(a.create_payload["text"] for a in negs) == sorted([fakes.CORE_TERM, "learn words"])
            and all("zzapp" not in a.create_payload["text"] for a in negs), str([a.create_payload for a in negs]))
    h.check("khuôn DISCOVERY: chỗ giữ chỗ theo NHÃN — keyword trỏ nhãn ad group Broad, bật đúng từng ad group",
            all(a.entity.adgroup_id == next(x.placeholder for x in ags if not x.create_payload["automatedKeywordsOptIn"])
                for a in kws)
            and sorted(a.entity.adgroup_id for a in _sets(acts, K.ADGROUP) if a.group_id == gid)
            == sorted(x.placeholder for x in ags), str([(a.entity.campaign_id, a.entity.adgroup_id) for a in kws]))

    # (4) người đã tạm dừng camp BRAND → không dựng lại
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(20, 30, 15, 300))
    w.camp("CB", "M1", "BRAND", status="PAUSED")
    led = SD.ls(human=[{"entity_key": "C:CB", "field": "status", "ts": (NOW - timedelta(days=20)).isoformat()}])
    sk = []
    acts = _plan(w, b, ledger=led, skipped=sk)
    h.check("khuôn: người đã tạm dừng camp BRAND → không dựng lại BRAND",
            not any("_BRAND_ap" in str(a.create_payload.get("name")) for a in _creates(acts, K.CAMPAIGN))
            and any("người đã tạm dừng" in s for s in _skips(sk, R.S5_NEW_CAMPAIGN)), str(_skips(sk, R.S5_NEW_CAMPAIGN)))
    acts = _plan(w, _bundle(fr, rebuild=True), ledger=led)
    h.check("khuôn: rebuild_after_human_pause = true → được dựng lại",
            any("_BRAND_ap" in str(a.create_payload.get("name")) for a in _creates(acts, K.CAMPAIGN)))

    # (5) dựng lại sau thua: thế hệ 1 bị S6 dừng vì thua 10 ngày trước → không dựng lại trong 90 ngày
    base = {"product": fakes.FAKE_CODE, "network": "ASA", "kind": "campaign_create", "parent": "M1|BRAND",
            "purpose": "template", "key_content": [], "language": None, "market": "M1", "test_id": None}
    ik1 = SO.intent_key({**base, "generation": 1})
    rec = dict(fakes.struct_created(campaign_id="CB", ctype="BRAND", market="M1"), intent_key=ik1, generation=1)
    lost = {"event": "EXECUTED", "ts": (NOW - timedelta(days=10)).isoformat(), "product": fakes.FAKE_CODE,
            "action": {"rule_id": "S6_PAUSE_LOSER", "intent_key": ik1}}
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(20, 30, 15, 300))
    w.camp("CB", "M1", "BRAND", status="PAUSED")
    sk = []
    acts = _plan(w, b, lines=[_struct_line(rec, NOW - timedelta(days=40)), lost], skipped=sk)
    h.check("khuôn: thế hệ 1 thua 10 ngày trước → lần dựng lại thứ 2 trong 90 ngày bị từ chối",
            not any("_BRAND_ap" in str(a.create_payload.get("name")) for a in _creates(acts, K.CAMPAIGN))
            and any("không dựng lại" in s for s in _skips(sk, R.S5_NEW_CAMPAIGN)), str(_skips(sk, R.S5_NEW_CAMPAIGN)))
    acts = _plan(w, b, lines=[_struct_line(rec, NOW - timedelta(days=200)),
                              dict(lost, ts=(NOW - timedelta(days=100)).isoformat())])
    br = [a for a in _creates(acts, K.CAMPAIGN) if "_BRAND_ap" in str(a.create_payload.get("name"))]
    h.check("khuôn: thua đã quá 90 ngày → dựng lại thế hệ 2 (intent_key / tên mới)",
            len(br) == 1 and br[0].evidence["generation"] == 2 and br[0].intent_key != ik1,
            str([(a.evidence.get("generation"), a.intent_key) for a in br]))

    # (6) không có khối structure (§C.5) / thị trường không opt-in → không dựng khuôn
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(20, 30, 15, 300))
    b0 = SD.mk_bundle(fr)
    h.check("§C.5: control không có khối structure → không dựng khuôn", not _creates(_plan(w, b0), K.CAMPAIGN))
    h.check("thị trường không opt-in allow_create → không dựng khuôn",
            not _creates(_plan(w, _bundle(fr, markets={"M1": {"allow_create": False}})), K.CAMPAIGN))


# ----------------------------------------------------------------------------------------------- executor: nhãn
class _StubGuards:
    @staticmethod
    def check(a, gctx, phase, live=None):
        return [M.GuardResult(M.GuardId.G01_KILL, M.GuardOutcome.PASS)]

    @staticmethod
    def outcome(results):
        return M.GuardOutcome.PASS


class _StubClient:
    is_fake = True
    profile = None

    def get(self, ref):
        return M.EntityState(ref, status="PAUSED", daily_budget=100.0, currency="USD", adam_id=fakes.FAKE_ADAM)

    def unproven(self, *a, **k):
        return None


def _stub_writer(log: list, *, cut_status: M.WriteStatus = M.WriteStatus.APPLIED):
    import asa_update as AU
    n = [900]

    def write(req, client, **kw):
        e = req.entity
        log.append((req.op, e.kind, e.campaign_id, e.adgroup_id, req.field, req.value, dict(req.create_payload or {}),
                    kw.get("ledger_dir") is not None and kw.get("ledger_key") is not None))
        if req.op == M.Op.CREATE:
            n[0] += 1
            return M.WriteResult(status=M.WriteStatus.APPLIED, created_id=f"{e.kind.value[0]}{n[0]}", sends=1)
        if req.field == M.Field.DAILY_BUDGET:
            return M.WriteResult(status=cut_status, detail="đọc lại ngân sách", sends=1)
        return M.WriteResult(status=M.WriteStatus.APPLIED, sends=1)

    return SimpleNamespace(write=write, permit_subject=lambda req: ("k", "f", "a"), _parent_ref=AU._parent_ref,
                           _jsonable=AU._jsonable, _op_key=AU._op_key)


def _run_exec(fr, tmp: Path, name: str, acts: list, log: list, **wkw) -> tuple[list, list]:
    from asa_autopilot import executor as X
    from asa_autopilot.core import ledger as L
    keys = dict(fakes.FAKE_SECRET_KEYS)
    d = tmp / name / "ledger"
    L.append(d, [L.entry("SELFCHECK", product=fakes.FAKE_CODE, ok=True, engine_hash="h-engine")], key=keys["ledger"],
             now=NOW)
    for a in acts:
        a.cls, a.state = M.ActionClass.AUTO, M.ActionState.PROPOSED
    og, ow = X._guards, X._writer
    stub = _stub_writer(log, **wkw)          # MỘT writer giả cho cả lượt (bộ đếm id không quay lại)
    X._guards = lambda: _StubGuards
    X._writer = lambda: stub
    try:
        ctx = M.RunContext(product=fakes.FAKE_CODE, now=NOW, as_of=AS_OF, slot=M.Slot.MAIN, mode=M.Mode.LIVE,
                           is_runner=True, fake_client=True, host="selftest")
        gctx = SimpleNamespace(alloc=SimpleNamespace(budget_month=3000.0, projection_month=2500.0), today_counts={},
                               org_count=0, ledger_state=None)
        res = X.execute(acts, bundle=_bundle(fr), ctx=ctx, gctx=gctx, client=_StubClient(), ledger_dir=d, keys=keys,
                        now=NOW, sleep=lambda _s: None)
    finally:
        X._guards, X._writer = og, ow
    return res, L.read(d)


def _relink(acts: list) -> None:
    """Đổi mã PENDING-n → mã thật trước khi chạy (parent_action_id theo cùng ánh xạ)."""
    mp = {a.action_id: f"AS-ZZ-20261107-{i + 1:02d}" for i, a in enumerate(acts)}
    for a in acts:
        a.action_id = mp[a.action_id]
        if a.parent_action_id in mp:
            a.parent_action_id = mp[a.parent_action_id]


def _executor_labels(h: Harness, fr, tmp: Path) -> None:
    from autopilot_core import structops as SO
    b = _bundle(fr)
    w = SD.W()
    for cid, ct in (("CB", "BRAND"), ("CA", "ADVANTAGE"), ("C1", "GENERIC")):
        w.camp(cid, "M1", ct).ag(cid, "A" + cid)
    w.kw("CB", "ACB", "KB", "zzapp", 0.5, d14=(5, 10, 10, 100))
    w.kw("CA", "ACA", "KA", fakes.CORE_TERM, 0.5, d14=(5, 10, 10, 100))
    w.kw("C1", "AC1", "K1", "learn words", 0.5, d14=(5, 10, 10, 100))
    base = _plan(w, b)
    gid = _creates(base, K.CAMPAIGN)[0].group_id
    group = [a for a in base if a.group_id == gid]

    for label, reverse in (("thứ tự gốc", False), ("thứ tự lệnh đảo", True)):
        acts = copy.deepcopy(group)
        if reverse:
            # đảo thứ tự tạo hai ad group (keyword đi ngay sau ad group của nó) và đảo thứ tự hai lệnh bật ad group
            camp = [a for a in acts if a.op == M.Op.CREATE and a.entity.kind == K.CAMPAIGN]
            ag_c = [a for a in acts if a.op == M.Op.CREATE and a.entity.kind == K.ADGROUP]
            kw_c = [a for a in acts if a.op == M.Op.CREATE and a.entity.kind == K.KEYWORD]
            ng_c = [a for a in acts if a.op == M.Op.CREATE and a.entity.kind == K.NEGATIVE]
            ag_on = [a for a in acts if a.op == M.Op.SET and a.entity.kind == K.ADGROUP]
            c_on = [a for a in acts if a.op == M.Op.SET and a.entity.kind == K.CAMPAIGN]
            sm = [a for a in ag_c if a.create_payload.get("automatedKeywordsOptIn")]
            br = [a for a in ag_c if not a.create_payload.get("automatedKeywordsOptIn")]
            acts = camp + sm + br + kw_c + ng_c + list(reversed(ag_on)) + c_on
            for i, a in enumerate(acts):
                a.group_seq = i
        _relink(acts)
        log: list = []
        res, lines = _run_exec(fr, tmp, f"lab{int(reverse)}", acts, log)
        created = {}
        for a, r in zip(acts, res):
            if a.op == M.Op.CREATE and r.write is not None:
                created[a.placeholder or a.entity.kind.value] = r.write.created_id
        ags = [a for a in acts if a.op == M.Op.CREATE and a.entity.kind == K.ADGROUP]
        broad = next(a.placeholder for a in ags if not a.create_payload.get("automatedKeywordsOptIn"))
        smp = next(a.placeholder for a in ags if a.create_payload.get("automatedKeywordsOptIn"))
        camp_id = created.get(next(a.placeholder for a in acts if a.op == M.Op.CREATE and a.entity.kind == K.CAMPAIGN))
        kw_writes = [x for x in log if x[0] == M.Op.CREATE and x[1] == K.KEYWORD]
        on_ag = [x for x in log if x[0] == M.Op.SET and x[1] == K.ADGROUP]
        on_c = [x for x in log if x[0] == M.Op.SET and x[1] == K.CAMPAIGN]
        neg_writes = [x for x in log if x[0] == M.Op.CREATE and x[1] == K.NEGATIVE]
        h.check(f"executor nhãn ({label}): mọi lệnh của nhóm EXECUTED, 2 ad group nhận 2 id khác nhau",
                all(r.state == M.ActionState.EXECUTED for r in res) and created.get(broad) and created.get(smp)
                and created[broad] != created[smp], str([(r.action_id, r.state, r.detail) for r in res]))
        h.check(f"executor nhãn ({label}): mỗi keyword Broad trỏ đúng id ad group Broad + camp mới",
                kw_writes and all(x[3] == created.get(broad) and x[2] == camp_id for x in kw_writes),
                str([(x[2], x[3]) for x in kw_writes]) + f" broad={created.get(broad)}")
        h.check(f"executor nhãn ({label}): mỗi lệnh bật trỏ đúng id ad group của mình",
                sorted(x[3] for x in on_ag) == sorted([created.get(broad), created.get(smp)])
                and all(x[2] == camp_id for x in on_ag + on_c + neg_writes), str([(x[2], x[3]) for x in on_ag]))
        h.check(f"executor nhãn ({label}): writer nhận sổ máy + khoá (trần đếm STRUCT_CREATED)",
                all(x[7] for x in log))
        sc = [ln for ln in lines if ln.get("event") == "STRUCT_CREATED"]
        rec = next((x for x in sc if x.get("kind") == "campaign_create"), {})
        nrec = next((x for x in sc if x.get("kind") == "negative_create"), {})
        neg_ids = sorted(r.write.created_id for a, r in zip(acts, res)
                         if a.op == M.Op.CREATE and a.entity.kind == K.NEGATIVE and r.write is not None)
        h.check(f"executor nhãn ({label}): STRUCT_CREATED hợp lệ sau nhóm tạo (camp + đúng 2 id ad group + keyword)",
                rec.get("campaign_id") == camp_id and sorted(rec.get("ad_group_ids") or [])
                == sorted([created.get(broad), created.get(smp)]) and rec.get("purpose") == "template"
                and not SO.validate_struct_record({k: rec.get(k) for k in SO.STRUCT_CREATED_FIELDS}), str(rec)[:400])
        h.check(f"executor nhãn ({label}): negative N1 ghi bản STRUCT_CREATED RIÊNG kind negative_create (trần negative "
                "của writer không lẫn trần keyword)",
                len(sc) == 2 and sorted(nrec.get("keyword_ids") or []) == neg_ids and neg_ids
                and not SO.validate_struct_record({k: nrec.get(k) for k in SO.STRUCT_CREATED_FIELDS}), str(nrec)[:300])


# ----------------------------------------------------------------------------------------------- S12
def _s12(h: Harness, fr) -> None:
    b = _bundle(fr)

    def world(keep_impr: bool) -> SD.W:
        w = SD.W()
        w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
        w.camp("CB", "M1", "BRAND").ag("CB", "AB")
        w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(14, 28, 7, 280),
             d7=(7, 14, 4, 140) if keep_impr else (0, 0, 0, 0))
        w.kw("CB", "AB", "K2", "learn words", 1.0, d14=(14, 28, 7, 280))
        return w
    acts = _plan(world(True), b)
    p12 = _sets(acts, K.KEYWORD, R.S12_DEDUPE)
    h.check("S12: cùng chữ Exact ở 2 camp → tạm dừng bản ở camp BRAND, giữ bản ở camp route_term chọn (CATEGORY)",
            len(p12) == 1 and p12[0].entity.campaign_id == "CB" and p12[0].after == "PAUSED", str(p12))
    sk: list = []
    acts = _plan(world(False), b, skipped=sk)
    h.check("S12: bản giữ chưa có hiển thị trong 3 ngày → chưa tạm dừng bản trùng",
            not _sets(acts, K.KEYWORD, R.S12_DEDUPE) and any("chưa có hiển thị" in s for s in _skips(sk, R.S12_DEDUPE)),
            str(_skips(sk, R.S12_DEDUPE)))


# ----------------------------------------------------------------------------------------------- S10
def _s10(h: Harness, fr, tmp: Path) -> None:
    b = _bundle(fr)

    def world(*, dest: bool, copy_age: Optional[float] = None, only_rival: bool = False) -> tuple[SD.W, Any]:
        w = SD.W()
        w.camp("CX", "M1", "GENERIC", budget=100.0).ag("CX", "AX")
        w.ents["C:CX"].mixed = True
        w.kw("CX", "AX", "KX", "rivalco app", 0.5, d14=(28, 40, 10, 400))
        if not only_rival:
            w.kw("CX", "AX", "KY", "learn words", 0.5, d14=(84, 120, 40, 1200))
        led = SD.ls()
        if dest:
            w.camp("CC", "M1", "COMPETITOR").ag("CC", "AC")
            if copy_age is not None:
                w.kw("CC", "AC", "KC", "rivalco app", 0.5, d14=(14, 20, 5, 200))
                led = SD.ls([_exec("AS-ZZ-20261030-01", R.S10_SPLIT, K.KEYWORD, days_ago=copy_age,
                                   campaign_id="CC", adgroup_id="AC", text="rivalco app")])
        return w, led

    w, led = world(dest=True)
    acts = _plan(w, b, ledger=led)
    cr = _creates(acts, K.KEYWORD, R.S10_SPLIT)
    h.check("S10: keyword đối thủ trong camp mixed → tạo bản Exact cùng chữ ở camp COMPETITOR, bid giữ nguyên",
            len(cr) == 1 and cr[0].entity.campaign_id == "CC" and cr[0].create_payload["bidAmount"] == 0.5
            and cr[0].create_payload["matchType"] == "EXACT", str([a.create_payload for a in cr]))
    h.check("S10: keyword cùng loại với camp (learn words) không bị tách",
            all(a.create_payload["text"] != "learn words" for a in _creates(acts, K.KEYWORD, R.S10_SPLIT)))
    w, led = world(dest=True, copy_age=3)
    sk: list = []
    acts = _plan(w, b, ledger=led, skipped=sk)
    h.check("S10: bản mới mới 3 ngày (< settle_days 7) → CHƯA tạm dừng keyword gốc (S12 cũng không đụng camp trộn)",
            not [a for a in acts if a.entity.key() == "C:CX/A:AX/K:KX"]
            and any("chưa đủ" in s for s in _skips(sk, R.S10_SPLIT)), str(_skips(sk, R.S10_SPLIT)))
    w, led = world(dest=True, copy_age=8, only_rival=True)
    acts = _plan(w, b, ledger=led)
    p10 = [(a.entity.kind, a.entity.key()) for a in acts if a.rule_id == R.S10_SPLIT and a.after == "PAUSED"]
    h.check("S10: sau settle_days bản mới có hiển thị → tạm dừng keyword gốc → ad group gốc rỗng → camp gốc rỗng",
            p10 == [(K.KEYWORD, "C:CX/A:AX/K:KX"), (K.ADGROUP, "C:CX/A:AX"), (K.CAMPAIGN, "C:CX")], str(p10))

    # di trú ngân sách: chưa có camp COMPETITOR → hạ gốc → (đọc lại khớp) → tạo + bật camp mới = đúng phần đã hạ
    w, led = world(dest=False)
    acts = _plan(w, b, ledger=led)
    grp = sorted([a for a in acts if a.rule_id == R.S10_SPLIT and a.group_id], key=lambda a: a.group_seq)
    cut = grp[0] if grp else None
    camp = next((a for a in grp if a.op == M.Op.CREATE and a.entity.kind == K.CAMPAIGN), None)
    x = round(float(cut.before) - float(cut.after), 2) if cut else None
    h.check("S10 di trú: bước 1 là hạ ngân sách camp gốc (≤ bước cắt policy 20%)",
            cut is not None and cut.field == M.Field.DAILY_BUDGET and cut.direction == M.Direction.DOWN
            and cut.entity.campaign_id == "CX" and 0 < x <= 20.0 + 1e-9, str(cut))
    h.check("S10 di trú: camp mới ngân sách ngày = ĐÚNG phần đã hạ (× 1,0), tên _COMPETITOR_ap…",
            camp is not None and abs(float(camp.create_payload["dailyBudgetAmount"]) - x) < 1e-9
            and "_COMPETITOR_ap" in camp.create_payload["name"], str(camp.create_payload if camp else None))
    h.check("S10 di trú: bật camp mới là bước cuối; cả nhóm KHÔNG tiêu quỹ thử nghiệm",
            grp and grp[-1].entity.kind == K.CAMPAIGN and grp[-1].after == "ENABLED"
            and not any(a.is_experiment or a.experiment_cost_cap for a in grp), str([(a.rule_id, a.is_experiment) for a in grp]))
    # gộp v3 ↔ luongtd (TK-2): luật chủ sở hữu 11/11 "thị trường còn camp UNKNOWN → máy không mở camp mới" áp cho MỌI đường
    # tạo camp, kể cả camp đích S10 (trước chỉ S5) — camp chưa phân loại có thể ĐÃ là camp đối thủ → hai camp giành keyword
    from asa_autopilot import policy as P
    for label, st in (("đang bật", "ENABLED"), ("đang tạm dừng", "PAUSED")):
        w, led = world(dest=False)
        w.camp("CU", "M1", "UNKNOWN", name="M1_ZZ_misc_rival", status=st)
        sk10: list = []
        acts = _plan(w, b, ledger=led, skipped=sk10)
        mk = [a for a in acts if a.rule_id == R.S10_SPLIT and (a.op == M.Op.CREATE and a.entity.kind == K.CAMPAIGN
                                                               or a.entity.campaign_id == "CX" and a.field == M.Field.DAILY_BUDGET)]
        al10 = [x for x in P.unclassified_alerts(sk10) if x["subject"] == "unclassified_s10|M1"]
        h.check(f"S10: M1 còn camp chưa phân loại {label} → KHÔNG dựng camp đích, KHÔNG hạ ngân sách gốc + cảnh báo "
                "nêu tên camp", not mk and len(al10) == 1 and "M1_ZZ_misc_rival" in al10[0]["text"],
                str([(a.op, a.entity.key()) for a in mk]) + str(al10))
    # hạ lệch (đọc lại không khớp) → không tạo / không bật
    for label, st, want in (("hạ lệch (đọc lại không khớp)", M.WriteStatus.READBACK_MISMATCH, False),
                            ("hạ khớp", M.WriteStatus.APPLIED, True)):
        acts2 = copy.deepcopy(grp)
        _relink(acts2)
        log: list = []
        res, _lines = _run_exec(fr, tmp, f"mig{int(want)}", acts2, log, cut_status=st)
        made = [x for x in log if x[0] == M.Op.CREATE]
        on = [r for a, r in zip(acts2, res) if a.op == M.Op.SET and a.entity.kind == K.CAMPAIGN and a.after == "ENABLED"]
        if want:
            ok = bool(made) and on and on[0].state == M.ActionState.EXECUTED and any(
                x[1] == K.CAMPAIGN and abs(float(x[6].get("dailyBudgetAmount")) - x_) < 1e-9
                for x in made for x_ in [float(acts2[0].before) - float(acts2[0].after)])
        else:
            ok = not made and (not on or on[0].state != M.ActionState.EXECUTED)
        h.check(f"S10 di trú qua executor: {label} → " + ("tạo + bật camp mới" if want else "KHÔNG tạo, KHÔNG bật"), ok,
                str([(r.action_id, r.state, r.detail[:60]) for r in res]))


# ----------------------------------------------------------------------------------------------- S11
def _s11(h: Harness, fr) -> None:
    b = _bundle(fr)
    w = SD.W()
    w.camp("CD", "M1", "DISCOVERY").ag("CD", "AD", sm=True)
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    for i in range(55):
        w.kw("C1", "A1", f"K{i}", f"word{i:02d} xx", 0.5, d14=(1, 2, 1, 20))
    acts = _plan(w, b)
    n = _creates(acts, K.NEGATIVE, R.S11_CROSS_NEG)
    h.check("S11: N1 ở Discovery cho keyword Exact đang chạy, trần 50 / ngày",
            len(n) == 50 and all(a.entity.campaign_id == "CD" and a.direction == M.Direction.DOWN for a in n), str(len(n)))
    w = SD.W()
    w.camp("CD", "M1", "DISCOVERY").ag("CD", "AD", sm=True)
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.kw("C1", "A1", "K1", "grammar xx", 0.5, status="PAUSED", d14=(14, 20, 5, 140), d7=(0, 0, 0, 0), prev=(0, 0, 0, 0))
    w.kw("C1", "A1", "K2", "glyph xx", 0.5, d14=(14, 20, 5, 140))
    nk1 = _neg(w, "CD", "N1", "grammar xx", "ENABLED")
    nk2 = _neg(w, "CD", "N2", "glyph xx", "PAUSED")
    led = SD.ls([_exec("AS-ZZ-20261001-01", R.S11_CROSS_NEG, K.NEGATIVE, days_ago=30, campaign_id="CD",
                       text="grammar xx") | {"created_id": "N1"},
                 _exec("AS-ZZ-20261001-02", R.S11_CROSS_NEG, K.NEGATIVE, days_ago=30, campaign_id="CD",
                       text="glyph xx") | {"created_id": "N2"}])
    acts = _plan(w, b, ledger=led)
    by = {a.entity.key(): a for a in _sets(acts, K.NEGATIVE, R.S11_CROSS_NEG)}
    h.check("S11 đồng bộ: keyword che đã PAUSED ≥ 7 ngày, không còn bản ENABLED cùng chữ → tạm dừng negative",
            nk1 in by and by[nk1].after == "PAUSED" and by[nk1].before == "ENABLED", str(by))
    h.check("S11 đồng bộ: keyword che chạy lại → bật lại negative", nk2 in by and by[nk2].after == "ENABLED", str(by))
    w2 = SD.W()
    w2.ents = dict(w.ents)
    w2.kw_rows = [r for r in w.kw_rows]
    w2.kw("C1", "A1", "K1", "grammar xx", 0.5, status="PAUSED", d14=(14, 20, 5, 140), d7=(7, 10, 3, 70))
    acts = _plan(w2, b, ledger=led)
    h.check("S11 đồng bộ: keyword che mới dừng (< 7 ngày còn hiển thị) → giữ negative",
            nk1 not in {a.entity.key() for a in _sets(acts, K.NEGATIVE, R.S11_CROSS_NEG)})


# ----------------------------------------------------------------------------------------------- KILL → P1
def _kill_p1(h: Harness, fr) -> None:
    from asa_autopilot import structure as S
    w = SD.W()
    w.camp("CT", "M1", "GENERIC", name="[TEST] M1_ZZ_CATEGORY_ai_ap1a2b3c4d")
    w.camp("CP", "M1", "BRAND", status="PAUSED")
    f = w.facts()
    f.created = {"CT": dict(fakes.struct_created(campaign_id="CT", purpose="test", test_id="AS-ZZ-20261101-9001",
                                                 end_date="2026-11-25", key_content=("ai",))),
                 "CP": dict(fakes.struct_created(campaign_id="CP", ctype="BRAND"))}
    al = S.killed_alerts(f, killed=True, now=NOW)
    h.check("KILL còn camp máy tạo đang BẬT → cảnh báo khẩn P1 liệt kê camp + ngày Apple tự dừng",
            len(al) == 1 and al[0].get("urgent") and al[0].get("priority") == "P1" and "2026-11-25" in al[0]["text"]
            and "C:CT" in al[0]["subject"] and "C:CP" not in al[0]["subject"], str(al))
    h.check("KILL: không còn thực thể máy tạo nào bật → không cảnh báo",
            S.killed_alerts(SimpleNamespace(created={"CP": f.created["CP"]}, entities=f.entities), killed=True,
                            now=NOW) == [])
    h.check("không KILL → không cảnh báo P1", S.killed_alerts(f, killed=False, now=NOW) == [])


# ----------------------------------------------------------------------------------------------- đối soát: bot xoá
def _reconcile_remove(h: Harness, fr) -> None:
    """I1 tầng 5: change history có thao tác XOÁ của tài khoản máy → đối soát lệch (run.py DỪNG + P1); người xoá thì
    chỉ là người sửa. Chữ "xoá" dựng bằng ghép chuỗi (luật chung: không viết nguyên văn khoá xoá ngoài writer)."""
    from asa_autopilot import reconcile as RC
    gone = "DELE" + "TED"
    b = _bundle(fr)

    def facts_with(is_bot: bool):
        w = SD.W()
        w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
        w.changes.append({"ts": (NOW - timedelta(days=1)).isoformat(), "date": AS_OF.isoformat(),
                          "entity_type": "KEYWORD", "entity_key": "C:C1/A:A1/K:K9", "campaign_id": "C1",
                          "adgroup_id": "A1", "entity_id": "K9", "field": "status", "old_value": "ACTIVE",
                          "new_value": gone, "user_type": "API" if is_bot else "USER",
                          "modified_by": "bot" if is_bot else "người", "is_bot": is_bot})
        return w.facts()
    res = RC.reconcile(facts_with(True), SD.ls(), b)
    h.check("đối soát: tài khoản máy có thao tác xoá → lệch (ok = False, bot_remove 1) — run.py DỪNG + P1",
            not res["ok"] and len(res.get("bot_remove") or []) == 1, str(res.get("bot_remove")))
    res = RC.reconcile(facts_with(False), SD.ls(), b)
    h.check("đối soát: người xoá trên giao diện → không phải bot_remove (chỉ là người sửa)",
            not res.get("bot_remove") and res["ok"] and len(res.get("human_edits") or []) == 1, str(res)[:300])


# ----------------------------------------------------------------------------------------------- S8
def _s8(h: Harness, fr) -> None:
    w = SD.W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    w.ents["C:C1/A:A1"].default_bid = 1.0
    w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(40, 60, 40, 600))
    w.kw("C1", "A1", "K2", "grammar xx", 0.8, d14=(20, 30, 20, 300))
    f = w.facts()
    f.audience = pd.DataFrame([{"campaign_id": "C1", "adgroup_id": "A1", "market": "M1", "ctype": "GENERIC",
                                "split": False}])
    sk: list = []
    acts = _plan(w, _bundle(fr), facts=f, skipped=sk)
    h.check("S8 mặc định TẮT (policy structure.audience.enabled = false)",
            not [a for a in acts if a.rule_id == R.S8_AUDIENCE] and any("S8 đang tắt" in s for s in _skips(sk, R.S8_AUDIENCE)))
    acts = _plan(w, _bundle(fr, policy={"structure.audience.enabled": True}), facts=f)
    g = sorted([a for a in acts if a.rule_id == R.S8_AUDIENCE], key=lambda a: a.group_seq)
    kws = [a for a in g if a.op == M.Op.CREATE and a.entity.kind == K.KEYWORD]
    h.check("S8 bật: MỘT nhóm — tạo bản sao PAUSED → chép keyword (bid × 0,7) → bật bản sao (bước cuối)",
            len(g) == 4 and g[0].op == M.Op.CREATE and g[0].entity.kind == K.ADGROUP
            and g[0].create_payload["status"] == "PAUSED" and len(kws) == 2
            and sorted(a.create_payload["bidAmount"] for a in kws) == [0.56, 0.7]
            and all(a.entity.adgroup_id == g[0].placeholder for a in kws)
            and g[-1].op == M.Op.SET and g[-1].after == "ENABLED" and g[-1].entity.adgroup_id == g[0].placeholder,
            str([(a.op, a.entity.kind, a.create_payload or a.after) for a in g]))
    h.check("S8 bật: cả nhóm tính vào quỹ thử (lệnh tạo và lệnh bật mang trần chi thử)",
            g and g[0].is_experiment and g[-1].is_experiment)


# ----------------------------------------------------------------------------------------------- C6
def _c6(h: Harness, fr) -> None:
    from asa_autopilot import pcore as PCX
    b = _bundle(fr)
    for adv, want in ((True, []), (False, ["core-xx-dict"])):
        w = SD.W()
        w.camp("CD", "M1", "DISCOVERY").ag("CD", "AD", sm=True)
        w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
        w.kw("C1", "A1", "K1", fakes.CORE_TERM, 0.5, d14=(5, 10, 5, 100))
        if adv:
            w.camp("CA", "M1", "ADVANTAGE").ag("CA", "AV")
            w.kw("CA", "AV", "KA", fakes.CORE_TERM, 0.5, d14=(5, 10, 5, 100))
        f = w.facts()
        neg = M.Action(action_id="AS-ZZ-20261107-01", product="ZZ", rule_id=R.S11_CROSS_NEG,
                       entity=M.EntityRef(K.NEGATIVE, "CD", None, None, fakes.CORE_TERM, "EXACT"),
                       field=M.Field.EXISTENCE, op=M.Op.CREATE, before=None, after=None, direction=M.Direction.DOWN,
                       cell="M1|DISCOVERY", create_payload={"text": fakes.CORE_TERM, "matchType": "EXACT"})
        v = [x.get("id") for x in PCX.violations(b.core, f, neg) if x.get("kind") == "negative"]
        h.check("C6: negative keyword cốt lõi ở Discovery " + ("ĐƯỢC khi cùng chữ đang chạy ở camp ADVANTAGE cùng thị trường"
                                                          if adv else "bị cấm khi không có bản ADVANTAGE"),
                v == want, str(v))


# ----------------------------------------------------------------------------------------------- vòng phản biện v3.1
def _fix_review(h: Harness, fr) -> None:
    """Hồi quy các phát hiện phía ASA (nodelete F1, structure R2 / R6 / R8)."""
    from asa_autopilot import diagnose as D
    from autopilot_core import structops as SO
    b = _bundle(fr)
    # ---- nodelete F1: camp khuôn máy tạo thế hệ 1 còn PAUSED (nhóm tạo dở) → không dựng thế hệ 2 trùng loại
    base = {"product": fakes.FAKE_CODE, "network": "ASA", "kind": "campaign_create", "parent": "M1|BRAND",
            "purpose": "template", "key_content": [], "language": None, "market": "M1", "test_id": None}
    ik1 = SO.intent_key({**base, "generation": 1})
    rec = dict(fakes.struct_created(campaign_id="CB", ctype="BRAND", market="M1"), intent_key=ik1, generation=1)

    def stuck_world() -> SD.W:
        w = SD.W()
        w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
        w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(20, 30, 15, 300))
        w.camp("CB", "M1", "BRAND", status="PAUSED")
        return w
    sk: list = []
    acts = _plan(stuck_world(), b, lines=[_struct_line(rec, NOW - timedelta(days=1))], skipped=sk)
    h.check("nodelete F1: camp BRAND máy tạo hôm qua còn PAUSED (bước sau của nhóm bị chặn) → KHÔNG dựng thế hệ 2, báo "
            "người kiểm camp kẹt",
            not any("_BRAND_ap" in str(a.create_payload.get("name")) for a in _creates(acts, K.CAMPAIGN))
            and any("nhóm tạo chưa xong" in s for s in _skips(sk, R.S5_NEW_CAMPAIGN)), str(_skips(sk, R.S5_NEW_CAMPAIGN)))
    lost = {"event": "EXECUTED", "ts": (NOW - timedelta(days=100)).isoformat(), "product": fakes.FAKE_CODE,
            "action": {"rule_id": "S6_PAUSE_LOSER", "intent_key": ik1}}
    acts = _plan(stuck_world(), b, lines=[_struct_line(rec, NOW - timedelta(days=200)), lost])
    h.check("nodelete F1: camp máy tạo bị dừng vì THUA (quá 90 ngày) không tính là kẹt → vẫn dựng lại thế hệ 2",
            any("_BRAND_ap" in str(a.create_payload.get("name")) and a.evidence.get("generation") == 2
                for a in _creates(acts, K.CAMPAIGN)))
    rec_t = dict(fakes.struct_created(campaign_id="CB", ctype="BRAND", market="M1", purpose="test",
                                      test_id="AS-ZZ-20261001-9001"), generation=1)
    acts = _plan(stuck_world(), b, lines=[_struct_line(rec_t, NOW - timedelta(days=40))])
    h.check("nodelete F1: camp TEST máy tạo đã đóng (PAUSED) không chặn dựng khuôn cùng loại",
            any("_BRAND_ap" in str(a.create_payload.get("name")) for a in _creates(acts, K.CAMPAIGN)))
    # ---- nodelete F1 (vòng chốt): thế hệ 1 có trên SỔ nhưng VẮNG MẶT trong dữ liệu thực thể (ảnh chụp kéo trước lúc
    # tạo / ảnh chụp hôm sau lỗi) → không đọc được trạng thái → S5 không dựng thế hệ 2
    def absent_world() -> SD.W:
        w = SD.W()
        w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
        w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(20, 30, 15, 300))
        return w
    sk = []
    led1 = SD.ls([_exec("AS-ZZ-20261111-01", R.S5_NEW_CAMPAIGN, K.CAMPAIGN, days_ago=1, campaign_id="CB")])
    acts = _plan(absent_world(), b, lines=[_struct_line(rec, NOW - timedelta(days=1))], ledger=led1, skipped=sk)
    h.check("nodelete F1: S5 — camp BRAND thế hệ 1 có trên sổ, vắng mặt trong dữ liệu → KHÔNG dựng thế hệ 2, ghi lý do",
            not any("_BRAND_ap" in str(a.create_payload.get("name")) for a in _creates(acts, K.CAMPAIGN))
            and any("chưa có trong dữ liệu thực thể" in s for s in _skips(sk, R.S5_NEW_CAMPAIGN)),
            str(_skips(sk, R.S5_NEW_CAMPAIGN)))
    acts = _plan(absent_world(), b, lines=[_struct_line(rec, NOW - timedelta(days=200)), lost])
    h.check("nodelete F1: S5 — thế hệ 1 vắng mặt nhưng đã dừng vì THUA (quá 90 ngày) → vẫn dựng lại thế hệ 2",
            any("_BRAND_ap" in str(a.create_payload.get("name")) and a.evidence.get("generation") == 2
                for a in _creates(acts, K.CAMPAIGN)))
    # S10: camp đích COMPETITOR (purpose split) thế hệ 1 — vắng mặt trong dữ liệu, hoặc kẹt PAUSED → không tách tạo trùng
    b10 = _bundle(fr, competitor=["M1"])
    base10 = dict(base, parent="M1|COMPETITOR", purpose="split")
    ik10 = SO.intent_key({**base10, "generation": 1})
    rec10 = dict(fakes.struct_created(campaign_id="CC", ctype="COMPETITOR", market="M1", purpose="split"),
                 intent_key=ik10, generation=1, action_id="AS-ZZ-20261112-02",
                 name=SO.machine_name(["M1", fakes.FAKE_CODE, "COMPETITOR"], ik10[:8], prefix=""))
    for label, with_camp, why in (("vắng mặt trong dữ liệu", False, "chưa có trong dữ liệu thực thể"),
                                  ("kẹt PAUSED (nhóm tạo dở)", True, "nhóm tạo chưa xong")):
        w10 = SD.W()
        w10.camp("CX", "M1", "GENERIC", budget=100.0).ag("CX", "AX")
        w10.ents["C:CX"].mixed = True
        w10.kw("CX", "AX", "KX", "rivalco app", 0.5, d14=(28, 40, 10, 400))
        w10.kw("CX", "AX", "KY", "learn words", 0.5, d14=(84, 120, 40, 1200))
        if with_camp:
            w10.camp("CC", "M1", "COMPETITOR", status="PAUSED", name=rec10["name"], budget=10.0)
        sk10: list = []
        acts = _plan(w10, b10, lines=[_struct_line(rec10, NOW - timedelta(days=8))], skipped=sk10,
                     ledger=SD.ls([_exec("AS-ZZ-20261112-02", R.S10_SPLIT, K.CAMPAIGN, days_ago=8, campaign_id="CC")]))
        h.check(f"nodelete F1: S10 — camp đích COMPETITOR thế hệ 1 {label} → KHÔNG dựng thế hệ 2, ghi lý do",
                not any("_COMPETITOR_ap" in str(a.create_payload.get("name")) for a in _creates(acts, K.CAMPAIGN))
                and any(why in s for s in _skips(sk10, R.S10_SPLIT)), str(_skips(sk10, R.S10_SPLIT)))

    # ---- structure R2: key_content khai CẤP CAMP → term chủ đề K vào đúng camp K, không negative trong camp K
    core = fakes.sample_core()
    core["schema_version"] = 2
    core["content_themes"] = [{"name": "quiz", "label": "Luyện đề", "terms": {"*": ["quiz"]},
                               "compatible_with": ["dictionary"]}]
    core["content_theme_rules"] = {"exclusive_default": True, "core_terms_allowed_in_content_lines": True}
    bq = _bundle(fr)
    bq.core = fakes.core_obj(core)

    def quiz_world(with_k: bool) -> Any:
        w = SD.W()
        w.camp("C1", "M1", "GENERIC", name="M1_ZZ_Category_big").ag("C1", "A1", name="kw learn")
        w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(300, 600, 200, 9000))
        w.camp("CJ", "M1", "GENERIC", name="M1_ZZ_Broad_Quiz").ag("CJ", "AJ1", name="Quiz Generic")
        w.kw("CJ", "AJ1", "KJ", "quiz", 0.5, mt="BROAD", d14=(10, 20, 10, 400))
        w.st_row("CJ", "AJ1", "KJ", "quiz", "BROAD", "quiz n3 practice", "TARGETED", 8, 16, 8)
        w.st_row("CJ", "AJ1", "KJ", "quiz", "BROAD", "learn words fast", "TARGETED", 8, 16, 8)
        f = w.facts()
        if with_k:
            f.entities["C:CJ"].key_content = "quiz"     # như facts.py gán từ campaigns[].key_content
        return f
    acts = _plan(SD.W(), bq, facts=quiz_world(True))
    kq = [a for a in _creates(acts, K.KEYWORD, R.S1_HARVEST) if a.create_payload.get("text") == "quiz n3 practice"]
    nq = [a for a in _creates(acts, K.NEGATIVE, R.S1_HARVEST) if a.create_payload.get("text") == "quiz n3 practice"]
    h.check("structure R2: term chủ đề 'quiz' (camp khai key_content CẤP CAMP) → Exact vào chính camp quiz, KHÔNG "
            "negative Exact trong camp quiz",
            len(kq) == 1 and kq[0].entity.campaign_id == "CJ" and not nq,
            str([(a.entity.key(), a.op.value) for a in kq + nq]))
    kg = [a for a in _creates(acts, K.KEYWORD, R.S1_HARVEST) if a.create_payload.get("text") == "learn words fast"]
    h.check("structure R2: term chung không dời vào camp chuyên đề quiz (vào camp chung C1)",
            len(kg) == 1 and kg[0].entity.campaign_id == "C1", str([a.entity.key() for a in kg]))
    acts = _plan(SD.W(), bq, facts=quiz_world(False))
    kq = [a for a in _creates(acts, K.KEYWORD, R.S1_HARVEST) if a.create_payload.get("text") == "quiz n3 practice"]
    h.check("structure R2 (đối chứng): camp quiz KHÔNG khai key_content → term về camp chi nhiều nhất (hành vi cũ)",
            len(kq) == 1 and kq[0].entity.campaign_id == "C1", str([a.entity.key() for a in kq]))
    wt = SD.W()
    wt.camp("CJ", "M1", "GENERIC", name="M1_ZZ_Broad_Quiz").ag("CJ", "AJ1", name="Quiz Generic")
    wt.kw("CJ", "AJ1", "KJ", "quiz", 0.5, mt="BROAD", d14=(10, 20, 10, 400))
    wt.st_row("CJ", "AJ1", "KJ", "quiz", "BROAD", "learn words fast", "TARGETED", 8, 16, 8)
    ft = wt.facts()
    ft.entities["C:CJ"].key_content = "quiz"
    sk = []
    acts = _plan(SD.W(), bq, facts=ft, skipped=sk)
    h.check("structure R2: thị trường chỉ còn camp chuyên đề → term chung KHÔNG hái (báo lý do), không negative",
            not [a for a in acts if a.rule_id == R.S1_HARVEST]
            and any("camp chuyên đề" in s for s in _skips(sk, R.S1_HARVEST)), str(_skips(sk, R.S1_HARVEST)))

    # ---- structure R6: camp Discovery suy từ TÊN, keyword Broad → không A17; Exact loại khác vẫn A17
    w = SD.W()
    w.camp("CD", "M1", "DISCOVERY").ag("CD", "AB", name="broad")
    w.ag("CD", "ASM", name="search match", sm=True)
    w.kw("CD", "AB", "KD1", "learn words", 1.0, mt="BROAD", d14=(100, 100, 10, 1000))
    w.ents["C:CD"].ctype_source = M.CtypeSource.NAME.value
    h.check("structure R6: camp Discovery (loại suy từ tên) chạy keyword Broad chung → KHÔNG A17 (không hạ về chỉ giảm)",
            D.name_type_mismatch(w.facts(), b) == [], str([(d.code, d.detail) for d in D.name_type_mismatch(w.facts(), b)]))
    w2 = SD.W()
    w2.camp("CD", "M1", "DISCOVERY").ag("CD", "AE", name="exact")
    w2.kw("CD", "AE", "KD2", "rivalco app", 1.0, mt="EXACT", d14=(100, 100, 10, 1000))
    w2.ents["C:CD"].ctype_source = M.CtypeSource.NAME.value
    dg = D.name_type_mismatch(w2.facts(), b)
    h.check("structure R6: camp tên Discovery mà chi là keyword EXACT đối thủ → vẫn A17",
            len(dg) == 1 and dg[0].detail.get("keyword_type") == CT.COMPETITOR.value, str([d.detail for d in dg]))

    # ---- structure R8: keyword bảo vệ đang chạy Exact ở camp CATEGORY → khuôn ADVANTAGE dựng bằng NGÂN SÁCH DI TRÚ
    b8 = _bundle(fr, template={"BRAND": "required", "COMPETITOR": "off", "CATEGORY": "required",
                               "ADVANTAGE": "required", "DISCOVERY": "off"})
    c8 = fakes.sample_core()
    c8["protected_keywords"][0]["seeds"] = {"M1": [fakes.CORE_TERM]}
    b8.core = fakes.core_obj(c8)

    def adv_world(seed_live: bool) -> SD.W:
        w = SD.W()
        w.camp("CB", "M1", "BRAND").ag("CB", "AB")
        w.kw("CB", "AB", "KB", "zzapp", 1.0, d14=(10, 20, 10, 200))
        w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
        w.kw("C1", "A1", "K1", "learn words", 1.0, d14=(20, 30, 15, 300))
        if seed_live:
            w.kw("C1", "A1", "K2", fakes.CORE_TERM, 1.0, d14=(30, 40, 20, 400))
        return w
    acts = _plan(adv_world(True), b8)
    adv = [a for a in _creates(acts, K.CAMPAIGN, R.S5_NEW_CAMPAIGN) if "_ADVANTAGE_ap" in str(a.create_payload["name"])]
    grp = [a for a in acts if adv and a.group_id == adv[0].group_id]
    cut = next((a for a in grp if a.field == M.Field.DAILY_BUDGET and a.entity.key() == "C:C1"), None)
    seeds8 = [a.create_payload.get("text") for a in grp if a.op == M.Op.CREATE and a.entity.kind == K.KEYWORD]
    h.check("structure R8: keyword bảo vệ đang chạy Exact ở camp CATEGORY → vẫn là hạt giống, dựng camp ADVANTAGE",
            len(adv) == 1 and seeds8 == [fakes.CORE_TERM], str((len(adv), seeds8)))
    h.check("structure R8: nhóm di trú — bước 0 hạ ngân sách camp gốc đúng X, camp mới ngân sách = X, không tiêu quỹ thử",
            cut is not None and cut.group_seq == 0 and cut.direction == M.Direction.DOWN and bool(adv)
            and abs(float(adv[0].create_payload["dailyBudgetAmount"]) - (float(cut.before) - float(cut.after))) < 0.01
            and not adv[0].is_experiment and adv[0].evidence.get("source_campaign_id") == "C1",
            str((cut and (cut.before, cut.after, cut.group_seq), adv and (adv[0].create_payload.get("dailyBudgetAmount"),
                                                                           adv[0].is_experiment))))
    acts = _plan(adv_world(False), b8)
    adv0 = [a for a in _creates(acts, K.CAMPAIGN, R.S5_NEW_CAMPAIGN) if "_ADVANTAGE_ap" in str(a.create_payload["name"])]
    h.check("structure R8 (đối chứng): hạt giống chưa chạy ở đâu → camp ADVANTAGE ngân sách 'mới hoàn toàn' từ quỹ thử",
            len(adv0) == 1 and adv0[0].is_experiment
            and not [a for a in acts if a.field == M.Field.DAILY_BUDGET and a.entity.key() == "C:C1"],
            str([(a.create_payload.get("dailyBudgetAmount"), a.is_experiment) for a in adv0]))
    wd = adv_world(True)
    wd.camp("CA", "M1", "ADVANTAGE").ag("CA", "AV")
    wd.kw("CA", "AV", "KV", fakes.CORE_TERM + " app", 1.0, d14=(5, 10, 5, 100))
    acts = _plan(wd, b8)
    cp = [a for a in _creates(acts, K.KEYWORD, R.S10_SPLIT) if a.create_payload.get("text") == fakes.CORE_TERM]
    h.check("structure R8: thị trường đã có camp ADVANTAGE (allow_split) mà keyword bảo vệ chỉ ở CATEGORY → S10 tạo bản "
            "Exact ở camp ADVANTAGE (S12 tạm dừng bản cũ khi bản mới có hiển thị)",
            len(cp) == 1 and cp[0].entity.campaign_id == "CA" and cp[0].direction == M.Direction.NONE,
            str([(a.entity.key(), a.direction) for a in cp]))
    acts = _plan(wd, _bundle(fr, markets={"M1": {"allow_create": True, "allow_split": False}}))
    h.check("structure R8: thị trường KHÔNG mở allow_split → không tạo bản ở camp ADVANTAGE",
            not [a for a in _creates(acts, K.KEYWORD, R.S10_SPLIT) if a.create_payload.get("text") == fakes.CORE_TERM])


# ----------------------------------------------------------------------------------------------- F1 / G28
def _f1(h: Harness, fr) -> None:
    """Hai app cùng tổ chức khai CÙNG token brand: app anh em YY khai trùng token 'zzapp' của ZZ, alias dài hơn
    'zzapp plus' (luật F1, SPEC v3 §A.6.1)."""
    from asa_autopilot import diagnose as D, guards as GD
    proj = fakes.sample_projects()
    proj["projects"][fakes.FAKE_SIBLING]["brand_tokens"] = ["zzapp"]
    fr.write_json(fr.root / "config" / "projects.json", proj)
    pf = fakes.sample_asa_portfolio()
    pf["sibling_brand_aliases"] = {fakes.FAKE_SIBLING: r"zzapp\s*plus"}
    fr.write_json(fr.root / "config" / "asa_portfolio.json", pf)
    fakes._clear_caches()
    br = D.load_brands(fakes.FAKE_CODE)
    h.check("F1 diagnose: token anh em trùng nguyên văn token brand chủ → 'zzapp' là brand CHỦ",
            br.is_owner_brand("zzapp") and not br.is_sibling("zzapp"))
    h.check("F1 diagnose: 'zzapp dictionary' → brand chủ; 'zzapp plus' (alias anh em dài hơn) → anh em",
            br.is_owner_brand("zzapp dictionary") and br.is_sibling("zzapp plus") and not br.is_owner_brand("zzapp plus"))
    rt = D.Router(br, None)
    h.check("F1 route_term: 'zzapp plus' → bỏ; 'zzapp dictionary' → BRAND",
            rt.route("zzapp plus", "M1").ctype is None and rt.route("zzapp dictionary", "M1").ctype == CT.BRAND)
    b = _bundle(fr)

    def g28(text: str):
        a = M.Action(action_id="AS-ZZ-20261107-01", product="ZZ", rule_id=R.S1_HARVEST,
                     entity=M.EntityRef(K.KEYWORD, "C1", "A1", None, text, "EXACT"), field=M.Field.EXISTENCE,
                     op=M.Op.CREATE, before=None, after=None, direction=M.Direction.UP, cell="M1|BRAND",
                     create_payload={"text": text, "matchType": "EXACT", "bidAmount": 0.5, "status": "ACTIVE"})
        return GD.g28_brand(a, SimpleNamespace(bundle=b, facts=None), M.Phase.PLAN, None)
    r1, r2 = g28("zzapp dictionary"), g28("zzapp plus")
    h.check("G28 khớp dài nhất: 'zzapp dictionary' tạo được; 'zzapp plus' (anh em dài hơn) bị chặn",
            r1.outcome == M.GuardOutcome.PASS and r2.outcome == M.GuardOutcome.BLOCK, f"{r1.detail} | {r2.detail}")


if __name__ == "__main__":
    import tempfile
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    p, t, f = run(Path(tempfile.mkdtemp(prefix="asa_template_")))
    print(f"{p}/{t}")
    sys.exit(0 if p == t else 1)
