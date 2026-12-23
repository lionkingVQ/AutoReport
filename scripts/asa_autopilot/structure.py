"""structure — luật đổi khung S1–S12 của ASA Autopilot (plan §4.3, A8–A10; SPEC v3 §C.4.2).

    plan_structure(facts, alloc, quality, diags, ledger_state, memory, bundle, ctx, *,
                   siblings=None, numeric_actions=None, id_start=501, skipped=None, lines=None) -> list[model.Action]
    post_classify(actions, bundle, facts, diags, *, day) -> None     (sau policy.classify: camp mixed / A17 chỉ giảm)
    killed_alerts(facts, *, killed, now) -> list[dict]                (P1 mỗi lượt khi KILL còn thực thể máy tạo bật)

SPEC v3 (chủ sở hữu chốt 11/11/2026 — máy được TẠO và TẠM DỪNG / BẬT LẠI, KHÔNG BAO GIỜ xoá):
- S5 = BỘ DỰNG KHUÔN 5 nhóm × thị trường (BRAND → ADVANTAGE → DISCOVERY → CATEGORY → COMPETITOR) ở thị trường opt-in
  `control.structure.markets[M].allow_create`; không có khối `structure` → không dựng khuôn (§C.5). Hạt giống chỉ từ
  nguồn tất định (search term thật, keyword đang sống, brand_tokens, protected_keywords.seeds). Tên camp do Python dựng
  (`structops.machine_name`, đuôi ap<intent8>); dựng lại sau khi thua qua `structops.generation_allowed`. Mỗi camp là MỘT
  nhóm nguyên tử, chỗ giữ chỗ theo NHÃN (I17: "NEW:<M>_<LOẠI>:camp", ":ag_exact", ":ag_broad", ":ag_sm").
- S10 tách camp trộn (khai `mixed`, `allow_split`): bản Exact ở camp đích → chờ settle_days → tạm dừng gốc; camp đích
  chưa có → dựng bằng ngân sách DI TRÚ (hạ gốc → đọc lại khớp → bật camp mới bằng đúng phần đã hạ).
- Camp chưa phân loại (UNKNOWN — chủ sở hữu chốt 11/11/2026): máy không đụng — mọi nhóm lệnh chạm camp UNKNOWN bị bỏ ở
  commit (chốt chung policy._Planner.unclassified); S10 không tách camp UNKNOWN; S5 không dựng camp ở thị trường còn
  camp UNKNOWN (kể cả đang dừng) — dòng việc người + cảnh báo CHUA_PHAN_LOAI.
- S11 negative chéo (`allow_cross_negative`): N1 ở Discovery, N3 ở camp có Broad / Search Match; đồng bộ hai chiều bằng
  tạm dừng / bật lại negative (F3). S12: cùng chữ Exact ở ≥ 2 camp → tạm dừng bản thừa sau khi bản giữ có hiển thị.
- S1 định tuyến qua `diagnose.route_term` (đối thủ → COMPETITOR, keyword bảo vệ → ADVANTAGE); S8 có bước chép keyword +
  bật trong cùng nhóm (F6), mặc định TẮT bằng policy `structure.audience.enabled`.
- Thực thể của test đang mở (testing_asa.frozen_entities) không bị luật đổi khung nào đụng.

- Mọi thứ mới: is_experiment=True, experiment_cost_cap, win_condition; tiêu từ quỹ thử nghiệm (alloc.experiment_cap).
- Camp / ad group mới LUÔN tạo PAUSED (payload status=PAUSED), bật ở action con cùng nhóm nguyên tử.
- Nhóm nguyên tử: group_id chung, group_seq tăng dần; seq>0 chỉ chạy khi seq-1 EXECUTED (executor).
- Harvest term brand chủ → chỉ thêm từ khoá vào camp Brand, KHÔNG negative ở Discovery (cấm negative brand).
- Thực thể chưa có id (tạo trong cùng nhóm) mang id giữ chỗ "new:<tên>" — executor thay bằng created_id của
  action cha (parent_action_id).
- KHÔNG BAO GIỜ: negative khớp brand chủ / anh em; harvest term chứa brand anh em / đối thủ; harvest term mà app anh
  em đang bid cùng thị trường; xoá thực thể. Không đọc được alias brand → bỏ S1/S2 (fail-closed).
- Thiếu dữ liệu CPP (S7) / đối tượng (S8) → bỏ qua và thêm Diag A13 vào `diags` (nếu là list).
"""
from __future__ import annotations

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
from asa_autopilot import diagnose as D  # noqa: E402
from asa_autopilot import policy as P  # noqa: E402
from asa_autopilot.diagnose import fnum, fint, fpct, round_down  # noqa: E402

R = M.RuleId
K = M.EntityKind
CT = M.CampaignType
UP, DOWN, NONE = M.Direction.UP, M.Direction.DOWN, M.Direction.NONE
TYPE_LABEL = {M.CampaignType.BRAND.value: "Brand", M.CampaignType.GENERIC.value: "Generic",
              M.CampaignType.COMPETITOR.value: "Competitor", M.CampaignType.DISCOVERY.value: "Discovery",
              M.CampaignType.ADVANTAGE.value: "Advantage"}
# SPEC v3 §C.4.2 mục 1 — thứ tự ưu tiên dựng khuôn và loại có keyword Exact (loại camp "giữ chữ")
TEMPLATE_ORDER = (CT.BRAND, CT.ADVANTAGE, CT.DISCOVERY, CT.GENERIC, CT.COMPETITOR)
EXACT_TYPES = frozenset({CT.BRAND.value, CT.GENERIC.value, CT.COMPETITOR.value, CT.ADVANTAGE.value})
SEED_MIN_INSTALLS = 5          # §C.4.2: term khớp brand / đối thủ / chung có ≥ 5 install 28 ngày
COMPETITOR_SEED_CPI_X = 1.0    # COMPETITOR: CPI ≤ 1,0 × KPI ô
CATEGORY_SEED_CPI_X = 0.9      # CATEGORY: CPI ≤ 0,9 × KPI ô
S10_MIGRATE_MAX_CUT = 0.50     # hạ ngân sách camp gốc mỗi bước ≤ 50% (trần cứng writer)
TOKEN_DELTA = 0.01             # Δ chi tháng "trung tính" của lệnh bật camp di trú (đã hạ đúng phần đó ở camp gốc)
def cell_txt(cell: Optional[str]) -> str:
    return f"{D.cell_market(cell) or '?'} {TYPE_LABEL.get(D.cell_ctype(cell), D.cell_ctype(cell))}"


REENABLE_MAX_PER_DAY_DEFAULT = 5   # S9: policy.structure.reenable_max_per_day nếu có khai
S3_MIN_NAMED_SHARE = 0.50          # S3: phần chi có chữ search term ≥ 50% chi của từ khoá mới xét "lệch term"
S4_REENABLE_BLOCK_DAYS = 90        # S4: máy đã tắt Search Match ở ad group trong 90 ngày → không bật lại vì 0 dòng AUTO


class _S:
    def __init__(self, facts, alloc, quality, diags, ledger_state, memory, bundle, ctx, siblings, numeric_actions,
                 id_start, skipped, lines=None):
        self.pl = P._Planner(facts, alloc, quality, diags, ledger_state, memory, bundle, ctx, id_start, skipped)
        self.facts, self.alloc, self.b, self.ctx, self.ls = facts, alloc, bundle, ctx, ledger_state
        self.diags = diags
        self.v = self.pl.v
        self.now, self.today = self.pl.now, self.pl.today
        self.stamp = self.today.strftime("%Y%m%d")
        self.n = id_start
        self.out: list[M.Action] = []
        self.used: set[str] = {a.entity.key() for a in (numeric_actions or [])}
        self.numeric: list[M.Action] = list(numeric_actions or [])   # lệnh số đã nhận (tính độ phủ cốt lõi)
        sib = siblings if isinstance(siblings, pd.DataFrame) else D.df_or_empty(facts.sibling_kw)
        self.sib = set()
        if not sib.empty and {"market", "keyword"} <= set(sib.columns):
            self.sib = {(str(m), D.norm(k)) for m, k in zip(sib["market"], sib["keyword"])}
        try:
            self.brands: Optional[D.Brands] = D.load_brands(bundle.product)
            self.brand_err = ""
        except Exception as e:  # noqa: BLE001
            self.brands, self.brand_err = None, str(e)
        a = alloc
        cap = a.experiment_cap if a is not None else float(bundle.p("structure.experiment_budget_pct", 0.10)) * \
            float(bundle.budget_month)
        self.exp_left = float(cap) - float(a.experiment_spend_mtd if a is not None else 0.0)
        self.kill = bundle.p("structure.new_thing_kill", {}) or {}
        self.eval_days = int(bundle.p("structure.new_thing_eval_days", 14))
        # ---- SPEC v3
        self.lines: list[dict] = list(lines or [])          # dòng sổ ĐÃ kiểm chuỗi băm (generation_allowed, test)
        self.router = D.make_router(facts, bundle, brands=self.brands, core=self.pl.core)
        try:
            from asa_autopilot import testing_asa as TA
            self.test_frozen: set[str] = {str(x) for x in TA.frozen_entities(self.lines, now=self.now)}
        except Exception as e:  # noqa: BLE001 — không đọc được test đang mở: coi mọi thực thể máy tạo cho test là đóng băng
            self.test_frozen = {str(k) for k, r in (getattr(facts, "created", None) or {}).items()
                                if (r or {}).get("purpose") == "test"}
            self.skip("*", R.S5_NEW_CAMPAIGN, f"không đọc được test đang mở ({type(e).__name__}) — giữ nguyên thực thể test")
        try:
            from asa_autopilot import config as CFG
            self.cfg = CFG
            self.smk: dict[str, dict[str, bool]] = CFG.structure_markets(bundle.control or {})
        except Exception as e:  # noqa: BLE001 — control.structure đọc lỗi: không dựng khuôn / tách / negative chéo
            self.cfg, self.smk = None, {}
            self.skip("*", R.S5_NEW_CAMPAIGN, f"control.structure không đọc được: {e}")
        self.code = str(bundle.product)

    # ---------------------------------------------------------------- tiện ích
    def sp(self, path: str, default: Any) -> Any:
        v = self.b.p(path, default)
        return default if v is None else v

    def skip(self, key: str, rule: M.RuleId, why: str) -> None:
        self.pl.skip(key, rule, why)

    def nid(self) -> str:
        i = f"PENDING-{self.n}"
        self.n += 1
        return i

    def count_recent(self, rules: set[str], days: int, *, op: Optional[str] = None, kind: Optional[str] = None) -> int:
        """Số action đã chạy của các luật này trong `days` ngày (days=1 → hôm nay theo múi giờ org)."""
        n = 0
        for a in D.executed_actions(self.ls):
            if str(D._val(a.get("rule_id"))) not in rules:
                continue
            if op and str(D._val(a.get("op"))) != op:
                continue
            if kind and str(D._val((a.get("entity") or {}).get("kind"))) != kind:
                continue
            t = D.exec_time(a)
            if t is None:
                continue
            if days <= 1:
                if P.local_today(t, self.b.timezone) == self.today:
                    n += 1
            elif t >= self.now - timedelta(days=days):
                n += 1
        return n

    def campaigns(self, market: Optional[str] = None, ctype: Optional[str] = None, *, enabled: bool = True
                  ) -> list[tuple[str, M.EntityState]]:
        out = []
        for key, c in D.entities_of(self.facts, K.CAMPAIGN):
            if c.deleted or (enabled and not D.is_enabled(c)):
                continue
            mkt, ct = D.entity_market_ctype(self.facts, c)
            if (market is None or mkt == market) and (ctype is None or ct == ctype):
                out.append((key, c))
        return out

    def experiment_ok(self, cost: float, key: str, rule: M.RuleId) -> bool:
        if cost > self.exp_left + 1e-9:
            self.skip(key, rule, f"quỹ thử nghiệm còn {fnum(max(0.0, self.exp_left))} USD < {fnum(cost)} USD")
            return False
        return True

    def win(self, k: float) -> dict:
        return {"metric": "cpi", "max": round(k, 4), "eval_after_days": self.eval_days,
                "kill": {"spend_x_kpi": float(self.kill.get("spend_x_kpi", 5.0)),
                         "cpi_x_kpi": float(self.kill.get("cpi_x_kpi", 1.5)), "kpi": round(k, 4)},
                "on_fail": "PAUSE"}

    def create(self, rule: M.RuleId, ref: M.EntityRef, payload: dict, direction: M.Direction, cell: Optional[str],
               reason: str, evidence: dict, *, group: Optional[str] = None, seq: int = 0,
               parent: Optional[str] = None, exp_cap: float = 0.0, k: Optional[float] = None,
               delta: float = 0.0) -> M.Action:
        summary = {x: payload.get(x) for x in ("name", "text", "matchType", "bidAmount", "dailyBudgetAmount", "status",
                                               "defaultBidAmount", "productPageId") if x in payload}
        return M.Action(
            action_id=self.nid(), product=self.b.product, rule_id=rule, entity=ref, field=M.Field.EXISTENCE,
            op=M.Op.CREATE, before=None, after=summary, direction=direction, cell=cell, reason_vi=reason,
            evidence={a: (round(b, 4) if isinstance(b, float) and not math.isinf(b) else b) for a, b in evidence.items()},
            expectation={"metric": "cpi", "max": round(k, 4)} if k else {"metric": "exists"},
            eval_after_days=self.eval_days, rollback_rule={"type": "pause_if_lose", "revert_to": "PAUSED"},
            month_spend_delta=round(delta, 2), is_experiment=exp_cap > 0, experiment_cost_cap=round(exp_cap, 2),
            win_condition=self.win(k) if (exp_cap > 0 and k) else {}, create_payload=dict(payload),
            group_id=group, group_seq=seq, parent_action_id=parent)

    def setf(self, rule: M.RuleId, ref: M.EntityRef, fld: M.Field, before: Any, after: Any, direction: M.Direction,
             cell: Optional[str], reason: str, evidence: dict, *, group: Optional[str] = None, seq: int = 0,
             parent: Optional[str] = None, exp_cap: float = 0.0, k: Optional[float] = None, delta: float = 0.0,
             rollback: Optional[dict] = None) -> M.Action:
        return M.Action(
            action_id=self.nid(), product=self.b.product, rule_id=rule, entity=ref, field=fld, op=M.Op.SET,
            before=before, after=after, direction=direction, cell=cell, reason_vi=reason,
            evidence={a: (round(b, 4) if isinstance(b, float) and not math.isinf(b) else b) for a, b in evidence.items()},
            expectation={"metric": "cpi", "max": round(k, 4)} if k else {"metric": "state", "value": after},
            eval_after_days=self.eval_days, rollback_rule=rollback or {"type": "none"}, month_spend_delta=round(delta, 2),
            is_experiment=exp_cap > 0, experiment_cost_cap=round(exp_cap, 2),
            win_condition=self.win(k) if (exp_cap > 0 and k) else {}, group_id=group, group_seq=seq,
            parent_action_id=parent)

    def commit(self, acts: list[M.Action], *, exp_cost: float = 0.0) -> bool:
        """Nhận cả nhóm hoặc bỏ cả nhóm (1 action / thực thể; người sửa / hold trên thực thể có sẵn)."""
        keys = [a.entity.key() for a in acts]
        # trong MỘT nhóm nguyên tử, cùng thực thể được tạo rồi bật (CREATE → SET STATUS); giữa các nhóm thì không
        if any(k in self.used for k in set(keys)):
            self.skip(keys[0], acts[0].rule_id, "thực thể đã có action khác hôm nay")
            return False
        # Camp chưa phân loại (UNKNOWN): máy không đụng — chốt chung với luật số (policy._Planner.unclassified);
        # một bước chạm camp chưa phân loại ⇒ bỏ cả nhóm
        for a in acts:
            why = self.pl.unclassified(a)
            if why:
                self.skip(a.entity.key(), R.R0_FREEZE, why)
                return False
        for a in acts:
            if a.op == M.Op.SET:
                why = self.pl.human_freeze(a.entity.key(), a.field.value)
                if why:
                    self.skip(a.entity.key(), R.R0_FREEZE, f"{a.rule_id.value}: {why}")
                    return False
        # Đặc tính cốt lõi (pcore): lệnh gỡ làm độ phủ cốt lõi < tối thiểu → bỏ cả nhóm. Tính trước: lệnh số đã nhận,
        # lệnh đổi khung đã nhận, và các bước trước trong CÙNG nhóm (keyword Exact tạo cùng nhóm = độ phủ dời sang).
        for i, a in enumerate(acts):
            cv = self.pl.core_violations(a, extra_prior=self.numeric + self.out + acts[:i])
            if cv:
                manual = ""
                if a.rule_id == R.S6_PAUSE_LOSER:
                    manual = ("người cân nhắc: tách keyword cốt lõi sang ad group/camp riêng (tạo PAUSED) rồi mới dừng "
                              "phần thua, hoặc giữ camp và để luật bid hạ dần về sàn cốt lõi")
                self.pl.core_skip(a.entity.key(), a.rule_id, f"{a.rule_id.value}: không làm — " + "; ".join(cv),
                                  manual=manual)
                return False
        self.out.extend(acts)
        self.used.update(keys)
        self.exp_left -= exp_cost
        return True

    def test_entity(self, e: Optional[M.EntityState]) -> bool:
        """Thực thể (hoặc camp / ad group chứa nó) do máy tạo cho một test đang mở — luật đổi khung không đụng (§D.5)."""
        if e is None or not self.test_frozen:
            return False
        r = e.ref
        return any(str(x) in self.test_frozen for x in (r.campaign_id, r.adgroup_id, r.keyword_id) if x)

    def frozen(self, key: str, e: Optional[M.EntityState], rule: M.RuleId) -> bool:
        if e is None:
            return False
        if self.test_entity(e):
            self.skip(key, R.R0_FREEZE, f"{rule.value}: thực thể thuộc test đang mở — đóng băng tới khi test kết thúc")
            return True
        why = self.pl.hard_freeze(key, e)
        if why:
            self.skip(key, R.R0_FREEZE, f"{rule.value}: {why}")
            return True
        return False

    def diag_missing(self, source: str, rule: M.RuleId) -> None:
        if isinstance(self.diags, list):
            self.diags.append(M.Diag(code="A13", entity_key=None, cell=None, priority="P3",
                                     detail={"source": source, "rule": rule.value, "missing": True,
                                             "note": f"thiếu dữ liệu {source} — bỏ qua {rule.value}"}))

    def cell_of(self, e: M.EntityState) -> Optional[str]:
        mkt, ct = D.entity_market_ctype(self.facts, e)
        return D.cell_key(mkt, ct)

    def bid_cap(self, cell: Optional[str]) -> float:
        k = D.kpi_cell(self.alloc, self.b, cell)
        return min(k, self.pl.hard["bid_x_kpi"] * D.kpi_market(self.b, D.cell_market(cell)))

    # ---------------------------------------------------------------- S1 harvest
    def s1_harvest(self) -> None:
        if self.brands is None:
            self.skip("*", R.S1_HARVEST, f"không đọc được alias brand: {self.brand_err}")
            return
        h = self.sp("structure.harvest", {}) or {}
        max_kw = int(h.get("max_per_day", 10)) - self.count_recent({R.S1_HARVEST.value}, 1, op="CREATE",
                                                                   kind=K.KEYWORD.value)
        max_ag = int(h.get("max_new_adgroups_per_day", 2)) - self.count_recent({R.S1_HARVEST.value}, 1, op="CREATE",
                                                                               kind=K.ADGROUP.value)
        n_kw = 0
        new_ag: dict[str, dict] = {}     # campaign_id → {"create": Action, "enable": Action, "acts": [...], "cost": x}
        taken: set[tuple[str, str]] = set()
        # SPEC v3 §C.4.2 mục 2: nguồn hái = ad group Broad / Search Match ở MỌI ô; ô đích theo route_term (đối thủ →
        # COMPETITOR, keyword bảo vệ → ADVANTAGE hoặc CATEGORY + hàng chờ, brand anh em / chữ cấm → bỏ)
        for c in D.harvest_candidates(self.facts, self.alloc, self.b, self.brands, self.v, router=self.router):
            if n_kw >= max_kw:
                break
            mkt, term = c["market"], c["term"]
            key0 = f"term={term}|{mkt}"
            if (mkt, term) in taken:
                continue
            if self.brands.is_sibling(term):
                self.skip(key0, R.S1_HARVEST, "term là brand app anh em (khớp dài nhất)")
                continue
            if self.pl.core is None:
                # thêm từ khoá = tăng chi: không kiểm được chữ cấm của sản phẩm → không hái (đọc lỗi = từ chối)
                self.skip(key0, R.S1_HARVEST, "thiếu đặc tính cốt lõi sản phẩm — không kiểm được chữ cấm, không hái")
                continue
            forb = self.pl.core.forbidden_hits(term, "asa_harvest")
            if forb:
                self.pl.core_skip(key0, R.S1_HARVEST, f"S1_HARVEST: term '{term}' trúng chữ cấm của sản phẩm "
                                                      f"({'; '.join(forb)[:200]}) — không hái")
                continue
            if (mkt, term) in self.sib:
                self.skip(key0, R.S1_HARVEST, "app anh em đang bid cùng từ khoá × thị trường")
                continue
            why = self.pl.up_block(mkt)
            if why:
                self.skip(key0, R.S1_HARVEST, why)
                continue
            src = D.campaign_of(self.facts, c["source_campaign_id"])
            if src is None or not D.is_enabled(src) or self.frozen(src.ref.key(), src, R.S1_HARVEST):
                continue
            if term in D.negative_texts(self.facts, src.ref.campaign_id):
                continue
            targets = [(k, x) for k, x in self.campaigns(mkt, c["target_ctype"]) if not self.pl.hard_freeze(k, x)
                       and not self.test_entity(x) and not x.mixed]
            if not targets:
                self.skip(key0, R.S1_HARVEST, f"chưa có camp {TYPE_LABEL.get(c['target_ctype'])} đang chạy ở {mkt}"
                          + (" (keyword bảo vệ chờ dựng camp Advantage)" if c.get("queued") else ""))
                continue
            kc = c.get("key_content")
            # camp chuyên đề (key_content khai CẤP CAMP) chỉ nhận term cùng chủ đề / chủ đề tương thích — term chung hoặc
            # chủ đề khác không bị dời vào đó (kèm negative ở camp nguồn) chỉ vì camp chung đã khai mixed
            themed = [(k, x) for k, x in targets if not self.theme_camp_ok(x, kc)]
            if themed:
                targets = [(k, x) for k, x in targets if self.theme_camp_ok(x, kc)]
                if not targets:
                    self.skip(key0, R.S1_HARVEST, f"chỉ có camp chuyên đề "
                                                  f"{', '.join(sorted({str(x.key_content) for _k, x in themed}))} ở "
                                                  f"{mkt} — term {'chung' if not kc else 'chủ đề ' + kc} không dời vào")
                    continue
            if kc:      # content theme K → ưu tiên camp có ad group mang key_content = K (§C.4.2 mục 2 bước 6)
                # structure R2: key_content khai ở CẤP CAMP (campaigns[].key_content) cũng tính — ad group không kế thừa
                # key_content của camp trong facts, bỏ qua thì term của camp chuyên đề K bị dời sang camp khác + negative
                # Exact đặt ngay trong camp K
                with_k = [(k, x) for k, x in targets if str(getattr(x, "key_content", None) or "") == kc or any(
                    str(a.key_content or "") == kc and D.is_enabled(a)
                    for _ak, a in D.entities_of(self.facts, K.ADGROUP) if str(a.ref.campaign_id) == str(x.ref.campaign_id))]
                targets = with_k or targets
            tkey, tc = max(targets, key=lambda kv: (self.v.stat("campaign", kv[0], 14)["spend"], kv[0]))
            # nguồn Broad / Search Match nằm ngay trong camp đích: thêm Exact cùng camp, KHÔNG negative cấp camp
            # (negative Exact cấp camp ở chính camp đích sẽ chặn luôn keyword mới)
            same_camp = str(tc.ref.campaign_id) == str(src.ref.campaign_id)
            tcell, k = c["target_cell"], c["kpi_cell"]
            cap = self.bid_cap(tcell)
            cand = [float(h.get("start_bid_max_x_bidcap", 0.8)) * cap]
            want = float(h.get("start_bid_x_cpt", 1.1)) * c["cpt28"] if c["cpt28"] else None
            if want is not None:
                cand.append(want)
            bid = round_down(min(cand))
            if bid < 0.01:
                continue
            if want is None or bid < round_down(want) - 0.005:
                # Bid khởi điểm bị trần kẹp dưới mức CPT thực của term → từ khoá Exact mới thua đấu giá, còn negative
                # đi kèm chặn đúng truy vấn đang ra install ở camp nguồn. Không harvest.
                self.skip(key0, R.S1_HARVEST, (f"bid khởi điểm {fnum(bid)} USD < {fnum(want)} USD "
                                               f"({h.get('start_bid_x_cpt', 1.1)} × CPT 28 ngày) do trần bid — từ khoá "
                                               "mới sẽ thua đấu giá" if want is not None else
                                               "không có CPT 28 ngày của term để đặt bid khởi điểm"))
                continue
            cost = float(self.kill.get("spend_x_kpi", 5.0)) * k
            if not self.experiment_ok(cost, key0, R.S1_HARVEST):
                continue
            ags = [a for a in D.exact_adgroups(self.facts, tc.ref.campaign_id) if D.is_enabled(a)
                   and not self.pl.hard_freeze(a.ref.key(), a)]
            if kc and ags:
                ags = [a for a in ags if str(a.key_content or getattr(tc, "key_content", None) or "") == kc] or ags
            reason = (f"Search term '{term}' (camp nguồn {src.name or src.ref.campaign_id}): {fint(c['installs28'])} "
                      f"install 28 ngày, CPI {fnum(c['cpi28'])} USD = {fnum(c['cpi28'] / k)} × KPI ô đích; CPT "
                      f"{fnum(c['cpt28'])} USD → thêm từ khoá Exact bid {fnum(bid)} USD vào camp "
                      f"{tc.name or tc.ref.campaign_id} ({c.get('route_why') or 'định tuyến'})")
            nreason = f"Đi kèm harvest '{term}' → negative Exact ở camp nguồn để không tự đấu giá"
            ev = {k2: c[k2] for k2 in ("installs28", "spend28", "taps28", "cpi28", "cpt28", "kpi_cell")}
            ev.update({"route": c.get("route_why"), "key_content": kc, "advantage_queue": bool(c.get("queued"))})
            no_neg = same_camp or self.brands.is_family(term)
            neg_payload = {"text": term, "matchType": "EXACT", "campaignId": src.ref.campaign_id, "status": "ACTIVE"}
            neg_ref = M.EntityRef(K.NEGATIVE, src.ref.campaign_id, None, None, term, "EXACT")
            kw_payload = {"text": term, "matchType": "EXACT", "bidAmount": bid, "currency": self.b.currency,
                          "status": "ACTIVE", "campaignId": tc.ref.campaign_id}
            if ags:
                ag = sorted(ags, key=lambda a: a.ref.key())[0]
                gid = f"S1-{mkt}-{self.stamp}-{n_kw + 1:02d}"
                kw_payload["adGroupId"] = ag.ref.adgroup_id
                kw = self.create(R.S1_HARVEST, M.EntityRef(K.KEYWORD, tc.ref.campaign_id, ag.ref.adgroup_id, None, term,
                                                           "EXACT"), kw_payload, UP, tcell, reason, ev, group=gid, seq=0,
                                 exp_cap=cost, k=k)
                neg = None if no_neg else self.create(
                    R.S1_HARVEST, neg_ref, neg_payload, DOWN, self.cell_of(src), nreason,
                    {"term": term}, group=gid, seq=1, parent=kw.action_id)
                if self.commit([kw] + ([neg] if neg else []), exp_cost=cost):
                    n_kw += 1
                    taken.add((mkt, term))
                continue
            # chưa có ad group Exact → tạo (PAUSED) → bật → keyword → negative, cùng nhóm cho mọi term của camp này
            cid = tc.ref.campaign_id
            g = new_ag.get(cid)
            head: list[M.Action] = []
            if g is None:
                if max_ag <= 0:
                    self.skip(key0, R.S1_HARVEST, "đã đủ hạn mức ad group mới hôm nay")
                    continue
                name = f"{mkt}_{self.b.product}_Exact_auto_{self.stamp}"
                ag_ref = M.EntityRef(K.ADGROUP, cid, f"new:{name}")
                gid = f"S1-AG-{mkt}-{self.stamp}-{len(new_ag) + 1:02d}"
                ag_payload = {"name": name, "campaignId": cid, "status": "PAUSED", "defaultBidAmount": bid,
                              "automatedKeywordsOptIn": False, "pricingModel": "CPC", "currency": self.b.currency}
                cr = self.create(R.S1_HARVEST, ag_ref, ag_payload, UP, tcell,
                                 f"Camp {tc.name or cid} chưa có ad group Exact → tạo ad group '{name}' ở trạng thái "
                                 f"PAUSED để nhận từ khoá harvest", {"campaign_id": cid}, group=gid, seq=0,
                                 exp_cap=0.0)
                en = self.setf(R.S1_HARVEST, ag_ref, M.Field.STATUS, "PAUSED", "ENABLED", UP, tcell,
                               f"Bật ad group '{name}' sau khi tạo PAUSED và đọc lại khớp", {"campaign_id": cid},
                               group=gid, seq=1, parent=cr.action_id)
                head = [cr, en]
                g = {"gid": gid, "ref": ag_ref, "create": cr, "seq": 2}
            kw_payload["adGroupId"] = g["ref"].adgroup_id
            kw = self.create(R.S1_HARVEST, M.EntityRef(K.KEYWORD, cid, g["ref"].adgroup_id, None, term, "EXACT"),
                             kw_payload, UP, tcell, reason, ev, group=g["gid"], seq=g["seq"],
                             parent=g["create"].action_id, exp_cap=cost, k=k)
            neg = None if no_neg else self.create(
                R.S1_HARVEST, neg_ref, neg_payload, DOWN, self.cell_of(src), nreason,
                {"term": term}, group=g["gid"], seq=g["seq"] + 1, parent=kw.action_id)
            if self.commit(head + [kw] + ([neg] if neg else []), exp_cost=cost):
                if head:
                    max_ag -= 1
                    new_ag[cid] = g
                g["seq"] += 2
                n_kw += 1
                taken.add((mkt, term))

    def theme_camp_ok(self, x: M.EntityState, kc: Optional[str]) -> bool:
        """Camp `x` nhận được term mang chủ đề `kc` (None = term chung)? Camp không khai key_content cấp camp → được;
        camp chuyên đề K' → chỉ khi kc = K' hoặc kc tương thích K' (product_core.compatible). Đọc lỗi → không."""
        ck = getattr(x, "key_content", None)
        if not ck:
            return True
        if not kc:
            return False
        if str(ck) == str(kc):
            return True
        try:
            return self.pl.core is not None and str(kc) in self.pl.core.compatible([str(ck)])
        except Exception:  # noqa: BLE001
            return False

    # ---------------------------------------------------------------- S2 negative
    def s2_negative(self) -> None:
        if self.brands is None:
            self.skip("*", R.S2_NEGATIVE, f"không đọc được alias brand: {self.brand_err}")
            return
        mx = int(self.sp("structure.negative.max_per_day", 10)) - self.count_recent({R.S2_NEGATIVE.value}, 1)
        n = 0
        for w in D.waste_terms(self.facts, self.alloc, self.b, self.v):
            if n >= mx:
                break
            term, cid = w["term"], w["campaign_id"]
            key0 = f"C:{cid}/N:t={term}|EXACT"
            if self.brands.is_family(term):
                self.skip(key0, R.S2_NEGATIVE, "term khớp brand chính mình / app anh em — không negative")
                continue
            core = self.pl.core
            if core is not None and core.is_protected(term, D.cell_market(w.get("cell"))):
                self.pl.core_skip(key0, R.S2_NEGATIVE, f"S2_NEGATIVE: term '{term}' là keyword cốt lõi của sản phẩm "
                                                       f"({', '.join(core.match(term, D.cell_market(w.get('cell'))))})"
                                                       " — không negative dù chi chưa ra install")
                continue
            camp = D.campaign_of(self.facts, cid)
            if camp is None or not D.is_enabled(camp) or self.frozen(camp.ref.key(), camp, R.S2_NEGATIVE):
                continue
            own_kw = {D.norm(e.ref.text or e.name) for _, e in D.entities_of(self.facts, K.KEYWORD)
                      if str(e.ref.campaign_id) == str(cid) and not e.deleted}
            if term in own_kw or term in D.negative_texts(self.facts, cid):
                continue
            reason = (f"Search term '{term}' chi 28 ngày {fnum(w['spend28'])} USD = {fnum(w['spend28'] / w['kpi_cell'])}"
                      f" × KPI ô, {fint(w['taps28'])} tap, 0 install → negative Exact ở camp {camp.name or cid}")
            act = self.create(R.S2_NEGATIVE, M.EntityRef(K.NEGATIVE, str(cid), None, None, term, "EXACT"),
                              {"text": term, "matchType": "EXACT", "campaignId": str(cid), "status": "ACTIVE"}, DOWN,
                              w["cell"], reason, {"spend28": w["spend28"], "taps28": w["taps28"], "installs28": 0,
                                                  "kpi_cell": w["kpi_cell"]},
                              delta=-(w["spend28"] / 28.0) * self.pl.days_rem)
            act.expectation = {"metric": "spend", "direction": "down", "term": term}
            if self.commit([act]):
                n += 1

    # ---------------------------------------------------------------- S3 Broad → Exact
    def s3_match_type(self) -> None:
        c = self.sp("structure.match_type", {}) or {}
        mx = int(c.get("max_per_day", 5)) - self.count_recent({R.S3_MATCH_TYPE.value}, 1, op="SET")
        thr = float(c.get("broad_offterm_share", 0.60))
        st = self.v.st_window(28)
        if st.empty or "keyword_id" not in st.columns:
            return
        n = 0
        for key, e in D.entities_of(self.facts, K.KEYWORD):
            if n >= mx:
                break
            if str(e.ref.match_type or "").upper() != "BROAD" or not D.is_enabled(e) or key in self.used:
                continue
            if self.frozen(key, e, R.S3_MATCH_TYPE):
                continue
            text = D.norm(e.ref.text or e.name)
            mkt, ct = D.entity_market_ctype(self.facts, e)
            if text in D.keyword_texts(self.facts, mkt, exact_only=True):
                continue
            rows = st[st["keyword_id"].astype(str) == str(e.ref.keyword_id)]
            all_sp = float(rows["spend"].sum()) if not rows.empty else 0.0
            # Apple giấu chữ truy vấn ít lượt (searchTermText rỗng): dòng rỗng là "không biết", không phải "lệch term"
            # → loại khỏi cả tử lẫn mẫu; phần chi có chữ phải đủ lớn mới xét.
            named = rows[rows["_term"].astype(str).str.strip() != ""] if not rows.empty else rows
            tot = float(named["spend"].sum()) if not named.empty else 0.0
            if tot <= 0 or all_sp <= 0 or tot / all_sp < S3_MIN_NAMED_SHARE:
                continue
            off = float(named.loc[named["_term"] != text, "spend"].sum())
            cell = D.cell_key(mkt, ct)
            k = D.kpi_cell(self.alloc, self.b, cell)
            s28 = self.v.stat("keyword", key, 28)
            cpi = s28["spend"] / s28["installs"] if s28["installs"] > 0 else math.inf
            if off / tot <= thr or cpi <= k or (s28["installs"] <= 0 and s28["spend"] < k):
                continue
            gid = f"S3-{mkt}-{self.stamp}-{n + 1:02d}"
            ev = {"offterm_share": off / tot, "spend28": s28["spend"], "installs28": s28["installs"],
                  "cpi28": (None if math.isinf(cpi) else cpi), "kpi_cell": k}
            cpi_txt = "—" if math.isinf(cpi) else fnum(cpi)
            r1 = (f"Từ khoá Broad '{text}': {fpct(off / tot)}% chi 28 ngày rơi vào search term khác, CPI {cpi_txt} USD > "
                  f"KPI ô {fnum(k)} USD → tạo bản Exact (bid {fnum(e.bid)} USD)")
            cr = self.create(R.S3_MATCH_TYPE, M.EntityRef(K.KEYWORD, e.ref.campaign_id, e.ref.adgroup_id, None, text,
                                                          "EXACT"),
                             {"text": text, "matchType": "EXACT", "bidAmount": e.bid, "currency": self.b.currency,
                              "status": "ACTIVE", "campaignId": e.ref.campaign_id, "adGroupId": e.ref.adgroup_id},
                             NONE, cell, r1, ev, group=gid, seq=0, exp_cap=float(self.kill.get("spend_x_kpi", 5.0)) * k,
                             k=k)
            pz = self.setf(R.S3_MATCH_TYPE, e.ref, M.Field.STATUS, e.status or "ENABLED", "PAUSED", DOWN, cell,
                           f"Tạm dừng bản Broad '{text}' sau khi bản Exact đã tạo và đọc lại khớp", ev, group=gid, seq=1,
                           parent=cr.action_id, rollback={"type": "reenable_if_exact_fails", "revert_to": "ENABLED"})
            if self.commit([cr, pz], exp_cost=cr.experiment_cost_cap):
                n += 1

    # ---------------------------------------------------------------- S4 Search Match
    def s4_search_match(self) -> None:
        c = self.sp("structure.search_match", {}) or {}
        mx = int(c.get("max_per_day", 2)) - self.count_recent({R.S4_SEARCH_MATCH.value}, 1)
        st = self.v.st_window(28)
        auto = st[st["source"].astype(str).str.upper() == "AUTO"] if (not st.empty and "source" in st.columns) \
            else st.iloc[0:0]
        n = 0
        harvest_mkts = {h["market"] for h in D.harvest_candidates(self.facts, self.alloc, self.b, self.brands, self.v)}
        for key, ag in D.entities_of(self.facts, K.ADGROUP):
            if n >= mx:
                break
            if not D.is_enabled(ag) or key in self.used or ag.search_match is None:
                continue
            camp = D.campaign_of(self.facts, ag.ref.campaign_id)
            if not D.is_enabled(camp) or self.frozen(key, ag, R.S4_SEARCH_MATCH):
                continue
            mkt, ct = D.entity_market_ctype(self.facts, ag)
            cell = D.cell_key(mkt, ct)
            k = D.kpi_cell(self.alloc, self.b, cell)
            if ag.search_match:
                rows = auto[(auto["adgroup_id"].astype(str) == str(ag.ref.adgroup_id))] if not auto.empty else auto
                sp_ = float(rows["spend"].sum()) if not rows.empty else 0.0
                inst = float(rows["installs"].sum()) if not rows.empty else 0.0
                cpi = sp_ / inst if inst > 0 else math.inf
                if sp_ >= float(c.get("off_spend_x_kpi", 3.0)) * D.kpi_market(self.b, mkt) and \
                        cpi > float(c.get("off_cpi_x_kpi", 1.3)) * k:
                    cpi_txt = "—" if math.isinf(cpi) else fnum(cpi)
                    a = self.setf(R.S4_SEARCH_MATCH, ag.ref, M.Field.SEARCH_MATCH, True, False, DOWN, cell,
                                  f"Search Match của ad group {ag.name or ag.ref.adgroup_id} chi 28 ngày {fnum(sp_)} USD, "
                                  f"{fint(inst)} install, CPI {cpi_txt} USD > {fnum(float(c.get('off_cpi_x_kpi', 1.3)))}"
                                  f" × KPI ô → tắt Search Match",
                                  {"auto_spend28": sp_, "auto_installs28": inst, "kpi_cell": k},
                                  rollback={"type": "installs_drop", "metric": "installs", "op": "drop_pct_gt",
                                            "value": 0.30, "revert_to": True})
                    if self.commit([a]):
                        n += 1
            elif ct == M.CampaignType.DISCOVERY.value and mkt not in harvest_mkts:
                mrows = auto[auto["market"].astype(str) == str(mkt)] if not auto.empty else auto
                if not mrows.empty or self.pl.up_block(mkt):
                    continue
                if self.s4_turned_off_recently(key):
                    # Search Match tắt thì CHẮC CHẮN 0 dòng AUTO — "0 dòng" không phải bằng chứng để bật lại
                    self.skip(key, R.S4_SEARCH_MATCH, f"máy đã tắt Search Match ở ad group này trong "
                                                      f"{S4_REENABLE_BLOCK_DAYS} ngày — không bật lại vì 0 dòng AUTO")
                    continue
                a = self.setf(R.S4_SEARCH_MATCH, ag.ref, M.Field.SEARCH_MATCH, False, True, UP, cell,
                              f"Thị trường {mkt} không còn nguồn harvest (0 search term tự động 28 ngày) → bật lại "
                              f"Search Match ở ad group Discovery {ag.name or ag.ref.adgroup_id}",
                              {"auto_rows28": 0}, exp_cap=float(self.kill.get("spend_x_kpi", 5.0)) * k, k=k)
                if self.experiment_ok(a.experiment_cost_cap, key, R.S4_SEARCH_MATCH) and \
                        self.commit([a], exp_cost=a.experiment_cost_cap):
                    n += 1

    # ---------------------------------------------------------------- S5 camp mới
    def storefront(self, mkt: str) -> str:
        try:
            import registry  # type: ignore
            m = registry.market(mkt) or {}
            for f in ("asa_storefront", "storefront", "iso2", "country_code"):
                if m.get(f):
                    return str(m[f]).upper()
        except Exception:  # noqa: BLE001
            pass
        return str(mkt).upper()

    # ---------------------------------------------------------------- tiện ích khung (SPEC v3)
    def kw_text(self, e: M.EntityState) -> str:
        return D.norm(e.ref.text or e.name)

    def serving(self, e: Optional[M.EntityState]) -> bool:
        from asa_autopilot import pcore as PCX
        return PCX.serving(self.facts, e)

    def keywords_in(self, mkt: Optional[str], *, camp: Optional[str] = None) -> list[M.EntityState]:
        """Keyword (không xoá) của thị trường (hoặc của một camp)."""
        out = []
        for _k, e in D.entities_of(self.facts, K.KEYWORD):
            if e.deleted:
                continue
            if camp is not None and str(e.ref.campaign_id) != str(camp):
                continue
            if mkt is not None and D.entity_market_ctype(self.facts, e)[0] != mkt:
                continue
            out.append(e)
        return out

    def camp_type(self, e: M.EntityState) -> str:
        c = D.campaign_of(self.facts, e.ref.campaign_id)
        return D.entity_market_ctype(self.facts, c)[1] if c is not None else CT.UNKNOWN.value

    def exact_serving(self, mkt: str) -> dict[str, list[M.EntityState]]:
        """chữ → keyword Exact ĐANG PHỤC VỤ (keyword + ad group + camp bật) ở camp loại giữ chữ (BRAND / CATEGORY /
        COMPETITOR / ADVANTAGE) của thị trường."""
        out: dict[str, list[M.EntityState]] = {}
        for e in self.keywords_in(mkt):
            if str(e.ref.match_type or "").upper() != "EXACT" or not self.serving(e):
                continue
            if self.camp_type(e) not in EXACT_TYPES:
                continue
            out.setdefault(self.kw_text(e), []).append(e)
        return out

    def kw_route(self, kw: M.EntityState, mkt: Optional[str]) -> Optional[str]:
        """Loại đích của một keyword khi tách: type_override của ad group (khai báo) thắng, rồi route_term."""
        ag = D.adgroup_of(self.facts, kw.ref.campaign_id, kw.ref.adgroup_id) if kw.ref.adgroup_id else None
        if ag is not None and ag.type_override is not None:
            return ag.type_override.value
        r = self.router.route(self.kw_text(kw), mkt)
        return r.ctype.value if r.ctype is not None else None

    def term_stats(self, mkt: str) -> dict[str, dict[str, float]]:
        """Search term 28 ngày của thị trường (mọi camp): chữ → {installs, spend, taps}."""
        cache = getattr(self, "_terms", None)
        if cache is None:
            cache = {}
            st = self.v.st_window(28)
            if not st.empty and "_term" in st.columns and "market" in st.columns:
                g = st.groupby(["market", "_term"], sort=True)[["installs", "spend", "taps"]].sum().reset_index()
                for _, r in g.iterrows():
                    if r["_term"] and r["_term"] not in ("(other)", "other", "none"):
                        cache.setdefault(str(r["market"]), {})[r["_term"]] = {
                            "installs": float(r["installs"]), "spend": float(r["spend"]), "taps": float(r["taps"])}
            self._terms = cache
        return cache.get(str(mkt), {})

    def human_paused(self, key: str, e: M.EntityState) -> bool:
        """Thực thể đang PAUSED mà lần đổi trạng thái gần nhất của NGƯỜI (change history không phải bot / HUMAN_EDIT)
        là tạm dừng (hoặc không rõ giá trị — phía an toàn: coi là người dừng)."""
        if str(e.status or "").upper() != "PAUSED":
            return False
        for h in D.human_edits(self.facts, self.ls, datetime(2000, 1, 1, tzinfo=timezone.utc)):
            if h.get("entity_key") != key or str(h.get("field") or "status") not in ("status", ""):
                continue
            new = h.get("new")
            if new is None or str(new).strip().upper() in ("", "PAUSED", "NAN", "NONE"):
                return True
        return False

    def s6_paused(self, key: str) -> bool:
        for a in D.executed_actions(self.ls):
            if str(D._val(a.get("rule_id"))) == R.S6_PAUSE_LOSER.value and D.action_entity_key(a) == key \
                    and str(a.get("after")).upper() == "PAUSED":
                return True
        return False

    def unknown_block(self, mkt: str, ct: str, rule: M.RuleId, key0: str) -> bool:
        """Thị trường còn camp chưa phân loại (UNKNOWN, kể cả đang dừng) → máy KHÔNG mở camp mới ở đó (chủ sở hữu chốt
        11/11/2026: camp chưa phân loại có thể ĐÃ là loại máy định dựng, vd Discovery đặt tên lạ → dựng thêm là trùng;
        không biết thì không dựng — fail-closed). Áp cho MỌI đường tạo camp: S5 (dựng khuôn) và S10 (camp đích của phần
        tách). Chặn → ghi dòng skipped kèm cảnh báo CHUA_PHAN_LOAI (khử trùng theo luật + thị trường), trả True."""
        unk = sorted((x.name or x.ref.campaign_id) for _, x in self.campaigns(mkt, enabled=False)
                     if D.entity_market_ctype(self.facts, x)[1] == CT.UNKNOWN.value)
        if not unk:
            return False
        lbl = TYPE_LABEL.get(ct, ct)
        tag = "S5" if rule == R.S5_NEW_CAMPAIGN else "S10"
        txt = (f"thị trường {mkt} còn {len(unk)} camp chưa phân loại ({', '.join(unk[:5])}"
               f"{', …' if len(unk) > 5 else ''}) — máy không mở camp {lbl} mới (có thể trùng camp đang có)")
        self.pl.skip(key0, rule, f"{txt}; việc của người: {P.UNCLASSIFIED_MANUAL_VI}",
                     unclassified=True, manual=P.UNCLASSIFIED_MANUAL_VI,
                     alert={"kind": P.UNCLASSIFIED_ALERT_KIND, "subject": f"unclassified_{tag.lower()}|{mkt}",
                            "urgent": False, "text": f"{tag}: {txt}. Việc của người: {P.UNCLASSIFIED_MANUAL_VI}"})
        return True

    def mixed_holds(self, mkt: str, ct: str) -> bool:
        """Thị trường có camp trộn (khai mixed) đang giữ keyword thuộc loại `ct` → S10 tách, khuôn không dựng trùng
        (§C.4.2 mục 1). Camp UNKNOWN không tính ở đây: máy không đụng (không tách) — S5 và S10 tự dừng mở camp ở thị
        trường còn camp UNKNOWN (unknown_block, chủ sở hữu chốt 11/11/2026)."""
        for key, c in self.campaigns(mkt):
            if not c.mixed or c.ctype == CT.UNKNOWN:
                continue
            for kw in self.keywords_in(mkt, camp=c.ref.campaign_id):
                if D.is_enabled(kw) and self.kw_route(kw, mkt) == ct and (not c.mixed or ct != c.ctype.value):
                    return True
        return False

    def missing(self, mkt: str, ct: str, *, check_mixed: bool = True) -> tuple[bool, str]:
        """Khuôn THIẾU loại `ct` ở thị trường (§C.4.2 mục 1): không camp loại đó đang bật; không camp loại đó do NGƯỜI
        tạm dừng (trừ rebuild_after_human_pause); camp do S6 dừng thì S9 xét (trừ camp khuôn máy tạo — dựng lại theo
        generation_allowed); camp trộn đang giữ keyword loại đó → S10."""
        camps = self.campaigns(mkt, ct, enabled=False)
        if any(D.is_enabled(c) for _k, c in camps):
            return False, "đã có camp đang chạy"
        rebuild = bool(((self.b.control or {}).get("structure") or {}).get("rebuild_after_human_pause"))
        created = getattr(self.facts, "created", None) or {}
        for k, c in camps:
            if self.human_paused(k, c) and not rebuild:
                return False, "người đã tạm dừng camp loại này — không dựng lại (rebuild_after_human_pause = false)"
            if self.s6_paused(k) and str(c.ref.campaign_id) not in created:
                return False, "camp do S6 dừng — S9 xét bật lại, không dựng trùng"
        stuck = self.stuck_machine_camp(camps)
        if stuck:
            return False, stuck
        absent = self.absent_machine_camp(mkt, ct)
        if absent:
            return False, absent
        if check_mixed and self.mixed_holds(mkt, ct):
            return False, "camp trộn đang giữ keyword loại này — S10 tách, không dựng trùng"
        return True, ""

    def stuck_machine_camp(self, camps: list[tuple[str, M.EntityState]]) -> str:
        """nodelete F1: camp khuôn / tách do MÁY tạo (STRUCT_CREATED kind tạo camp, purpose template | split) còn PAUSED
        mà không do người dừng, không bị S6 dừng và không có dòng "dừng vì thua" trên sổ = nhóm tạo dở (bước ad group /
        bật bị lỗi, bị chặn hoặc hoãn). Dựng thêm thế hệ lúc này sinh camp TRÙNG loại, trùng keyword Exact → không dựng;
        trả lý do (chuỗi rỗng = không có camp kẹt)."""
        from autopilot_core import structops as SO
        reg = dict(SO.registry(self.lines))
        reg.update(getattr(self.facts, "created", None) or {})
        for k, c in camps:
            if D.is_enabled(c):
                continue
            rec = reg.get(str(c.ref.campaign_id)) or {}
            if rec.get("kind") not in SO.CAMPAIGN_KINDS or str(rec.get("purpose") or "") not in ("template", "split"):
                continue
            if self.human_paused(k, c) or self.s6_paused(k) or SO._loser_stops(self.lines, rec):  # noqa: SLF001
                continue
            return (f"camp máy tạo '{c.name or c.ref.campaign_id}' (thế hệ {rec.get('generation') or '?'}) còn tạm dừng "
                    "vì nhóm tạo chưa xong — không dựng thêm camp trùng loại; người kiểm camp này trên Apple Ads (đủ ad "
                    "group / keyword thì bật tay)")
        return ""

    def absent_machine_camp(self, mkt: str, ct: str) -> str:
        """nodelete F1 (vòng chốt): duyệt SỔ (STRUCT_CREATED kind tạo camp, purpose template | split, ô `<mkt>|<ct>`),
        không duyệt facts. Camp máy tạo có trên sổ mà dữ liệu thực thể không có (ảnh chụp kéo trước lúc tạo, ảnh chụp
        hôm sau lỗi mà bản cũ vẫn qua cổng tuổi…) = không đọc được trạng thái → KHÔNG dựng thêm (đọc lỗi = từ chối).
        Thế hệ đã có dòng "dừng vì thua" thì không chặn (generation_allowed lo khoá 90 ngày). Trả lý do ("" = không)."""
        from autopilot_core import structops as SO
        reg = dict(SO.registry(self.lines))
        reg.update(getattr(self.facts, "created", None) or {})
        cell = D.cell_key(mkt, ct)
        if not cell:
            return ""
        have = {str(c.ref.campaign_id) for _k, c in D.entities_of(self.facts, K.CAMPAIGN)}
        seen: set[str] = set()
        for rec in reg.values():
            cid = str(rec.get("campaign_id") or "")
            if not cid or cid in seen or rec.get("kind") not in SO.CAMPAIGN_KINDS \
                    or str(rec.get("purpose") or "") not in ("template", "split") or str(rec.get("cell") or "") != cell:
                continue
            seen.add(cid)
            if cid in have or SO._loser_stops(self.lines, rec):  # noqa: SLF001
                continue
            return (f"camp máy tạo {cid} '{rec.get('name') or ''}' (thế hệ {rec.get('generation') or '?'}, ô {cell}) có "
                    "trên sổ nhưng chưa có trong dữ liệu thực thể (ảnh chụp cũ / đọc lỗi) — không đọc được trạng thái, "
                    "không dựng thêm camp trùng loại")
        return ""

    def brand_tokens(self) -> list[str]:
        try:
            import registry  # type: ignore
            return [D.norm(t) for t in (registry.project_field_or_none("brand_tokens", self.code) or []) if str(t).strip()]
        except Exception:  # noqa: BLE001
            return []

    def seed_ok(self, t: str, mkt: str, exclude_live_exact: bool = True) -> bool:
        if not t or (mkt, t) in self.sib or self.brands.is_sibling(t):
            return False
        if self.router.route(t, mkt).ctype is None:
            return False                       # chữ cấm / brand anh em
        if exclude_live_exact and t in self.exact_serving(mkt):
            return False                       # đã có Exact đang chạy ở camp khác (S10 / S12 lo)
        return True

    def seeds(self, mkt: str, ct: str, *, st_ok: bool) -> list[dict]:
        """Hạt giống tất định của loại `ct` ở thị trường (§C.4.2 mục 1, bảng hạt giống). Mỗi hạt {text, cpt}."""
        terms = self.term_stats(mkt) if st_ok else {}
        out: dict[str, dict] = {}

        def add(t: str, cpt: Optional[float] = None, *, live_exact_ok: bool = False) -> None:
            t = D.norm(t)
            if t and t not in out and self.seed_ok(t, mkt, exclude_live_exact=not live_exact_ok):
                out[t] = {"text": t, "cpt": cpt}

        def cpt_of(s: dict) -> Optional[float]:
            return s["spend"] / s["taps"] if s.get("taps") else None

        if ct == CT.BRAND.value:
            for t in self.brand_tokens():
                add(t)
            for t, s in sorted(terms.items()):
                if s["installs"] >= SEED_MIN_INSTALLS and self.brands.is_owner_brand(t):
                    add(t, cpt_of(s))
        elif ct == CT.COMPETITOR.value:
            k = D.kpi_cell(self.alloc, self.b, D.cell_key(mkt, ct))
            for t, s in sorted(terms.items()):
                r = self.router.route(t, mkt)
                if r.ctype == CT.COMPETITOR and s["installs"] >= SEED_MIN_INSTALLS and \
                        s["spend"] / s["installs"] <= COMPETITOR_SEED_CPI_X * k:
                    add(t, cpt_of(s))
            for t in sorted(self.router.rival_kw.get(mkt, set())):
                add(t, live_exact_ok=False)
        elif ct == CT.GENERIC.value:
            k = D.kpi_cell(self.alloc, self.b, D.cell_key(mkt, ct))
            for t, s in sorted(terms.items()):
                r = self.router.route(t, mkt)
                if r.ctype == CT.GENERIC and not r.queued and s["installs"] >= SEED_MIN_INSTALLS and \
                        s["spend"] / s["installs"] <= CATEGORY_SEED_CPI_X * k:
                    add(t, cpt_of(s))
        elif ct == CT.ADVANTAGE.value:
            core = self.pl.core
            if core is not None:
                # structure R8: keyword bảo vệ đang chạy Exact ở camp khác (CATEGORY…) VẪN là hạt giống — không có đường
                # nào khác đưa nó sang ADVANTAGE (S10 chỉ tách camp trộn, S12 chỉ khử khi chữ đã ở ≥ 2 camp). Camp dựng
                # bằng NGÂN SÁCH DI TRÚ (s5_template); S12 tạm dừng bản cũ khi bản ở ADVANTAGE đã có hiển thị.
                for _rid, kw in core.advantage_seeds(mkt):
                    add(kw, live_exact_ok=True)
                for t, s in sorted(terms.items()):
                    if s["installs"] > 0 and core.is_protected(t, mkt):
                        add(t, cpt_of(s), live_exact_ok=True)
        elif ct == CT.DISCOVERY.value:
            mx = int(self.sp("structure.template.discovery_broad_max", 200))
            for t in sorted(self.exact_serving(mkt)):
                if len(out) >= mx:
                    break
                if self.brands.is_owner(t) or self.brands.is_family(t):
                    continue                   # Discovery Broad bỏ keyword brand chủ (không negative được brand chủ)
                add(t, live_exact_ok=True)
        return list(out.values())

    def seed_bid(self, t: str, mkt: str, cell: Optional[str], cpt: Optional[float]) -> float:
        """Bid khởi điểm: bid hiện hành của cùng chữ ở camp cũ → start_bid_x_cpt × CPT 28 ngày → start_bid_max_x_bidcap ×
        trần; luôn kẹp ≤ trần bid của ô; keyword cốt lõi ≥ sàn cốt lõi (vẫn ≤ trần)."""
        h = self.sp("structure.harvest", {}) or {}
        cap = self.bid_cap(cell)
        live = [float(e.bid) for e in self.keywords_in(mkt) if self.kw_text(e) == t and e.bid]
        if live:
            b = max(live)
        elif cpt:
            b = float(h.get("start_bid_x_cpt", 1.1)) * float(cpt)
        else:
            b = float(h.get("start_bid_max_x_bidcap", 0.8)) * cap
        core = self.pl.core
        if core is not None and core.is_protected(t, mkt):
            fl = core.floor(t, mkt, cpt28=cpt, hard_cap=cap)
            if fl is not None and fl.value is not None:
                b = max(b, float(fl.value))
        return round_down(min(b, cap))

    def labels(self, mkt: str, dname: str) -> dict[str, str]:
        p = f"NEW:{mkt}-{dname}"
        return {"camp": f"{p}:camp", "ag_exact": f"{p}:ag_exact", "ag_broad": f"{p}:ag_broad", "ag_sm": f"{p}:ag_sm"}

    def intent_for(self, mkt: str, ct: str, purpose: str) -> tuple[dict, int, str, Optional[str]]:
        """(ý định gốc, thế hệ kế tiếp, intent_key, lý do từ chối). Ý định = {sản phẩm, ASA, campaign_create, ô khuôn
        làm `parent`, purpose, thị trường}; dựng lại chỉ khi structops.generation_allowed."""
        from autopilot_core import structops as SO
        base = {"product": self.code, "network": "ASA", "kind": "campaign_create", "parent": f"{mkt}|{ct}",
                "purpose": purpose, "key_content": [], "language": None, "market": mkt, "test_id": None}
        ok, why = SO.generation_allowed(self.lines, base, now=self.now,
                                        max_generations=int(self.sp("structure.regen_max_generations", 3)),
                                        relock_days=int(self.sp("structure.regen_relock_days", 90)))
        gen = SO.generation(self.lines, base) + 1
        ik = SO.intent_key({**base, "generation": gen})
        return base, gen, ik, (None if ok else why)

    def camp_group(self, rule: M.RuleId, *, mkt: str, ct: str, seeds: list[dict], budget: float, purpose: str,
                   base: dict, gen: int, ik: str, gid: str, why: str, exp_cap: float, k: float,
                   create_dir: M.Direction, enable_delta: float, prefix: Optional[list] = None,
                   extra_ev: Optional[dict] = None) -> Optional[list[M.Action]]:
        """MỘT nhóm nguyên tử tạo camp (§C.4.2 mục 1): [prefix] → tạo camp PAUSED → ad group PAUSED → keyword → negative N1
        (Discovery) → bật ad group → bật camp. Chỗ giữ chỗ theo NHÃN (I17). Tên do Python dựng (structops.machine_name)."""
        from autopilot_core import structops as SO
        dname = M.CTYPE_DECLARED_NAME[ct]
        name = SO.machine_name([mkt, self.code, dname], ik[:8], prefix="")
        if any(str(c.name or "") == name for _k, c in D.entities_of(self.facts, K.CAMPAIGN)):
            self.skip(f"new:{mkt}|{ct}", rule, f"tên '{name}' đã có trên Apple — writer đăng ký (ALREADY_APPLIED), "
                                              "không tạo lại")
            return None
        lab = self.labels(mkt, dname)
        cell = D.cell_key(mkt, ct)
        disc = ct == CT.DISCOVERY.value
        acts: list[M.Action] = list(prefix or [])
        seq = len(acts)
        ev = {"market": mkt, "ctype": ct, "daily_budget": budget, "kpi_cell": k, "seeds": len(seeds), "intent": base,
              "generation": gen, "allowed_levers": ["status", "daily_budget"], **(extra_ev or {})}
        cpay = {"name": name, "adamId": self.b.adam_id, "countriesOrRegions": [self.storefront(mkt)],
                "dailyBudgetAmount": budget, "currency": self.b.currency, "status": "PAUSED",
                "supplySources": ["APPSTORE_SEARCH_RESULTS"], "adChannelType": "SEARCH", "billingEvent": "TAPS",
                "_intent_key": ik}
        cref = M.EntityRef(K.CAMPAIGN, lab["camp"])
        head = self.create(rule, cref, cpay, create_dir, cell, why, ev, group=gid, seq=seq, exp_cap=exp_cap,
                           k=k if exp_cap > 0 else None)
        head.placeholder, head.intent_key, head.purpose = lab["camp"], ik, purpose
        acts.append(head)
        seq += 1
        default_bid = round_down(float(self.sp("structure.harvest.start_bid_max_x_bidcap", 0.8)) * self.bid_cap(cell))
        groups: list[tuple[str, str, bool, list[dict]]] = []      # (nhãn, matchType, search match, hạt)
        if disc:
            if seeds:
                groups.append((lab["ag_broad"], "BROAD", False, seeds))
            groups.append((lab["ag_sm"], "", True, []))
        else:
            groups.append((lab["ag_exact"], "EXACT", False, seeds))
        enables: list[M.Action] = []
        for agl, mt, sm, sd in groups:
            agname = SO.machine_name([mkt, self.code, dname, agl.rsplit(":", 1)[-1]], ik[:8], prefix="")
            agref = M.EntityRef(K.ADGROUP, lab["camp"], agl)
            agp = {"name": agname, "campaignId": lab["camp"], "status": "PAUSED", "defaultBidAmount": default_bid,
                   "automatedKeywordsOptIn": sm, "pricingModel": "CPC", "currency": self.b.currency}
            cr = self.create(rule, agref, agp, NONE, cell, f"Tạo ad group '{agname}' PAUSED trong camp mới",
                             {"default_bid": default_bid, "search_match": sm}, group=gid, seq=seq,
                             parent=head.action_id)
            cr.placeholder, cr.purpose = agl, purpose
            acts.append(cr)
            seq += 1
            for s in sd:
                bid = self.seed_bid(s["text"], mkt, cell, s.get("cpt"))
                if bid < 0.01:
                    continue
                kref = M.EntityRef(K.KEYWORD, lab["camp"], agl, None, s["text"], mt)
                kp = {"text": s["text"], "matchType": mt, "bidAmount": bid, "currency": self.b.currency,
                      "status": "ACTIVE", "campaignId": lab["camp"], "adGroupId": agl}
                kw = self.create(rule, kref, kp, NONE, cell, f"Từ khoá '{s['text']}' {mt} bid {fnum(bid)} USD cho camp "
                                                             f"{TYPE_LABEL.get(ct, ct)} mới", {"bid": bid},
                                 group=gid, seq=seq, parent=cr.action_id)
                kw.purpose = purpose
                acts.append(kw)
                seq += 1
            enables.append(self.setf(rule, agref, M.Field.STATUS, "PAUSED", "ENABLED", NONE, cell,
                                     f"Bật ad group '{agname}' sau khi đọc lại khớp", {}, group=gid, seq=0,
                                     parent=cr.action_id))
        if disc:
            for t in self.n1_texts(mkt):
                nref = M.EntityRef(K.NEGATIVE, lab["camp"], None, None, t, "EXACT")
                ng = self.create(rule, nref, {"text": t, "matchType": "EXACT", "campaignId": lab["camp"],
                                              "status": "ACTIVE"}, DOWN, cell,
                                 f"Negative Exact '{t}' (N1) ở camp Discovery mới — keyword đang chạy ở camp khác cùng "
                                 "thị trường", {"n1": True}, group=gid, seq=seq, parent=head.action_id)
                ng.purpose = purpose
                acts.append(ng)
                seq += 1
        for en in enables:
            en.group_seq = seq
            acts.append(en)
            seq += 1
        acts.append(self.setf(rule, cref, M.Field.STATUS, "PAUSED", "ENABLED", UP, cell,
                              f"Bật camp '{name}' (ngân sách ngày {fnum(budget)} USD)", {"daily_budget": budget, **(
                                  extra_ev or {})}, group=gid, seq=seq, parent=head.action_id, delta=enable_delta,
                              rollback={"type": "pause_if_lose", "revert_to": "PAUSED"}))
        acts[-1].purpose = purpose
        return acts

    def n1_texts(self, mkt: str) -> list[str]:
        """N1 (§C.4.2 mục 3): chữ Exact đang phục vụ ở BRAND / CATEGORY / COMPETITOR / ADVANTAGE cùng thị trường — TRỪ
        brand chủ (writer cấm negative brand chủ), brand anh em (N4), keyword cốt lõi không có bản ở ADVANTAGE (C6)."""
        cap = int(self.sp("structure.cross_negative.max_per_day", 50))
        out = []
        for t in sorted(self.exact_serving(mkt)):
            if len(out) >= cap:
                break
            if self.neg_ok(t, mkt):
                out.append(t)
        return out

    def neg_ok(self, t: str, mkt: str) -> bool:
        if not t or self.brands is None or self.brands.is_family(t):
            return False
        core = self.pl.core
        if core is not None and core.blocks(t, mkt, "negative"):
            adv = any(self.camp_type(e) == CT.ADVANTAGE.value for e in self.exact_serving(mkt).get(t, []))
            if not adv:
                return False
        return True

    # ---------------------------------------------------------------- S5 dựng khuôn 5 nhóm × thị trường (SPEC v3)
    def s5_template(self, st_ok: bool = True) -> None:
        """§C.4.2 mục 1. Thị trường opt-in allow_create; loại theo thứ tự ưu tiên; chỉ dựng khi THIẾU và đủ hạt giống
        (BRAND / ADVANTAGE ≥ 1, CATEGORY / COMPETITOR ≥ 3, DISCOVERY luôn được); COMPETITOR chỉ ở competitor_markets."""
        if not self.smk or self.cfg is None:
            return                              # §C.5: thiếu khối structure → không dựng khuôn
        if self.sp("structure.enabled", True) is not True:
            self.skip("*", R.S5_NEW_CAMPAIGN, "policy structure.enabled đang tắt — không dựng khuôn")
            return
        if self.brands is None:
            self.skip("*", R.S5_NEW_CAMPAIGN, f"không đọc được alias brand: {self.brand_err}")
            return
        if self.pl.core is None:
            self.skip("*", R.S5_NEW_CAMPAIGN, "thiếu đặc tính cốt lõi sản phẩm — không kiểm được chữ cấm / keyword bảo vệ")
            return
        c = self.sp("structure.new_campaign", {}) or {}
        left = int(c.get("max_per_week", 2)) - self.count_recent({R.S5_NEW_CAMPAIGN.value}, 7, op="CREATE",
                                                                  kind=K.CAMPAIGN.value)
        mins = self.sp("structure.template.min_seeds", {}) or {}
        budget_pct = round_down(float(c.get("start_daily_budget_pct_month", 0.02)) * float(self.b.budget_month))
        ctl = self.b.control or {}
        comp = self.cfg.competitor_markets(ctl)
        for mkt in sorted(self.smk):
            if left <= 0:
                break
            if not self.smk[mkt].get("allow_create"):
                continue
            tmpl = self.cfg.template_for(ctl, mkt)
            for ctype in TEMPLATE_ORDER:
                if left <= 0:
                    break
                ct = ctype.value
                dname = M.CTYPE_DECLARED_NAME[ct]
                mode = tmpl.get(dname, "off")
                key0 = f"new:{mkt}|{ct}"
                if mode == "off":
                    continue
                if ctype == CT.COMPETITOR and not self.competitor_market(mkt, comp):
                    continue
                miss, why_not = self.missing(mkt, ct)
                if not miss:
                    if why_not != "đã có camp đang chạy":
                        self.skip(key0, R.S5_NEW_CAMPAIGN, why_not)
                    continue
                if self.unknown_block(mkt, ct, R.S5_NEW_CAMPAIGN, key0):
                    # camp chưa phân loại (kể cả đang dừng) có thể ĐÃ là loại máy định dựng → không dựng (cảnh báo để
                    # người khai loại camp)
                    continue
                sd = self.seeds(mkt, ct, st_ok=st_ok)
                need = int(mins.get(dname, 0)) if ctype != CT.DISCOVERY else 0
                if len(sd) < max(need, 0) or (ctype != CT.DISCOVERY and not sd):
                    self.skip(key0, R.S5_NEW_CAMPAIGN, f"thiếu hạt giống cho camp {TYPE_LABEL.get(ct)}: {len(sd)} < "
                                                       f"{max(need, 1)} — không tạo camp rỗng")
                    continue
                if not self.facts.integrity_ok or (self.alloc is not None and self.alloc.regime == M.Regime.CUT):
                    self.skip(key0, R.S5_NEW_CAMPAIGN, "cổng toàn vẹn chưa đạt / chế độ CUT")
                    continue
                qs = D.quality_state(self.pl.quality, mkt)
                if qs in (M.QualityState.AMBER, M.QualityState.RED) or mkt in self.pl.seasonal:
                    self.skip(key0, R.S5_NEW_CAMPAIGN, f"chất lượng {qs.value} / mốc mùa vụ")
                    continue
                why = self.pl.up_block(mkt)
                if why:
                    self.skip(key0, R.S5_NEW_CAMPAIGN, why)
                    continue
                base, gen, ik, refused = self.intent_for(mkt, ct, "template")
                if refused:
                    self.skip(key0, R.S5_NEW_CAMPAIGN, f"không dựng lại camp {TYPE_LABEL.get(ct)}: {refused}")
                    continue
                cell = D.cell_key(mkt, ct)
                k = D.kpi_cell(self.alloc, self.b, cell)
                src = self.live_seed_source(mkt, sd) if ctype == CT.ADVANTAGE else None
                if src is not None:
                    # structure R8 / §C.4.2 mục 1: loại có keyword DI TRÚ → ngân sách = đúng phần đã hạ ở camp gốc
                    # (× 1,0), không tiêu quỹ thử; hạ lệch → nhóm dừng, không bật camp mới
                    skey, sc, kws = src
                    if self.frozen(skey, sc, R.S5_NEW_CAMPAIGN):
                        self.skip(key0, R.S5_NEW_CAMPAIGN, f"camp {sc.name or sc.ref.campaign_id} đang giữ keyword bảo vệ "
                                                           "đang đóng băng — chưa dời sang camp Advantage")
                        continue
                    x = self.migrate_amount(R.S5_NEW_CAMPAIGN, key0, skey, sc, kws)
                    if x is None:
                        continue
                    gid = f"S5-{mkt}-{dname}-{self.stamp}"
                    moved = sorted({self.kw_text(e) for e in kws})
                    cut = self.migrate_cut(R.S5_NEW_CAMPAIGN, sc, x, kws, ct, gid,
                                           f"Dời keyword bảo vệ ({', '.join(moved[:5])}) từ camp "
                                           f"{sc.name or sc.ref.campaign_id} sang camp Advantage mới")
                    why = (f"Khuôn {mkt} thiếu camp {TYPE_LABEL.get(ct)}; {len(moved)} keyword bảo vệ đang chạy Exact ở "
                           f"camp {sc.name or sc.ref.campaign_id} → tạo camp PAUSED với {len(sd)} hạt giống, ngân sách "
                           f"ngày {fnum(x)} USD = đúng phần đã hạ ở camp gốc (di trú, không tiêu quỹ thử); bản cũ tạm "
                           "dừng sau khi bản ở camp Advantage có hiển thị (S12)")
                    acts = self.camp_group(R.S5_NEW_CAMPAIGN, mkt=mkt, ct=ct, seeds=sd, budget=x, purpose="template",
                                           base=base, gen=gen, ik=ik, gid=gid, why=why, exp_cap=0.0, k=k,
                                           create_dir=NONE, enable_delta=TOKEN_DELTA, prefix=[cut],
                                           extra_ev={"migrated_daily_budget": x,
                                                     "source_campaign_id": str(sc.ref.campaign_id)})
                    if acts and self.commit(acts):
                        left -= 1
                    continue
                # Ngân sách ngày khởi điểm vừa QUỸ THỬ NGHIỆM còn lại cho trọn cửa sổ chấm (new_thing_eval_days); dưới
                # ngưỡng "quá mỏng để học" của chính máy (A15: 10 × KPI ô) thì không mở.
                budget = min(budget_pct, round_down(max(0.0, self.exp_left) / max(1, self.eval_days)))
                min_day = D.A15_BUDGET_X_KPI * k
                if budget < min_day or budget < 0.01:
                    self.skip(key0, R.S5_NEW_CAMPAIGN, f"quỹ thử nghiệm còn {fnum(max(0.0, self.exp_left))} USD: ngân "
                                                       f"sách ngày khởi điểm tối đa {fnum(budget)} USD < "
                                                       f"{fnum(min_day)} USD (10 × KPI ô — dưới mức này quá mỏng để "
                                                       f"học trong {self.eval_days} ngày)")
                    continue
                cost = budget * self.eval_days
                if not self.experiment_ok(cost, key0, R.S5_NEW_CAMPAIGN):
                    continue
                have = sorted({TYPE_LABEL.get(D.entity_market_ctype(self.facts, x)[1], "?")
                               for _, x in self.campaigns(mkt)})
                why = (f"Khuôn {mkt} thiếu camp {TYPE_LABEL.get(ct)} (đang chạy: {', '.join(have) or 'không'}) → tạo "
                       f"camp PAUSED với {len(sd)} hạt giống, ngân sách ngày {fnum(budget)} USD = "
                       f"{fpct(budget / float(self.b.budget_month))}% ngân sách tháng")
                gid = f"S5-{mkt}-{dname}-{self.stamp}"
                acts = self.camp_group(R.S5_NEW_CAMPAIGN, mkt=mkt, ct=ct, seeds=sd, budget=budget,
                                       purpose="template", base=base, gen=gen, ik=ik, gid=gid, why=why, exp_cap=cost,
                                       k=k, create_dir=UP, enable_delta=budget * self.pl.days_rem)
                if acts and self.commit(acts, exp_cost=cost):
                    left -= 1

    def s5_new_campaign(self) -> None:
        """RuleId S5_NEW_CAMPAIGN giữ nguyên tên — SPEC v3: S5 là bộ dựng khuôn 5 nhóm × thị trường (s5_template).
        Search term thiếu / cũ → hạt giống chỉ lấy từ nguồn không cần search term (brand_tokens, seeds, keyword sống)."""
        self.s5_template(st_ok=self.searchterms_ok())

    def competitor_market(self, mkt: str, comp: Any) -> bool:
        """COMPETITOR chỉ dựng ở competitor_markets: danh sách khai, hoặc "auto" = term đối thủ ≥ N install / 28 ngày."""
        if comp != "auto":
            return mkt in set(comp or [])
        n = float(self.sp("structure.template.competitor_auto_min_installs", 5))
        tot = sum(s["installs"] for t, s in self.term_stats(mkt).items()
                  if self.router.route(t, mkt).ctype == CT.COMPETITOR)
        return tot >= n

    # ---------------------------------------------------------------- S10 tách camp trộn
    def s10_copies(self) -> dict[tuple[str, str], datetime]:
        """(camp đích, chữ) → thời điểm S10 tạo bản Exact (sổ)."""
        out: dict[tuple[str, str], datetime] = {}
        for a in D.executed_actions(self.ls):
            if str(D._val(a.get("rule_id"))) != R.S10_SPLIT.value or str(D._val(a.get("op"))) != M.Op.CREATE.value:
                continue
            ent = a.get("entity") or {}
            if str(D._val(ent.get("kind"))) != K.KEYWORD.value:
                continue
            t = D.exec_time(a)
            if t is not None:
                out[(str(ent.get("campaign_id")), D.norm(ent.get("text")))] = t
        return out

    def s10_split(self) -> None:
        if not self.smk or self.brands is None or self.cfg is None:
            return
        cfg = self.sp("structure.split", {}) or {}
        settle = int(cfg.get("settle_days", 7))
        kw_left = int(cfg.get("max_keywords_day", 100)) - self.count_recent({R.S10_SPLIT.value}, 1, op="CREATE",
                                                                            kind=K.KEYWORD.value)
        camp_left = int(cfg.get("max_campaigns_week", 3)) - self.count_recent({R.S10_SPLIT.value}, 7, op="CREATE",
                                                                             kind=K.CAMPAIGN.value)
        made = self.s10_copies()
        for key, c in self.campaigns():
            mkt, ct = D.entity_market_ctype(self.facts, c)
            if not mkt or not (self.smk.get(mkt) or {}).get("allow_split"):
                continue
            # chỉ camp khai `mixed`; camp UNKNOWN có chi KHÔNG tách nữa — máy không đụng camp chưa phân loại (chủ sở hữu
            # chốt 11/11/2026): tách = chép keyword sang camp đích rồi tạm dừng bản gốc trong camp UNKNOWN, mà bước tạm
            # dừng bị chốt unclassified chặn ⇒ hai bản cùng chạy
            if not c.mixed or ct == CT.UNKNOWN.value:
                continue
            if self.frozen(key, c, R.S10_SPLIT):
                continue
            own = ct
            need: dict[str, list[M.EntityState]] = {}
            paused_now: set[str] = set()
            for kw in self.keywords_in(mkt, camp=c.ref.campaign_id):
                if not self.serving(kw):
                    continue
                tgt = self.kw_route(kw, mkt)
                if tgt is None or tgt == own or tgt == CT.UNKNOWN.value:
                    continue
                text = self.kw_text(kw)
                dests = [(dk, d) for dk, d in self.campaigns(mkt, tgt) if dk != key and not d.mixed
                         and not self.test_entity(d)]
                if not dests:
                    need.setdefault(tgt, []).append(kw)
                    continue
                dest_ids = {str(d.ref.campaign_id) for _dk, d in dests}
                copies = [e for e in self.keywords_in(mkt) if str(e.ref.campaign_id) in dest_ids
                          and self.kw_text(e) == text and str(e.ref.match_type or "").upper() == "EXACT"]
                if copies:
                    live = [e for e in copies if self.serving(e)]
                    settled = [e for e in live if made.get((str(e.ref.campaign_id), text)) is None
                               or made[(str(e.ref.campaign_id), text)] <= self.now - timedelta(days=settle)]
                    seen = [e for e in settled if self.v.stat("keyword", e.ref.key(), settle)["impressions"] > 0]
                    if not seen:
                        self.skip(kw.ref.key(), R.S10_SPLIT, f"bản Exact ở camp đích chưa đủ {settle} ngày hoặc chưa có "
                                                             "hiển thị — chưa tạm dừng keyword gốc")
                        continue
                    if self.frozen(kw.ref.key(), kw, R.S10_SPLIT):
                        continue
                    a = self.setf(R.S10_SPLIT, kw.ref, M.Field.STATUS, kw.status or "ENABLED", "PAUSED", DOWN,
                                  self.cell_of(c), f"Tách camp trộn {c.name or c.ref.campaign_id}: bản Exact '{text}' ở camp "
                                                   f"{TYPE_LABEL.get(tgt)} đã có hiển thị sau {settle} ngày → tạm dừng "
                                                   "keyword gốc (giữ lịch sử)",
                                  {"target_type": tgt, "copy": seen[0].ref.key()})
                    if self.commit([a]):
                        paused_now.add(kw.ref.key())
                    continue
                if kw_left <= 0:
                    continue
                dk, dest = max(dests, key=lambda kv: (self.v.stat("campaign", kv[0], 14)["spend"], kv[0]))
                ags = [a for a in D.exact_adgroups(self.facts, dest.ref.campaign_id) if D.is_enabled(a)
                       and not self.pl.hard_freeze(a.ref.key(), a)]
                if not ags:
                    self.skip(kw.ref.key(), R.S10_SPLIT, f"camp đích {dest.name or dest.ref.campaign_id} chưa có ad group "
                                                         "Exact đang chạy")
                    continue
                ag = sorted(ags, key=lambda a: a.ref.key())[0]
                dcell = self.cell_of(dest)
                bid = round_down(min(float(kw.bid or 0.0) or self.seed_bid(text, mkt, dcell, None), self.bid_cap(dcell)))
                if bid < 0.01:
                    continue
                cr = self.create(R.S10_SPLIT, M.EntityRef(K.KEYWORD, dest.ref.campaign_id, ag.ref.adgroup_id, None, text,
                                                          "EXACT"),
                                 {"text": text, "matchType": "EXACT", "bidAmount": bid, "currency": self.b.currency,
                                  "status": "ACTIVE", "campaignId": dest.ref.campaign_id, "adGroupId": ag.ref.adgroup_id},
                                 NONE, dcell, f"Tách camp trộn {c.name or c.ref.campaign_id}: keyword '{text}' thuộc loại "
                                              f"{TYPE_LABEL.get(tgt)} → tạo bản Exact cùng chữ ở camp "
                                              f"{dest.name or dest.ref.campaign_id}, bid {fnum(bid)} USD (giữ bid hiện tại)",
                                 {"source_keyword": kw.ref.key(), "target_type": tgt})
                if self.commit([cr]):
                    kw_left -= 1
            self.s10_cleanup(key, c, paused_now)
            for tgt, kws in sorted(need.items()):
                if camp_left <= 0:
                    break
                if self.s10_migrate(key, c, mkt, tgt, kws):
                    camp_left -= 1
        self.s10_protected(kw_left)

    def s10_protected(self, kw_left: int) -> None:
        """structure R8: thị trường allow_split đã có camp ADVANTAGE đang chạy → keyword bảo vệ Exact đang phục vụ ở camp
        loại khác (không trộn — camp trộn do vòng tách ở trên lo; không phải test) mà camp ADVANTAGE chưa có bản Exact cùng
        chữ (kể cả bản đã tạm dừng — người / máy đã dừng thì không tạo lại) → tạo bản Exact ở camp ADVANTAGE, bid = bid
        hiện tại (kẹp trần ô). S12 tạm dừng bản cũ khi bản ở ADVANTAGE đã có hiển thị (route_term chọn ADVANTAGE)."""
        core = self.pl.core
        if core is None:
            return
        for mkt in sorted(self.smk):
            if kw_left <= 0:
                return
            if not (self.smk.get(mkt) or {}).get("allow_split"):
                continue
            advs = [(k, d) for k, d in self.campaigns(mkt, CT.ADVANTAGE.value) if not d.mixed and not self.test_entity(d)]
            if not advs:
                continue
            adv_ids = {str(d.ref.campaign_id) for _k, d in advs}
            have = {self.kw_text(e) for e in self.keywords_in(mkt) if str(e.ref.campaign_id) in adv_ids
                    and str(e.ref.match_type or "").upper() == "EXACT"}
            for kw in sorted(self.keywords_in(mkt), key=lambda e: e.ref.key()):
                if kw_left <= 0:
                    return
                text = self.kw_text(kw)
                if text in have or str(kw.ref.match_type or "").upper() != "EXACT" or not self.serving(kw):
                    continue
                ct = self.camp_type(kw)
                src = D.campaign_of(self.facts, kw.ref.campaign_id)
                if ct not in EXACT_TYPES or ct == CT.ADVANTAGE.value or src is None or src.mixed or self.test_entity(kw):
                    continue
                if not core.is_protected(text, mkt):
                    continue
                r = self.router.route(text, mkt)
                if r.ctype != CT.ADVANTAGE or self.frozen(kw.ref.key(), kw, R.S10_SPLIT):
                    continue
                dk, dest = max(advs, key=lambda kv: (self.v.stat("campaign", kv[0], 14)["spend"], kv[0]))
                ags = [a for a in D.exact_adgroups(self.facts, dest.ref.campaign_id) if D.is_enabled(a)
                       and not self.pl.hard_freeze(a.ref.key(), a)]
                if not ags:
                    self.skip(kw.ref.key(), R.S10_SPLIT, f"camp Advantage {dest.name or dest.ref.campaign_id} chưa có ad "
                                                         "group Exact đang chạy — chưa dời keyword bảo vệ")
                    continue
                ag = sorted(ags, key=lambda a: a.ref.key())[0]
                dcell = self.cell_of(dest)
                bid = round_down(min(float(kw.bid or 0.0) or self.seed_bid(text, mkt, dcell, None), self.bid_cap(dcell)))
                if bid < 0.01:
                    continue
                cr = self.create(R.S10_SPLIT, M.EntityRef(K.KEYWORD, dest.ref.campaign_id, ag.ref.adgroup_id, None, text,
                                                          "EXACT"),
                                 {"text": text, "matchType": "EXACT", "bidAmount": bid, "currency": self.b.currency,
                                  "status": "ACTIVE", "campaignId": dest.ref.campaign_id, "adGroupId": ag.ref.adgroup_id},
                                 NONE, dcell, f"Keyword bảo vệ '{text}' đang chạy ở camp {TYPE_LABEL.get(ct)} "
                                              f"{src.name or src.ref.campaign_id} → tạo bản Exact ở camp Advantage "
                                              f"{dest.name or dest.ref.campaign_id}, bid {fnum(bid)} USD (giữ bid hiện tại); "
                                              "bản cũ tạm dừng khi bản mới có hiển thị (S12)",
                                 {"source_keyword": kw.ref.key(), "target_type": CT.ADVANTAGE.value})
                if self.commit([cr]):
                    kw_left -= 1
                    have.add(text)

    def s10_cleanup(self, key: str, c: M.EntityState, paused_now: set[str]) -> None:
        """Ad group gốc hết keyword ENABLED (sau lệnh dừng của S10) và đã tắt Search Match → tạm dừng ad group; camp gốc
        hết ad group chạy → tạm dừng camp (giữ lịch sử). Chỉ khi S10 đã dời keyword khỏi đó."""
        moved_ags: set[str] = set()
        for a in D.executed_actions(self.ls):
            if str(D._val(a.get("rule_id"))) == R.S10_SPLIT.value and str(a.get("after")).upper() == "PAUSED":
                ent = a.get("entity") or {}
                if str(ent.get("campaign_id")) == str(c.ref.campaign_id) and ent.get("adgroup_id"):
                    moved_ags.add(str(ent.get("adgroup_id")))
        for k2 in paused_now:
            e = (self.facts.entities or {}).get(k2)
            if e is not None and e.ref.adgroup_id:
                moved_ags.add(str(e.ref.adgroup_id))
        if not moved_ags:
            return
        live_ags = [(k2, ag) for k2, ag in D.entities_of(self.facts, K.ADGROUP)
                    if str(ag.ref.campaign_id) == str(c.ref.campaign_id) and D.is_enabled(ag)]
        paused_ags: set[str] = set()
        for k2, ag in live_ags:
            if str(ag.ref.adgroup_id) not in moved_ags or ag.search_match:
                continue
            left = [e for e in self.keywords_in(None, camp=c.ref.campaign_id)
                    if str(e.ref.adgroup_id) == str(ag.ref.adgroup_id) and D.is_enabled(e)
                    and e.ref.key() not in paused_now]
            if left or self.frozen(k2, ag, R.S10_SPLIT):
                continue
            a = self.setf(R.S10_SPLIT, ag.ref, M.Field.STATUS, ag.status or "ENABLED", "PAUSED", DOWN, self.cell_of(c),
                          f"Tách xong: ad group {ag.name or ag.ref.adgroup_id} hết keyword chạy và đã tắt Search Match → "
                          "tạm dừng (giữ lịch sử)", {"split_source": key})
            if self.commit([a]):
                paused_ags.add(k2)
        if live_ags and all(k2 in paused_ags for k2, _ag in live_ags) and not self.frozen(key, c, R.S10_SPLIT):
            a = self.setf(R.S10_SPLIT, c.ref, M.Field.STATUS, c.status or "ENABLED", "PAUSED", DOWN, self.cell_of(c),
                          f"Tách xong: camp {c.name or c.ref.campaign_id} hết ad group chạy → tạm dừng camp (giữ lịch sử)",
                          {"split_source": key})
            self.commit([a])

    def s10_migrate(self, key: str, c: M.EntityState, mkt: str, tgt: str, kws: list[M.EntityState]) -> bool:
        """Camp đích loại `tgt` chưa có: dựng bằng NGÂN SÁCH DI TRÚ (§C.4.2 mục 1, M9): (1) hạ ngân sách camp gốc đúng
        phần X → (2) writer đọc lại khớp (bước sau chỉ chạy khi bước trước EXECUTED) → (3) tạo + bật camp mới với ngân
        sách = X (× 1,0). Hạ lệch → nhóm dừng, không bật. Không tiêu quỹ thử."""
        dname = M.CTYPE_DECLARED_NAME.get(tgt)
        key0 = f"new:{mkt}|{tgt}"
        if not dname or not (self.smk.get(mkt) or {}).get("allow_create"):
            self.skip(key0, R.S10_SPLIT, "thị trường chưa opt-in allow_create — không dựng camp đích cho phần tách")
            return False
        if self.cfg.template_for(self.b.control or {}, mkt).get(dname, "off") == "off":
            self.skip(key0, R.S10_SPLIT, f"khuôn {mkt} tắt loại {dname}")
            return False
        per_mkt = int((self.sp("structure.split", {}) or {}).get("max_per_market_week", 1))
        n_mkt = 0
        for a in D.executed_actions(self.ls):
            ent = a.get("entity") or {}
            t = D.exec_time(a)
            if (str(D._val(a.get("rule_id"))) == R.S10_SPLIT.value and str(D._val(a.get("op"))) == M.Op.CREATE.value
                    and str(D._val(ent.get("kind"))) == K.CAMPAIGN.value and D.cell_market(a.get("cell")) == mkt
                    and t is not None and t >= self.now - timedelta(days=7)):
                n_mkt += 1
        if n_mkt >= per_mkt:
            self.skip(key0, R.S10_SPLIT, f"đã tách {n_mkt} camp ở {mkt} trong 7 ngày (≤ {per_mkt}/tuần)")
            return False
        miss, why_not = self.missing(mkt, tgt, check_mixed=False)
        if not miss:
            self.skip(key0, R.S10_SPLIT, why_not)
            return False
        if self.unknown_block(mkt, tgt, R.S10_SPLIT, key0):
            return False                 # thị trường còn camp UNKNOWN: không dựng camp đích (cùng luật S5), không hạ gốc
        x = self.migrate_amount(R.S10_SPLIT, key0, key, c, kws)
        if x is None:
            return False
        base, gen, ik, refused = self.intent_for(mkt, tgt, "split")
        if refused:
            self.skip(key0, R.S10_SPLIT, f"không dựng lại camp đích: {refused}")
            return False
        gid = f"S10-{mkt}-{dname}-{self.stamp}"
        cut = self.migrate_cut(R.S10_SPLIT, c, x, kws, tgt, gid, f"Tách camp trộn {c.name or c.ref.campaign_id}")
        seeds = [{"text": self.kw_text(e), "cpt": None} for e in kws]
        cell = D.cell_key(mkt, tgt)
        acts = self.camp_group(R.S10_SPLIT, mkt=mkt, ct=tgt, seeds=seeds, budget=x, purpose="split", base=base, gen=gen,
                               ik=ik, gid=gid, why=f"Tách camp trộn {c.name or c.ref.campaign_id}: chưa có camp "
                                                   f"{TYPE_LABEL.get(tgt)} ở {mkt} → tạo camp PAUSED với ngân sách di "
                                                   f"trú {fnum(x)} USD (đúng phần đã hạ ở camp gốc)",
                               exp_cap=0.0, k=D.kpi_cell(self.alloc, self.b, cell), create_dir=NONE,
                               enable_delta=TOKEN_DELTA, prefix=[cut],
                               extra_ev={"migrated_daily_budget": x, "source_campaign_id": str(c.ref.campaign_id)})
        return bool(acts) and self.commit(acts)

    def migrate_amount(self, rule: M.RuleId, key0: str, key: str, c: M.EntityState,
                       kws: list[M.EntityState]) -> Optional[float]:
        """Phần ngân sách ngày DI TRÚ từ camp gốc sang camp mới (§C.4.2 mục 1): min(bước cắt, ngân sách × tỉ trọng chi 28
        ngày của các keyword dời). Đọc lỗi / chưa có chi / quá nhỏ → None (đã ghi lý do), không di trú."""
        if not c.daily_budget or float(c.daily_budget) <= 0:
            self.skip(key0, rule, "camp gốc không đọc được ngân sách ngày — không di trú (đọc lỗi = từ chối)")
            return None
        sp_all = self.v.stat("campaign", key, 28)["spend"]
        sp_move = sum(self.v.stat("keyword", e.ref.key(), 28)["spend"] for e in kws)
        if sp_all <= 0 or sp_move <= 0:
            self.skip(key0, rule, "chưa có chi 28 ngày của phần keyword cần tách — không tính được phần ngân sách di trú")
            return None
        # mỗi bước hạ ≤ trần cứng writer 50% và ≤ bước cắt ngân sách của policy (G14 đo |rules.R7_pacing.cut_step|,
        # khai dạng số ÂM); đọc lỗi → không di trú (không đoán bước)
        try:
            cut_cap = min(S10_MIGRATE_MAX_CUT, abs(float(self.sp("rules.R7_pacing.cut_step", S10_MIGRATE_MAX_CUT))))
        except (TypeError, ValueError):
            self.skip(key0, rule, "không đọc được bước cắt ngân sách (rules.R7_pacing.cut_step) — không di trú")
            return None
        before = float(c.daily_budget)
        x = round_down(min(cut_cap * before, before * sp_move / sp_all))
        if x < 0.01 or before - x < 0.01:
            self.skip(key0, rule, "phần ngân sách di trú quá nhỏ")
            return None
        return x

    def migrate_cut(self, rule: M.RuleId, c: M.EntityState, x: float, kws: list[M.EntityState], tgt: str, gid: str,
                    head: str) -> M.Action:
        """Bước (1) của nhóm di trú: hạ ngân sách ngày camp gốc đúng phần X (seq 0 — các bước sau chỉ chạy khi bước này
        EXECUTED, tức writer đọc lại khớp)."""
        before = float(c.daily_budget)
        after = round_down(before - x)
        sp_all = self.v.stat("campaign", c.ref.key(), 28)["spend"]
        sp_move = sum(self.v.stat("keyword", e.ref.key(), 28)["spend"] for e in kws)
        cut = self.setf(rule, c.ref, M.Field.DAILY_BUDGET, before, after, DOWN, self.cell_of(c),
                        f"{head}: hạ ngân sách ngày {fnum(before)} → {fnum(after)} USD (−{fnum(x)} USD = phần chi 28 ngày "
                        f"của {len(kws)} keyword loại {TYPE_LABEL.get(tgt)})",
                        {"migrate_daily_budget": x, "share28": sp_move / sp_all if sp_all > 0 else None}, group=gid,
                        seq=0, delta=-x * self.pl.days_rem)
        cut.step_pct = round((after - before) / before, 6)
        return cut

    def live_seed_source(self, mkt: str, sd: list[dict]) -> Optional[tuple[str, M.EntityState, list[M.EntityState]]]:
        """structure R8: hạt giống đang chạy Exact (đang phục vụ) ở camp khác cùng thị trường → (key camp nguồn, camp,
        keyword sẽ dời). Nhiều camp nguồn → camp có chi 28 ngày của các keyword đó lớn nhất (mỗi nhóm dời từ MỘT camp).
        Không hạt nào đang chạy → None."""
        live = self.exact_serving(mkt)
        by_camp: dict[str, list[M.EntityState]] = {}
        for s in sd:
            for e in live.get(s["text"], []):
                by_camp.setdefault(str(e.ref.campaign_id), []).append(e)
        if not by_camp:
            return None

        def sp(cid: str) -> float:
            return sum(self.v.stat("keyword", e.ref.key(), 28)["spend"] for e in by_camp[cid])
        cid = max(by_camp, key=lambda x: (sp(x), x))
        c = D.campaign_of(self.facts, cid)
        if c is None:
            return None
        return c.ref.key(), c, by_camp[cid]

    # ---------------------------------------------------------------- S11 negative chéo + đồng bộ hai chiều
    def s11_managed(self) -> set[str]:
        """id negative do máy tạo / quản (S11, N1 trong nhóm dựng khuôn, test) — chỉ những negative này được đồng bộ."""
        from asa_autopilot import watch as WT
        out: set[str] = set()
        for a in D.executed_actions(self.ls):
            ent = a.get("entity") or {}
            if str(D._val(ent.get("kind"))) != K.NEGATIVE.value:
                continue
            rule = str(D._val(a.get("rule_id")))
            if rule not in (R.S11_CROSS_NEG.value, R.S5_NEW_CAMPAIGN.value, R.S10_SPLIT.value, R.T_OPEN.value):
                continue
            if str(D._val(a.get("op"))) == M.Op.CREATE.value:
                cid = WT.created_id(a)
                if cid:
                    out.add(str(cid))
            elif ent.get("keyword_id"):
                out.add(str(ent.get("keyword_id")))
        for rid, rec in (getattr(self.facts, "created", None) or {}).items():
            if (rec or {}).get("kind") == "negative_create":
                out.add(str(rid))
        return out

    def camp_negatives(self, cid: str) -> dict[str, M.EntityState]:
        return {self.kw_text(e): e for _k, e in D.entities_of(self.facts, K.NEGATIVE)
                if str(e.ref.campaign_id) == str(cid) and not e.ref.adgroup_id and not e.deleted}

    def last_active(self, text: str, mkt: str) -> Optional[date]:
        """Ngày gần nhất một keyword cùng chữ (camp loại giữ chữ) ở thị trường còn có hiển thị — None = không rõ."""
        df = self.v.daily
        if df.empty or "entity_key" not in df.columns:
            return None
        keys = {e.ref.key() for e in self.keywords_in(mkt) if self.kw_text(e) == text and self.camp_type(e) in EXACT_TYPES}
        if not keys:
            return None
        rows = df[df["entity_key"].isin(keys)]
        if "level" in rows.columns:
            rows = rows[rows["level"].astype(str).str.lower() == "keyword"]
        if "impressions" in rows.columns:
            rows = rows[pd.to_numeric(rows["impressions"], errors="coerce").fillna(0) > 0]
        ds = [d for d in rows["_d"] if d is not None and not pd.isna(d)] if "_d" in rows.columns else []
        return max(ds) if ds else None

    def s11_cross_negative(self) -> None:
        if not self.smk or self.brands is None:
            return
        cfg = self.sp("structure.cross_negative", {}) or {}
        left = int(cfg.get("max_per_day", 50)) - self.count_recent({R.S11_CROSS_NEG.value}, 1)
        unblock = int(cfg.get("unblock_after_days", 7))
        managed = self.s11_managed()
        for mkt in sorted(self.smk):
            if left <= 0:
                break
            if not self.smk[mkt].get("allow_cross_negative"):
                continue
            serving = self.exact_serving(mkt)
            targets: list[tuple[str, M.EntityState, str]] = []
            for dk, dc in self.campaigns(mkt, CT.DISCOVERY.value):
                targets.append((dk, dc, "N1"))
            for ck, cc in self.campaigns(mkt):
                ct = D.entity_market_ctype(self.facts, cc)[1]
                if ct in (CT.DISCOVERY.value, CT.UNKNOWN.value) or cc.mixed or not self.broad_or_sm(cc):
                    continue
                targets.append((ck, cc, "N3"))
            for ck, cc, kind in targets:
                if left <= 0:
                    break
                if self.frozen(ck, cc, R.S11_CROSS_NEG):
                    continue
                negs = self.camp_negatives(cc.ref.campaign_id)
                own = {self.kw_text(e) for e in self.keywords_in(mkt, camp=cc.ref.campaign_id)}
                cell = self.cell_of(cc)
                for text in sorted(serving):
                    if left <= 0:
                        break
                    if kind == "N3" and (text in own or all(str(e.ref.campaign_id) == str(cc.ref.campaign_id)
                                                            for e in serving[text])):
                        continue
                    ne = negs.get(text)
                    if ne is not None:
                        if str(ne.status or "").upper() == "PAUSED" and str(ne.ref.keyword_id) in managed \
                                and self.neg_ok(text, mkt) and not self.frozen(ne.ref.key(), ne, R.S11_CROSS_NEG):
                            a = self.setf(R.S11_CROSS_NEG, ne.ref, M.Field.STATUS, "PAUSED", "ENABLED", DOWN, cell,
                                          f"Keyword '{text}' chạy lại ở camp khác cùng {mkt} → bật lại negative {kind} ở "
                                          f"camp {cc.name or cc.ref.campaign_id} (đồng bộ hai chiều)", {"sync": "on"})
                            if self.commit([a]):
                                left -= 1
                        continue
                    if not self.neg_ok(text, mkt):
                        continue
                    a = self.create(R.S11_CROSS_NEG, M.EntityRef(K.NEGATIVE, cc.ref.campaign_id, None, None, text, "EXACT"),
                                    {"text": text, "matchType": "EXACT", "campaignId": cc.ref.campaign_id,
                                     "status": "ACTIVE"}, DOWN, cell,
                                    f"Negative Exact '{text}' ({kind}) ở camp {cc.name or cc.ref.campaign_id}: keyword đang "
                                    f"chạy Exact ở camp khác cùng {mkt} — không tự đấu giá", {"kind": kind})
                    a.expectation = {"metric": "spend", "direction": "down", "term": text}
                    if self.commit([a]):
                        left -= 1
                for text, ne in sorted(negs.items()):
                    if left <= 0:
                        break
                    if str(ne.status or "").upper() not in ("ENABLED", "ACTIVE") or str(ne.ref.keyword_id) not in managed:
                        continue
                    if text in serving:
                        continue
                    last = self.last_active(text, mkt)
                    if last is None or (self.facts.as_of - last).days < unblock:
                        continue
                    if self.frozen(ne.ref.key(), ne, R.S11_CROSS_NEG):
                        continue
                    k = D.kpi_cell(self.alloc, self.b, cell)
                    a = self.setf(R.S11_CROSS_NEG, ne.ref, M.Field.STATUS, "ENABLED", "PAUSED", UP, cell,
                                  f"Keyword '{text}' đã ngừng chạy ở {mkt} từ {last.isoformat()} (≥ {unblock} ngày), không "
                                  f"còn bản ENABLED cùng chữ → tạm dừng negative ở camp {cc.name or cc.ref.campaign_id} để "
                                  "truy vấn quay lại nguồn hái (đồng bộ hai chiều)", {"sync": "off", "last_active":
                                                                                      last.isoformat()},
                                  delta=round(k, 2))
                    if self.commit([a]):
                        left -= 1

    def broad_or_sm(self, c: M.EntityState) -> bool:
        for _k, ag in D.entities_of(self.facts, K.ADGROUP):
            if str(ag.ref.campaign_id) == str(c.ref.campaign_id) and D.is_enabled(ag) and ag.search_match:
                return True
        return any(str(e.ref.match_type or "").upper() == "BROAD" and D.is_enabled(e)
                   for e in self.keywords_in(None, camp=c.ref.campaign_id))

    # ---------------------------------------------------------------- S12 mỗi keyword Exact chỉ ở một camp
    def s12_dedupe(self) -> None:
        if not self.smk:
            return
        cfg = self.sp("structure.dedupe", {}) or {}
        left = int(cfg.get("max_per_day", 10)) - self.count_recent({R.S12_DEDUPE.value}, 1)
        keep_days = int(cfg.get("keep_min_impr_days", 3))
        for mkt in sorted(self.smk):
            groups: dict[str, list[M.EntityState]] = {}
            for e in self.keywords_in(mkt):
                if str(e.ref.match_type or "").upper() != "EXACT" or not self.serving(e) or self.test_entity(e):
                    continue
                c = D.campaign_of(self.facts, e.ref.campaign_id)
                if c is None or c.mixed or self.camp_type(e) == CT.UNKNOWN.value:
                    continue        # camp trộn / chưa phân loại: S10 tách (chờ settle_days), S12 không đụng
                groups.setdefault(self.kw_text(e), []).append(e)
            for text, kws in sorted(groups.items()):
                if left <= 0:
                    return
                if len({str(e.ref.campaign_id) for e in kws}) < 2:
                    continue
                r = self.router.route(text, mkt)
                if r.ctype is None:
                    continue
                cands = [e for e in kws if self.camp_type(e) == r.ctype.value]
                if not cands:
                    self.skip(f"t={text}|{mkt}", R.S12_DEDUPE, f"không bản nào ở camp {TYPE_LABEL.get(r.ctype.value)} — "
                                                               "chưa khử trùng")
                    continue
                keep = max(cands, key=lambda e: (self.v.stat("keyword", e.ref.key(), 14)["spend"], e.ref.key()))
                if self.v.stat("keyword", keep.ref.key(), keep_days)["impressions"] <= 0:
                    self.skip(keep.ref.key(), R.S12_DEDUPE, f"bản giữ '{text}' chưa có hiển thị trong {keep_days} ngày — "
                                                            "chưa tạm dừng bản trùng")
                    continue
                for e in kws:
                    if left <= 0:
                        return
                    if str(e.ref.campaign_id) == str(keep.ref.campaign_id) or e.ref.key() in self.used:
                        continue
                    if self.frozen(e.ref.key(), e, R.S12_DEDUPE):
                        continue
                    a = self.setf(R.S12_DEDUPE, e.ref, M.Field.STATUS, e.status or "ENABLED", "PAUSED", DOWN,
                                  self.cell_of(e), f"Keyword Exact '{text}' chạy ở ≥ 2 camp cùng {mkt}: giữ bản ở camp "
                                                   f"{TYPE_LABEL.get(r.ctype.value)} (đang có hiển thị) → tạm dừng bản ở "
                                                   f"camp {e.ref.campaign_id}", {"keep": keep.ref.key()})
                    if self.commit([a]):
                        left -= 1

    # ---------------------------------------------------------------- S6 tạm dừng thứ thua
    def _s6_paused_28d(self) -> dict[str, set[str]]:
        """ô → camp máy đã dừng bằng S6 (không phải thử nghiệm) trong 28 ngày — để kẹp trần chi ô bị dừng."""
        out: dict[str, set[str]] = {}
        for a in D.executed_actions(self.ls):
            if str(D._val(a.get("rule_id"))) != R.S6_PAUSE_LOSER.value or (a.get("evidence") or {}).get("experiment_id"):
                continue
            ent = a.get("entity") or {}
            t = D.exec_time(a)
            if str(D._val(ent.get("kind"))) != K.CAMPAIGN.value or t is None or t < self.now - timedelta(days=28):
                continue
            out.setdefault(str(a.get("cell") or ""), set()).add(str(ent.get("campaign_id")))
        return out

    def _s9_reenabled(self) -> dict[str, datetime]:
        """Camp máy BẬT LẠI bằng S9 (sau khi S6 dừng) → thời điểm bật (mới nhất)."""
        out: dict[str, datetime] = {}
        for a in D.executed_actions(self.ls):
            if str(D._val(a.get("rule_id"))) != R.S9_REENABLE.value:
                continue
            ent = a.get("entity") or {}
            t = D.exec_time(a)
            if str(D._val(ent.get("kind"))) == K.CAMPAIGN.value and t is not None:
                k = f"C:{ent.get('campaign_id')}"
                out[k] = max(out.get(k, t), t)
        return out

    def s6_pause_loser(self) -> None:
        """S6 (P5 rep_39 §6): dừng camp khi CPI 28 ngày > x × max(KPI ô, KPI thị trường) — KPI ô co theo λ nên khi
        KPI bất khả thi mọi ô thành "≈ 2 × KPI ô"; dùng KPI thị trường làm sàn ngưỡng. KHÔNG áp camp Brand / camp
        chưa phân loại (UNKNOWN — máy không đụng, E3). Trần: Σ chi 28 ngày các camp S6 đã dừng trong ô (kể cả hôm nay)
        ≤ max_cell_spend_share_28d × chi ô — trừ camp CPI > feasibility.hard_max_cpi_x_kpi × KPI thị trường VÀ >
        feasibility.burn_vs_market_cpi_x × CPI 28 ngày của thị trường (chống đốt tiền: ngoại lai thật, không phải
        "mọi camp ≈ 2 × KPI" vì KPI đặt quá thấp). Camp S9 vừa bật lại: chấm như thứ mới (chi ≥ kill.spend_x_kpi × KPI và CPI > kill.cpi_x_kpi × KPI,
        hoặc đủ new_thing_eval_days mà CPI > KPI) trên số TỪ lúc bật lại."""
        c = self.sp("structure.pause_loser", {}) or {}
        mx = int(c.get("max_per_day", 2)) - self.count_recent({R.S6_PAUSE_LOSER.value}, 1)
        cap_share = float(c.get("max_cell_spend_share_28d", 0.30))
        hard_x = float(self.sp("feasibility.hard_max_cpi_x_kpi", 2.0))
        out_x = float(self.sp("feasibility.burn_vs_market_cpi_x", 1.5))
        n = 0
        cands: list[tuple[str, M.EntityState, str, dict]] = []
        paused = self._s6_paused_28d()
        cells28 = self.v.cell_stats(28)
        reen = self._s9_reenabled()
        kill_sx, kill_cx = float(self.kill.get("spend_x_kpi", 5.0)), float(self.kill.get("cpi_x_kpi", 1.5))
        mk28: dict[str, list[float]] = {}
        for ck, st in cells28.items():
            if D.cell_ctype(ck) != M.CampaignType.UNKNOWN.value:
                acc = mk28.setdefault(D.cell_market(ck) or "", [0.0, 0.0])
                acc[0] += float(st.get("spend", 0.0))
                acc[1] += float(st.get("installs", 0.0))
        for key, camp in self.campaigns():
            mkt, ct = D.entity_market_ctype(self.facts, camp)
            cell = D.cell_key(mkt, ct)
            k = D.kpi_cell(self.alloc, self.b, cell)
            km = D.kpi_target(self.alloc, self.b, mkt)
            kk = max(k, km)
            t_re = reen.get(key)
            if t_re is not None and t_re >= self.now - timedelta(days=28):
                age = max(1, (self.now - t_re).days)
                s = self.v.stat("campaign", key, min(age, 28))
                cpi = s["spend"] / s["installs"] if s["installs"] > 0 else math.inf
                lost = (s["spend"] >= kill_sx * kk and cpi > kill_cx * kk) or (age >= self.eval_days and cpi > kk)
                if not lost:
                    continue
                txt = "—" if math.isinf(cpi) else fnum(cpi)
                why = (f"Camp {camp.name or camp.ref.campaign_id} bật lại {age} ngày trước vẫn thua: chi {fnum(s['spend'])}"
                       f" USD, CPI {txt} USD (KPI {fnum(kk)} USD) → tạm dừng lại")
            else:
                s = self.v.stat("campaign", key, 28)
                cpi = s["spend"] / s["installs"] if s["installs"] > 0 else math.inf
                if not (cpi > float(c.get("cpi_x_kpi", 1.5)) * kk
                        and s["spend"] >= float(c.get("min_spend_x_kpi", 10.0)) * k):
                    continue
                txt = "—" if math.isinf(cpi) else fnum(cpi)
                why = (f"Camp {camp.name or camp.ref.campaign_id}: CPI 28 ngày {txt} USD > "
                       f"{fnum(float(c.get('cpi_x_kpi', 1.5)))} × max(KPI ô {fnum(k)}, KPI thị trường {fnum(km)}) USD, "
                       f"chi {fnum(s['spend'])} USD ≥ {fnum(float(c.get('min_spend_x_kpi', 10.0)))} × KPI → tạm dừng camp")
            if ct in (M.CampaignType.BRAND.value, M.CampaignType.UNKNOWN.value) or cell is None:
                self.skip(key, R.S6_PAUSE_LOSER, f"camp {TYPE_LABEL.get(ct, 'chưa phân loại')} — S6 không dừng camp "
                                                 "Brand / camp chưa phân loại (máy không đụng)")
                continue
            # chống đốt tiền: CPI camp > hard_max × KPI thị trường VÀ là ngoại lai so với CPI 28 ngày của chính thị trường
            # (> burn_vs_market_cpi_x ×). KPI đặt quá thấp (mọi camp ≈ 2 × KPI) KHÔNG biến mọi camp thành "đốt tiền".
            msp, mins = mk28.get(mkt or "", [0.0, 0.0])
            mcpi = msp / mins if mins > 0 else None
            burn = cpi > hard_x * km and (mcpi is None or cpi > out_x * mcpi)
            cands.append((key, camp, cell, {
                "why": why + (f" (CPI > {fnum(hard_x)} × KPI thị trường và > {fnum(out_x)} × CPI thị trường "
                              f"{fnum(mcpi)} USD: chống đốt tiền)" if burn else ""),
                "spend28": float(self.v.stat("campaign", key, 28)["spend"]), "burn": burn,
                "ev": {"cpi28": None if math.isinf(cpi) else cpi, "spend28": s["spend"], "installs28": s["installs"],
                       "kpi_cell": k, "kpi_market": km, "kpi_used": kk, "anti_burn": burn, "market_cpi28": mcpi,
                       "reenabled_at": t_re.isoformat() if t_re is not None else None}}))
        # thứ mới trượt A8 (từ sổ)
        kill_sx, kill_cx = float(self.kill.get("spend_x_kpi", 5.0)), float(self.kill.get("cpi_x_kpi", 1.5))
        for a in D.executed_actions(self.ls):
            if not a.get("is_experiment") or str(D._val(a.get("op"))) != M.Op.CREATE.value or not a.get("created_id"):
                continue
            ent = a.get("entity") or {}
            kind = str(D._val(ent.get("kind")))
            if kind == K.CAMPAIGN.value:
                key = f"C:{a['created_id']}"
            elif kind == K.ADGROUP.value:
                key = f"C:{ent.get('campaign_id')}/A:{a['created_id']}"
            else:
                continue
            e = (self.facts.entities or {}).get(key)
            if not D.is_enabled(e):
                continue
            t = D.exec_time(a)
            age = (self.now - t).days if t else 0
            cell = a.get("cell")
            k = D.kpi_cell(self.alloc, self.b, cell)
            level = "campaign" if kind == K.CAMPAIGN.value else "adgroup"
            s = self.v.stat(level, key, max(1, min(age, 28)))
            cpi = s["spend"] / s["installs"] if s["installs"] > 0 else math.inf
            win = (a.get("win_condition") or {}).get("max") or k
            lost = (s["spend"] >= kill_sx * k and cpi > kill_cx * k) or (age >= self.eval_days and cpi > float(win))
            if lost:
                txt = "—" if math.isinf(cpi) else fnum(cpi)
                cands.append((key, e, cell, {
                    "why": f"Thử nghiệm {a.get('action_id')} trượt điều kiện thắng sau {age} ngày: chi {fnum(s['spend'])} "
                           f"USD, CPI {txt} USD (ngưỡng {fnum(float(win))} USD) → tạm dừng",
                    "ev": {"experiment_id": a.get("action_id"), "age_days": age, "spend": s["spend"],
                           "installs": s["installs"], "kpi_cell": k}}))
        today_paused: dict[str, float] = {}
        for key, e, cell, info in cands:
            if n >= mx:
                break
            if key in self.used or self.frozen(key, e, R.S6_PAUSE_LOSER):
                continue
            if "spend28" in info and not info.get("burn"):
                cs = float(cells28.get(cell, {}).get("spend", 0.0))
                prev = sum(float(self.v.stat("campaign", f"C:{cid}", 28)["spend"]) for cid in paused.get(cell, set())
                           if f"C:{cid}" != key)
                share = (prev + today_paused.get(cell, 0.0) + info["spend28"]) / cs if cs > 0 else 1.0
                if share > cap_share + 1e-9:
                    self.skip(key, R.S6_PAUSE_LOSER, f"dừng camp này đưa phần chi ô {cell_txt(cell)} bị S6 dừng trong 28"
                                                     f" ngày lên {fpct(share)}% > trần {fpct(cap_share)}% — giữ camp, "
                                                     "để luật bid hạ dần")
                    continue
            a = self.setf(R.S6_PAUSE_LOSER, e.ref, M.Field.STATUS, e.status or "ENABLED", "PAUSED", DOWN, cell,
                          info["why"], info["ev"], delta=-(self.v.stat("campaign" if e.ref.kind == K.CAMPAIGN else
                                                                       "adgroup", key, 7)["spend"] / 7.0) *
                          self.pl.days_rem)
            a.expectation = {"metric": "spend", "direction": "down"}
            if e.intent_key:            # thực thể máy tạo: dòng sổ trỏ intent_key để generation_allowed khoá dựng lại
                a.intent_key = e.intent_key
                a.evidence["intent_key"] = e.intent_key
            if self.commit([a]):
                n += 1
                if "spend28" in info and cell:
                    today_paused[cell] = today_paused.get(cell, 0.0) + float(info["spend28"])

    # ---------------------------------------------------------------- S7 CPP · S8 audience
    def s7_cpp(self) -> None:
        cpp = getattr(self.facts, "cpp", None)
        if not isinstance(cpp, pd.DataFrame) or cpp.empty or "cpp_id" not in cpp.columns:
            self.diag_missing("cpp", R.S7_CPP)
            return
        ads = D.entities_of(self.facts, K.AD)
        if not ads:
            # Snapshot không có dòng ad nào (snapshot trước A6 / đường lui pf_bids) ⇒ KHÔNG biết ad group nào đã có ad;
            # coi mọi ad group là "chưa có ad" sẽ đề xuất gắn CPP trùng (ad ENABLED thứ hai). Thiếu dữ liệu ⇒ bỏ qua.
            self.diag_missing("ads", R.S7_CPP)
            return
        c = self.sp("structure.cpp", {}) or {}
        mx = int(c.get("max_per_day", 2)) - self.count_recent({R.S7_CPP.value}, 1)
        below = float(c.get("yield_below_median", 0.30))
        rows: list[tuple[str, M.EntityState, str, str, float]] = []
        for key, ag in D.entities_of(self.facts, K.ADGROUP):
            if not D.is_enabled(ag) or key in self.used:
                continue
            mkt, ct = D.entity_market_ctype(self.facts, ag)
            s = self.v.stat("adgroup", key, 28)
            if s["impressions"] > 0:
                rows.append((key, ag, str(mkt), D.cell_key(mkt, ct) or "", s["installs"] / s["impressions"]))
        has_ad = {str(e.ref.adgroup_id) for _, e in ads if not e.deleted}
        n = 0
        no_fit: set[str] = set()
        for cell in sorted({r[3] for r in rows}):
            ys = sorted(r[4] for r in rows if r[3] == cell)
            med = ys[len(ys) // 2] if len(ys) % 2 else (ys[len(ys) // 2 - 1] + ys[len(ys) // 2]) / 2
            for key, ag, mkt, _, y in [r for r in rows if r[3] == cell]:
                if n >= mx or med <= 0 or y > (1 - below) * med or str(ag.ref.adgroup_id) in has_ad:
                    continue
                pool = cpp[cpp["market"].astype(str) == mkt] if "market" in cpp.columns else cpp.iloc[0:0]
                if pool.empty:
                    # Không CPP nào có tín hiệu thị trường này (tên / locale riêng) → thiếu dữ liệu, KHÔNG gắn CPP
                    # của thị trường khác (locale gốc dùng chung không phải tín hiệu — facts.load_cpp).
                    if mkt not in no_fit and isinstance(self.diags, list):
                        no_fit.add(mkt)
                        self.diags.append(M.Diag(code="A13", entity_key=None, cell=cell, priority="P3",
                                                 detail={"source": "cpp_market", "market": mkt,
                                                         "rule": R.S7_CPP.value, "missing": True,
                                                         "note": f"không CPP nào có tín hiệu thị trường {mkt} (tên "
                                                                 "hoặc locale riêng) — bỏ qua S7, không gắn CPP "
                                                                 "thị trường khác"}))
                    continue
                if self.frozen(key, ag, R.S7_CPP):
                    continue
                pg = pool.sort_values("cpp_id").iloc[0]
                a = self.create(R.S7_CPP, M.EntityRef(K.AD, ag.ref.campaign_id, ag.ref.adgroup_id, None,
                                                      str(pg["cpp_id"]), None),
                                {"name": f"{mkt}_{self.b.product}_CPP_auto_{self.stamp}", "productPageId": str(pg["cpp_id"]),
                                 "campaignId": ag.ref.campaign_id, "adGroupId": ag.ref.adgroup_id, "status": "ENABLED"},
                                NONE, cell, f"Yield 28 ngày của ad group {ag.name or ag.ref.adgroup_id} "
                                f"{fnum(y * 100, 2)}% thấp hơn trung vị ô {fnum(med * 100, 2)}% ≥ {fpct(below)}% → gắn CPP "
                                f"có sẵn {pg['cpp_id']}", {"yield28": y, "cell_median_yield": med},
                                exp_cap=0.0)
                if self.commit([a]):
                    n += 1

    def s8_audience(self) -> None:
        """§4.3 Đối tượng hiển thị — CHỈ khi tách để đo: bản sao ad group cho khách đã tải app (appDownloader
        include = adamId của sản phẩm) với bid thấp hơn. SPEC v3 F6: MỘT nhóm nguyên tử — tạo bản sao PAUSED → chép
        keyword ENABLED của ad group gốc (bid × returning_bid_factor) → bật bản sao; cả nhóm tính vào quỹ thử. Mặc định
        TẮT bằng policy `structure.audience.enabled` (bật bằng commit sau khi duyệt). ≤ max_per_week; bỏ qua ô đã có ad
        group tách khách cũ/mới (đang đo rồi)."""
        if self.sp("structure.audience.enabled", False) is not True:
            self.skip("*", R.S8_AUDIENCE, "S8 đang tắt (policy structure.audience.enabled = false)")
            return
        aud = getattr(self.facts, "audience", None)
        if not isinstance(aud, pd.DataFrame) or aud.empty:
            self.diag_missing("audience", R.S8_AUDIENCE)
            return
        c = self.sp("structure.audience", {}) or {}
        if self.count_recent({R.S8_AUDIENCE.value}, 7) >= int(c.get("max_per_week", 1)):
            self.skip("*", R.S8_AUDIENCE, "đã tách đối tượng trong 7 ngày qua (≤ 1/tuần)")
            return
        factor = float(c.get("returning_bid_factor", 0.7))
        min_ins = float(c.get("min_installs_28d", 30))
        adam = str(getattr(self.facts, "adam_id", "") or "")
        if not adam:
            return
        split_cells = set()
        for r in aud.to_dict("records"):
            if r.get("split"):
                split_cells.add(D.cell_key(str(r.get("market") or ""), str(r.get("ctype") or "")))
        known = {(str(r["campaign_id"]), str(r["adgroup_id"])) for r in aud.to_dict("records")}
        best: Optional[tuple[float, str, M.EntityState, str]] = None
        for key, ag in D.entities_of(self.facts, K.ADGROUP):
            if not D.is_enabled(ag) or key in self.used or ag.default_bid is None:
                continue
            if (str(ag.ref.campaign_id), str(ag.ref.adgroup_id)) not in known:
                continue
            mkt, ct = D.entity_market_ctype(self.facts, ag)
            cell = D.cell_key(mkt, ct)
            if not cell or cell in split_cells or ct in (M.CampaignType.UNKNOWN.value, "UNKNOWN"):
                continue
            s = self.v.stat("adgroup", key, 28)
            if s["installs"] < min_ins:
                continue
            if best is None or s["installs"] > best[0]:
                best = (s["installs"], key, ag, cell)
        if best is None:
            self.skip("*", R.S8_AUDIENCE, f"không ad group nào đủ {fnum(min_ins, 0)} install/28 ngày ở ô chưa tách đối tượng")
            return
        ins, key, ag, cell = best
        if self.frozen(key, ag, R.S8_AUDIENCE):
            return
        from autopilot_core import structops as SO
        bid = round_down(float(ag.default_bid) * factor)
        kws = [e for e in self.keywords_in(None, camp=ag.ref.campaign_id)
               if str(e.ref.adgroup_id) == str(ag.ref.adgroup_id) and D.is_enabled(e) and e.bid]
        if not kws:
            self.skip(key, R.S8_AUDIENCE, "ad group gốc không có keyword đang chạy để chép — không tạo bản sao rỗng")
            return
        base = {"product": self.code, "network": "ASA", "kind": "ad_group_create", "parent": str(ag.ref.adgroup_id),
                "purpose": "split", "key_content": [], "language": None, "market": D.cell_market(cell), "test_id": None}
        ok, refused = SO.generation_allowed(self.lines, base, now=self.now,
                                            max_generations=int(self.sp("structure.regen_max_generations", 3)),
                                            relock_days=int(self.sp("structure.regen_relock_days", 90)))
        if not ok:
            self.skip(key, R.S8_AUDIENCE, f"không tạo lại bản sao đối tượng: {refused}")
            return
        gen = SO.generation(self.lines, base) + 1
        ik = SO.intent_key({**base, "generation": gen})
        name = SO.machine_name([str(ag.name or ag.ref.adgroup_id), "returning"], ik[:8], prefix="", max_len=200,
                               body_max=150)
        k = D.kpi_cell(self.alloc, self.b, cell)
        cost = float(self.kill.get("spend_x_kpi", 5.0)) * k
        if not self.experiment_ok(cost, key, R.S8_AUDIENCE):
            return
        lab = f"NEW:aud-{ag.ref.adgroup_id}:ag"
        gid = f"S8-{ag.ref.adgroup_id}-{self.stamp}"
        agref = M.EntityRef(K.ADGROUP, ag.ref.campaign_id, lab)
        cr = self.create(R.S8_AUDIENCE, agref,
                         {"name": name, "status": "PAUSED", "defaultBidAmount": bid, "automatedKeywordsOptIn": False,
                          "campaignId": ag.ref.campaign_id, "pricingModel": "CPC", "currency": self.b.currency,
                          "targetingDimensions": {"appDownloaders": {"included": [adam], "excluded": []}},
                          "_intent_key": ik},
                         NONE, cell, f"Ad group {ag.name or ag.ref.adgroup_id} có {fnum(ins, 0)} install/28 ngày, ô {cell} "
                         f"chưa tách khách cũ/mới → tạo bản sao TẠM DỪNG cho khách đã tải app, default bid "
                         f"{fnum(bid)} USD = {fpct(factor)}% bid gốc {fnum(float(ag.default_bid))} USD; chép "
                         f"{len(kws)} keyword rồi bật trong cùng nhóm",
                         {"installs28": ins, "default_bid": float(ag.default_bid), "bid_factor": factor,
                          "intent": base, "generation": gen, "allowed_levers": ["status"]},
                         group=gid, seq=0, exp_cap=cost, k=k)
        cr.placeholder, cr.intent_key, cr.purpose = lab, ik, "split"
        acts = [cr]
        for e in kws:
            t = self.kw_text(e)
            kb = round_down(float(e.bid) * factor)
            if kb < 0.01:
                continue
            kw = self.create(R.S8_AUDIENCE, M.EntityRef(K.KEYWORD, ag.ref.campaign_id, lab, None, t,
                                                        str(e.ref.match_type or "EXACT").upper()),
                             {"text": t, "matchType": str(e.ref.match_type or "EXACT").upper(), "bidAmount": kb,
                              "currency": self.b.currency, "status": "ACTIVE", "campaignId": ag.ref.campaign_id,
                              "adGroupId": lab}, NONE, cell,
                             f"Chép keyword '{t}' sang bản sao đối tượng, bid {fnum(kb)} USD = {fpct(factor)}% bid gốc",
                             {"bid": kb}, group=gid, seq=len(acts), parent=cr.action_id)
            kw.purpose = "split"
            acts.append(kw)
        acts.append(self.setf(R.S8_AUDIENCE, agref, M.Field.STATUS, "PAUSED", "ENABLED", UP, cell,
                              f"Bật bản sao đối tượng '{name}' sau khi chép keyword và đọc lại khớp", {"intent_key": ik},
                              group=gid, seq=len(acts), parent=cr.action_id, exp_cap=cost, k=k,
                              rollback={"type": "pause_if_lose", "revert_to": "PAUSED"}))
        self.commit(acts, exp_cost=cost)

    # ---------------------------------------------------------------- S9 bật lại từ khoá máy đã pause
    def s9_reenable(self) -> None:
        days = int(self.sp("structure.reenable_after_days", 14))
        mx = int(self.sp("structure.reenable_max_per_day", REENABLE_MAX_PER_DAY_DEFAULT)) - \
            self.count_recent({R.S9_REENABLE.value}, 1)
        done_before = {D.action_entity_key(a) for a in D.executed_actions(self.ls)
                       if str(D._val(a.get("rule_id"))) == R.S9_REENABLE.value}
        n = 0
        for a in sorted(D.executed_actions(self.ls), key=lambda x: str(x.get("action_id"))):
            if n >= mx:
                break
            if str(D._val(a.get("rule_id"))) != R.R1_BRAKE.value or str(D._val(a.get("field"))) != M.Field.STATUS.value \
                    or str(a.get("after")).upper() != "PAUSED":
                continue
            key = D.action_entity_key(a)
            t = D.exec_time(a)
            if not key or t is None or key in done_before or key in self.used or self.now < t + timedelta(days=days):
                continue
            e = (self.facts.entities or {}).get(key)
            if e is None or e.deleted or str(e.status or "").upper() != "PAUSED" or e.ref.kind != K.KEYWORD:
                continue
            if self.frozen(key, e, R.S9_REENABLE):
                continue
            mkt, ct = D.entity_market_ctype(self.facts, e)
            why = self.pl.up_block(mkt)
            if why:
                self.skip(key, R.S9_REENABLE, why)
                continue
            cell = D.cell_key(mkt, ct)
            k = D.kpi_cell(self.alloc, self.b, cell)
            cost = float(self.sp("rules.R1_brake.spend_x_kpi_cell", 2.0)) * k
            if not self.experiment_ok(cost, key, R.S9_REENABLE):
                continue
            act = self.setf(R.S9_REENABLE, e.ref, M.Field.STATUS, "PAUSED", "ENABLED", UP, cell,
                            f"Từ khoá '{D.norm(e.ref.text or e.name)}' máy đã tạm dừng {(self.now - t).days} ngày trước "
                            f"({a.get('action_id')}) → bật lại thử một lần, trần chi thử {fnum(cost)} USD",
                            {"paused_by": a.get("action_id"), "paused_days": (self.now - t).days, "kpi_cell": k},
                            exp_cap=cost, k=k, parent=a.get("action_id"),
                            rollback={"type": "pause_if_lose", "revert_to": "PAUSED"})
            if self.commit([act], exp_cost=cost):
                n += 1
        # Camp do S6 dừng (P5 rep_39 §6): sau reenable_after_days bật lại MỘT lần như thứ mới — trần chi thử =
        # new_thing_kill.spend_x_kpi × KPI; S6 chấm lại trên số từ lúc bật (thua → dừng lại, không bật lần hai).
        for a in sorted(D.executed_actions(self.ls), key=lambda x: str(x.get("action_id"))):
            if n >= mx:
                break
            ent = a.get("entity") or {}
            if str(D._val(a.get("rule_id"))) != R.S6_PAUSE_LOSER.value or str(D._val(ent.get("kind"))) != K.CAMPAIGN.value \
                    or str(D._val(a.get("field"))) != M.Field.STATUS.value or str(a.get("after")).upper() != "PAUSED" \
                    or (a.get("evidence") or {}).get("experiment_id"):
                continue
            key = D.action_entity_key(a)
            t = D.exec_time(a)
            if not key or t is None or key in done_before or key in self.used or self.now < t + timedelta(days=days):
                continue
            e = (self.facts.entities or {}).get(key)
            if e is None or e.deleted or str(e.status or "").upper() != "PAUSED":
                continue
            if self.frozen(key, e, R.S9_REENABLE):
                continue
            mkt, ct = D.entity_market_ctype(self.facts, e)
            why = self.pl.up_block(mkt)
            if why:
                self.skip(key, R.S9_REENABLE, f"bật lại camp do S6 dừng: {why}")
                continue
            cell = D.cell_key(mkt, ct)
            kk = max(D.kpi_cell(self.alloc, self.b, cell), D.kpi_target(self.alloc, self.b, mkt))
            cost = float(self.kill.get("spend_x_kpi", 5.0)) * kk
            if not self.experiment_ok(cost, key, R.S9_REENABLE):
                continue
            bud = float(e.daily_budget or 0.0)
            act = self.setf(R.S9_REENABLE, e.ref, M.Field.STATUS, "PAUSED", "ENABLED", UP, cell,
                            f"Camp {e.name or e.ref.campaign_id} máy đã tạm dừng (S6) {(self.now - t).days} ngày trước "
                            f"({a.get('action_id')}) → bật lại thử một lần, trần chi thử {fnum(cost)} USD; thua lại thì "
                            "S6 dừng hẳn",
                            {"paused_by": a.get("action_id"), "paused_days": (self.now - t).days, "kpi_used": kk,
                             "daily_budget": bud},
                            exp_cap=cost, k=kk, parent=a.get("action_id"), delta=bud * self.pl.days_rem,
                            rollback={"type": "pause_if_lose", "revert_to": "PAUSED"})
            if self.commit([act], exp_cost=cost):
                n += 1

    def s4_turned_off_recently(self, key: str) -> bool:
        for a in D.executed_actions(self.ls):
            if str(D._val(a.get("rule_id"))) != R.S4_SEARCH_MATCH.value or a.get("entity_key") != key:
                continue
            if a.get("after") is not False and str(a.get("after")).lower() != "false":
                continue
            t = D.exec_time(a)
            if t is not None and t >= self.now - timedelta(days=S4_REENABLE_BLOCK_DAYS):
                return True
        return False

    def searchterms_ok(self) -> bool:
        g = (getattr(self.facts, "integrity", None) or {}).get("searchterms")
        return bool(g.get("ok")) if isinstance(g, dict) else False

    def run(self) -> list[M.Action]:
        st_ok = self.searchterms_ok()
        if not st_ok:
            # search term thiếu/cũ: "0 dòng" do thiếu dữ liệu không được đọc thành "0 search term"
            for r in (R.S1_HARVEST, R.S2_NEGATIVE, R.S3_MATCH_TYPE, R.S4_SEARCH_MATCH):
                self.skip("*", r, "dữ liệu search term thiếu/cũ — bỏ luật dựa search term hôm nay")
        if not self.facts.integrity_ok:
            # cổng toàn vẹn trượt → chỉ việc giảm chi
            if st_ok:
                self.s2_negative()
            self.s6_pause_loser()
            self.skip("*", R.S1_HARVEST, "cổng toàn vẹn chưa đạt — chỉ negative / tạm dừng")
            return self.out
        st_rules = {self.s1_harvest, self.s2_negative, self.s3_match_type, self.s4_search_match}
        # SPEC v3: S10 (tách camp trộn) → S12 (khử trùng Exact) → S11 (negative chéo + đồng bộ) trước S5 (dựng khuôn):
        # khuôn chỉ dựng phần THIẾU sau khi tách / khử trùng đã nhận thực thể của lượt này
        for fn in (self.s6_pause_loser, self.s2_negative, self.s1_harvest, self.s3_match_type, self.s4_search_match,
                   self.s9_reenable, self.s10_split, self.s12_dedupe, self.s11_cross_negative, self.s5_new_campaign,
                   self.s7_cpp, self.s8_audience):
            if fn in st_rules and not st_ok:
                continue
            rule = {self.s1_harvest: R.S1_HARVEST, self.s2_negative: R.S2_NEGATIVE}.get(fn)
            if rule is not None and not self.pl.rule_on(rule):
                continue
            fn()
        if self.alloc is not None and self.alloc.regime == M.Regime.CUT:
            # CUT ⇒ chỉ DOWN; nhóm nguyên tử có phần không-DOWN thì bỏ cả nhóm (không để negative lẻ của harvest)
            drop = {a.group_id for a in self.out if a.group_id and a.direction != DOWN}
            self.out = [a for a in self.out if a.direction == DOWN and (not a.group_id or a.group_id not in drop)]
        return self.out


def plan_structure(facts: M.Facts, alloc: Optional[M.Allocation], quality: Optional[dict], diags: Any,
                   ledger_state: Any, memory: Optional[M.Memory], bundle: M.Bundle, ctx: M.RunContext, *,
                   siblings: Optional[pd.DataFrame] = None, numeric_actions: Optional[list] = None,
                   id_start: int = 501, skipped: Optional[list] = None, lines: Optional[list] = None) -> list[M.Action]:
    """Lập lệnh đổi khung. `numeric_actions` (tuỳ chọn) = kết quả plan_numeric để giữ 1 action/thực thể;
    `siblings` = account_state.sibling_keywords(...) (None → facts.sibling_kw); `lines` = dòng sổ ĐÃ kiểm chuỗi băm
    (SPEC v3: generation_allowed của dựng khuôn / S10 / S8, thực thể test đang mở). Không có sổ → coi như sổ rỗng
    (thế hệ 1); guard G32 vẫn đòi sổ ở pha PLAN / EXECUTE (đọc lỗi = từ chối)."""
    return _S(facts, alloc, quality, diags, ledger_state, memory, bundle, ctx, siblings, numeric_actions, id_start,
              skipped, lines=lines).run()


# ----------------------------------------------------------------------------------------------- SPEC v3: sau classify
def _only_down_camps(facts: M.Facts, diags: Any) -> dict[str, str]:
    """campaign_id → lý do "chỉ được giảm": camp khai `mixed` (§C.3) hoặc camp A17 — loại suy TỪ TÊN mà keyword thuộc
    loại khác (§C.4.2 mục 6)."""
    out: dict[str, str] = {}
    for _k, c in D.entities_of(facts, K.CAMPAIGN):
        if getattr(c, "mixed", False) and not c.deleted:
            out[str(c.ref.campaign_id)] = "camp khai mixed (trộn loại) — chỉ được giảm khi máy tự quyết"
    for cid in D.a17_campaigns(diags or []):
        out.setdefault(str(cid), "camp loại suy từ tên nhưng keyword thuộc loại khác (A17) — chỉ được giảm, đề xuất "
                                 "khai campaigns[].type")
    return out


def post_classify(actions: list[M.Action], bundle: M.Bundle, facts: M.Facts, diags: Any = None, *,
                  day: Optional[date] = None) -> None:
    """Chạy NGAY SAU policy.classify. Lệnh TĂNG chi (không phải đổi khung / hoàn / lệnh người) trên camp "chỉ được
    giảm" (`mixed`, A17) đang AUTO → NEEDS_APPROVAL bậc LEADER (§C.3, §C.4.2 mục 6; guard G32 chặn nếu lọt). Nhóm
    nguyên tử có một bước bị nâng → cả nhóm cùng lớp; lệnh lẻ gom vào nhóm SCALE-<ngày> như policy.classify."""
    only_down = _only_down_camps(facts, diags)
    if not only_down:
        return
    skip_rules = set(M.STRUCTURE_RULES) | set(M.ROLLBACK_RULES) | {R.MANUAL_ORDER, R.SELFCHECK}
    touched: list[M.Action] = []
    for a in actions:
        if a.cls != M.ActionClass.AUTO or a.direction != UP or a.rule_id in skip_rules:
            continue
        why = only_down.get(str(a.entity.campaign_id or ""))
        if not why:
            continue
        a.cls, a.tier, a.state = M.ActionClass.NEEDS_APPROVAL, M.ApprovalTier.LEADER, M.ActionState.PENDING_APPROVAL
        a.evidence["only_down"] = why
        touched.append(a)
    gids = {a.group_id for a in touched if a.group_id}
    for a in actions:
        if a.group_id in gids and a.cls == M.ActionClass.AUTO:
            a.cls, a.tier, a.state = M.ActionClass.NEEDS_APPROVAL, M.ApprovalTier.LEADER, M.ActionState.PENDING_APPROVAL
    loose = [a for a in touched if not a.group_id]
    if loose:
        d0 = day or datetime.now(timezone.utc).date()
        gid = f"SCALE-{d0.strftime('%Y%m%d')}"
        members = [a for a in actions if a.group_id == gid] + loose
        top = M.ApprovalTier.OWNER if any(a.tier == M.ApprovalTier.OWNER for a in members) else M.ApprovalTier.LEADER
        for a in loose:
            a.group_id, a.group_seq = gid, 0
        for a in members:
            a.tier = top


def killed_alerts(facts: Optional[M.Facts], *, killed: bool, now: Optional[datetime] = None) -> list[dict]:
    """I8 / §A.10: sản phẩm đang DỪNG (máy không ghi được gì, kể cả tạm dừng) mà còn thực thể MÁY TẠO (STRUCT_CREATED)
    đang BẬT → MỘT cảnh báo khẩn P1 mỗi lượt, liệt kê từng thực thể kèm ngày nền tảng tự dừng (endTime) và việc tay.
    Thực thể máy tạo không tìm thấy trong dữ liệu (không đọc được trạng thái) cũng được liệt kê (đọc lỗi = phía an toàn)."""
    if not killed or facts is None:
        return []
    created = getattr(facts, "created", None) or {}
    ents = getattr(facts, "entities", None) or {}
    rows: list[tuple[str, str]] = []
    seen: set[str] = set()
    for _eid, rec in sorted(created.items(), key=lambda kv: str(kv[0])):
        rec = rec or {}
        cid = str(rec.get("campaign_id") or "")
        kind = str(rec.get("kind") or "")
        if kind in ("campaign_create", "campaign_clone"):
            keys = [(M.EntityRef(K.CAMPAIGN, cid).key(), "camp")]
        elif kind == "ad_group_create":
            keys = [(M.EntityRef(K.ADGROUP, cid, str(ag)).key(), "ad group") for ag in rec.get("ad_group_ids") or []]
        else:
            continue
        for key, what in keys:
            if key in seen:
                continue
            seen.add(key)
            e = ents.get(key)
            if e is not None and (e.deleted or not D.is_enabled(e)):
                continue
            state = "đang BẬT" if e is not None else "không đọc được trạng thái"
            end = str(rec.get("end_date") or "")[:10]
            tail = f"Apple tự dừng ngày {end}" if end else "KHÔNG có ngày tự dừng"
            label = (e.name if e is not None and e.name else rec.get("name")) or key
            rows.append((key, f"{what} '{label}' ({state}; {tail})"))
    if not rows:
        return []
    return [{"kind": "KILL_MAY_TAO", "urgent": True, "priority": "P1",
             "subject": "kill_created:" + ",".join(k for k, _t in rows),
             "text": (f"Sản phẩm đang DỪNG nên máy không ghi được gì (kể cả tạm dừng), nhưng còn {len(rows)} thực thể "
                      "máy tạo có thể đang chi tiền: " + "; ".join(t for _k, t in rows)
                      + ". Việc tay: tắt các thực thể này trên giao diện Apple Ads, hoặc gỡ dừng (TIEPTUC) để máy tự "
                        "tạm dừng.")}]
