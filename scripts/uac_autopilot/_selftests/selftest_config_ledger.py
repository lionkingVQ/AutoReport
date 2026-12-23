"""Selftest nhóm `config_ledger` — chủ: config-ledger (config.py, ledger.py, account_state.py).

Hợp đồng: contract.md §6. Phủ: gộp sâu + chặn nới; control hợp lệ/sai; kích hoạt theo mã KHOÁ (D5 14/11/2026:
đổi control / người duyệt → SHADOW; đổi policy / engine → vẫn ACTIVE, chỉ drift kiểm toán; khối `activation` của
control không còn bắt buộc); quyền chạy = giữ khoá sổ khoá chung (D3, holds tiêm); trần cấp tài khoản chia theo số
máy (D7); chuỗi sổ (sửa một dòng, tính lại băm không có khoá → bắt được); derive_state tất định; next_action_id;
run_lock; export_sanitized; account_state đếm 10/tài khoản/ngày + quota phần an toàn; ghi sổ đồng thời (luồng +
tiến trình).

Chạy riêng (offline, vài giây):
    python scripts/uac_autopilot/_selftests/selftest_config_ledger.py
"""
from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
import tempfile
import threading
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import fakes as F  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

UTC = timezone.utc
NOW = datetime(2026, 11, 6, 3, 0, tzinfo=UTC)          # 10:00 giờ tài khoản giả (GMT+7)
KEY = F.FAKE_SECRET_KEYS["ledger"]
AKEY = F.FAKE_SECRET_KEYS["account"]
CODE = F.FAKE_CODE


# ----------------------------------------------------------------------------- dựng đối tượng
def _run(slot: str = "MAIN") -> T.RunContext:
    return T.RunContext(run_id=f"{CODE}-20261106T030000-{slot}", product=CODE, slot=T.RunSlot(slot), now=NOW,
                        as_of=date(2026, 11, 6), is_runner=True, dry_run=False)


def _action(aid: str, cid: str = "501", field: str = "target_cpa", before: Any = 10.0, after: Any = 9.5,
            cls: str = "AUTO", state: str = "PENDING_VETO", rule: str = "R6_PRESSURE",
            parent: str | None = None) -> T.Action:
    d = T.direction_of(field, before, after)
    p = T.Proposal(product=CODE, customer_id=F.FAKE_ACCOUNT, campaign_id=cid, app_id=F.FAKE_APP, cell=F.CELL_M1,
                   rule_id=T.RuleId(rule), field=T.Field(field), before=before, after=after,
                   step_pct=T.step_pct(field, before, after), direction=d, currency=F.FAKE_CURRENCY,
                   evidence={"cpi7": 9.1}, expectation=T.Expectation("CPI7", 8.6, 9.0, ["2026-11-13"], "2026-11-20"),
                   rollback_condition=T.RollbackCondition("ε > 3,5", [{"kind": "eps_gt", "value": 3.5}]),
                   review_date="2026-11-20", diag_codes=[T.DiagCode.D02], campaign_name=f"camp {cid}",
                   parent_id=parent, is_increase=d is T.Direction.UP)
    return T.Action(action_id=aid, proposal=p, classification=T.Classification(T.ActionClass(cls), ["thử"]),
                    state=T.ActionState(state), run_id=_run().run_id, created_at=NOW.isoformat(),
                    expires_at=(NOW + timedelta(hours=24)).isoformat())


HASHES = {"control_sha": "c" * 64, "policy_sha": "p" * 64, "engine_sha": "e" * 64, "approvers_sha": "a" * 64}


def _ent(ev: T.LedgerEvent, a: T.Action, **extra: Any) -> dict[str, Any]:
    from uac_autopilot import ledger as L
    actor = extra.pop("actor", f"{T.BOT_ACTOR_PREFIX}FAKE-RUNNER")
    return L.action_entry(ev, a, _run(), HASHES, actor=actor, **extra)


# ----------------------------------------------------------------------------- 1. chính sách
def _leaves(d: Any, prefix: str = "") -> list[str]:
    from uac_autopilot import config as C
    out = []
    for k, v in d.items():
        if str(k).startswith("_"):
            continue
        p = f"{prefix}{k}"
        if C.rule_for(p) is not None:
            out.append(p)
        elif isinstance(v, dict):
            out.extend(_leaves(v, p + "."))
        else:
            out.append(p + " (THIẾU LUẬT)")
    return out


def _shape(d: Any, skip_children: tuple[str, ...] = ("rounding",)) -> Any:
    if isinstance(d, dict):
        return {k: (None if k in skip_children else _shape(v)) for k, v in d.items() if not str(k).startswith("_")}
    return None


def _policy(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    # luật siết phủ MỌI khoá của _default mẫu
    missing = [x for x in _leaves(F.SAMPLE_POLICY["_default"]) if "THIẾU" in x]
    h.check("TIGHTEN_RULES phủ mọi khoá _default", not missing, str(missing[:5]))
    h.check("luật siết chỉ dùng chiều hợp lệ", set(C.TIGHTEN_RULES.values()) <= C._RULE_KINDS)
    # file thật: hợp lệ + cùng bộ khoá với mẫu (trừ bảng tiền tệ)
    real = json.loads((C.CODE_ROOT / "config" / T.POLICY_FILE_NAME).read_text(encoding="utf-8"))
    # D3 (14/11/2026): không còn runner cố định — runner_host/runner_user không khai ở đâu, không bắt buộc, không băm
    h.check("config/uac_autopilot.json thật KHÔNG khai runner",
            "runner_host" not in real["global"] and "runner_user" not in real["global"])
    h.check("runner_host/runner_user không còn là khoá global bắt buộc",
            not set(C.LEGACY_RUNNER_KEYS) & set(C.REQUIRED_GLOBAL_KEYS))
    from autopilot_core import settings as _CS
    core = _CS.load(C.CODE_ROOT)
    h.check("config/autopilot_core.json thật đọc được (không cần runner host/user)", core is not None and core.ok,
            str(getattr(core, "errors", "")))
    h.check("config/uac_autopilot.json thật hợp lệ", C.validate_policy(real) == [], str(C.validate_policy(real)[:3]))
    legacy = set(C.LEGACY_RUNNER_KEYS)
    h.check("file thật cùng bộ khoá với SAMPLE_POLICY (bỏ khoá runner cũ của mẫu)",
            _shape(real["_default"]) == _shape(F.SAMPLE_POLICY["_default"])
            and set(real["global"]) - legacy == set(F.SAMPLE_POLICY["global"]) - legacy)
    old = copy.deepcopy(real)
    old["global"]["runner_host"], old["global"]["runner_user"] = "", ""
    h.check("file cũ còn runner_host/user rỗng vẫn hợp lệ (bỏ qua, không lỗi)", C.validate_policy(old) == [])
    h.check("file thật kill_switch = false", real["global"]["kill_switch"] is False)
    h.check("file thật có bảng làm tròn tiền tệ thật", any(k != F.FAKE_CURRENCY for k in real["_default"]["rounding"]))

    with F.fake_root(tmp / "pol") as fr:
        pb = C.load_policy(CODE)
        h.check("load_policy: params = _default khi không có khối sản phẩm",
                T.canonical_json(pb.params) == T.canonical_json(C._strip_private(F.SAMPLE_POLICY["_default"])))
        h.check("policy_sha tất định", pb.sha == C.policy_sha(pb) == C.load_policy(CODE).sha)
        h.raises("mã sản phẩm chưa khai → ConfigError", T.ConfigError, C.load_policy, "QQ")
        h.raises("mã sai dạng → ConfigError", T.ConfigError, C.load_policy, "../ZZ")

        def with_block(block: dict[str, Any]) -> list[str]:
            pol = copy.deepcopy(F.SAMPLE_POLICY)
            pol[CODE] = block
            return C.validate_policy(pol)

        h.check("siết bước scale 20→10 hợp lệ", with_block({"scale": {"budget_step_pct": 10}}) == [])
        h.check("nới bước scale 20→30 bị chặn", any("nới" in e for e in with_block({"scale": {"budget_step_pct": 30}})))
        h.check("khoá lạ trong khối sản phẩm bị chặn", bool(with_block({"scale": {"khoa_la": 1}})))
        h.check("thêm nền tảng AUTO (subset) bị chặn",
                bool(with_block({"eligibility": {"auto_platforms": ["android", "ios"]}})))
        h.check("thêm primary_status bị chặn (superset) hợp lệ",
                with_block({"eligibility": {"blocked_primary_status": ["NOT_ELIGIBLE", "REMOVED", "ENDED", "PAUSED"]}}) == [])
        h.check("bỏ primary_status bị chặn bị từ chối",
                bool(with_block({"eligibility": {"blocked_primary_status": ["REMOVED"]}})))
        h.check("tắt DKIM bị chặn (true_only)", bool(with_block({"approval": {"require_dkim": False}})))
        h.check("khoảng sanity hẹp hơn hợp lệ", with_block({"sanity": {"tcpa_x_cpi28": [0.5, 2.0]}}) == [])
        h.check("khoảng sanity rộng hơn bị chặn", bool(with_block({"sanity": {"tcpa_x_cpi28": [0.1, 2.0]}})))
        h.check("đổi định nghĩa chẩn đoán (eq) bị chặn", bool(with_block({"diagnose": {"d06_tcpa_gap": 0.3}})))
        h.check("global theo sản phẩm bị chặn", bool(with_block({"global": {"kill_switch": True}})))
        h.check("thêm tiền tệ theo sản phẩm bị chặn",
                bool(with_block({"rounding": {"ABC": {"target_cpa": [[None, 1]], "daily_budget": [[None, 1]]}}})))
        h.check("kiểu sai (chuỗi thay số) bị chặn", bool(with_block({"auto_caps": {"budget_up_pct": "10"}})))
        bad_g = copy.deepcopy(F.SAMPLE_POLICY)
        bad_g["global"]["api_ops_reserved_safety"] = 900
        bad_g["global"]["no_auto_increase_weekdays"] = ["FRIDAY"]
        h.check("global thiếu khoá / sai số bị bắt", len(C.validate_policy(bad_g)) >= 2)
        # nhịp TUẦN của chất lượng (LuongTD 07/11/2026): global.quality + _default.quality.week_staleness_days
        # F4: lượt QUALITY thứ Năm 13:45 (sau 10:00) → cổng không được đòi tuần đó NGAY thứ Năm (lượt 10:00/12:00 hôm
        # ấy chưa có số) → sàn 5; lượt chạy trước 10:00 (thứ Sáu 09:00) thì 5 vẫn hợp lệ
        h.check("chất lượng: 4 khi lượt QUALITY thứ Năm sau 10:00 → bị chặn (MAIN/AUTO_UP thứ Năm trượt cổng)",
                bool(with_block({"quality": {"week_staleness_days": 4}})))
        early_run = copy.deepcopy(F.SAMPLE_POLICY)
        early_run["global"]["quality"]["weekly_run"] = {"dow": "FRI", "time": "09:00"}
        h.check("chất lượng: lượt QUALITY thứ Sáu 09:00 + staleness 5 hợp lệ", C.validate_policy(early_run) == [],
                str(C.validate_policy(early_run)))
        thu_early = copy.deepcopy(F.SAMPLE_POLICY)
        thu_early["global"]["quality"]["weekly_run"]["time"] = "09:00"
        h.check("global.quality: thứ Năm trước 13:30 (bảng CN + 3 chưa về) → bị bắt",
                any("quá sớm" in e for e in C.validate_policy(thu_early)), str(C.validate_policy(thu_early)))
        h.check("chất lượng: sản phẩm làm chậm nhịp (5→7) bị chặn",
                any("nới" in e for e in with_block({"quality": {"week_staleness_days": 7}})))
        h.check("chất lượng: đòi tuần trước khi R3 chín (3) bị chặn",
                bool(with_block({"quality": {"week_staleness_days": 3}})))
        for mut, name in ((lambda g: g.pop("quality"), "thiếu global.quality"),
                          (lambda g: g["quality"].update(cadence="daily"), "cadence daily"),
                          (lambda g: g["quality"]["weekly_run"].update(dow="TUE"), "chạy thứ Ba (R3 chưa chín)"),
                          (lambda g: g["quality"]["weekly_run"].update(time="25:00"), "giờ sai")):
            bad_q = copy.deepcopy(F.SAMPLE_POLICY)
            mut(bad_q["global"])
            h.check(f"global.quality: {name} → bị bắt", bool(C.validate_policy(bad_q)))
        late = copy.deepcopy(F.SAMPLE_POLICY)
        late["global"]["quality"]["weekly_run"]["dow"] = "SAT"       # kéo thứ Bảy mà cổng đòi từ thứ Sáu
        h.check("global.quality: lượt kéo SAU ngày cổng đòi tuần → bị bắt", bool(C.validate_policy(late)))
        bad_r = copy.deepcopy(F.SAMPLE_POLICY)
        bad_r["_default"]["rounding"]["XYZ"]["target_cpa"] = [[None, 0.1], [5.0, 0.01]]
        h.check("bảng làm tròn sai thứ tự bị bắt", bool(C.validate_policy(bad_r)))

        pol = copy.deepcopy(F.SAMPLE_POLICY)
        pol[CODE] = {"scale": {"budget_step_pct": 10}, "_doc": "siết thử"}
        fr.write_policy(pol)
        pz, py = C.load_policy(CODE), C.load_policy(F.FAKE_OTHER_CODE)
        h.check("gộp sâu: khoá siết đổi, khoá anh em giữ",
                pz.get("scale.budget_step_pct") == 10 and pz.get("scale.cum_max_pct") == 50
                and py.get("scale.budget_step_pct") == 20)
        h.check("policy_sha đổi khi khối sản phẩm đổi", pz.sha != pb.sha and py.sha == pb.sha)
        pol[CODE] = {"scale": {"budget_step_pct": 30}}
        fr.write_policy(pol)
        h.raises("load_policy nới → ConfigError", T.ConfigError, C.load_policy, CODE)
        fr.policy_path().unlink()
        h.raises("thiếu config/uac_autopilot.json → ConfigError", T.ConfigError, C.load_policy, CODE)
        fr.write_policy(F.SAMPLE_POLICY)

        st = C.rounding_steps(pb, F.FAKE_CURRENCY, T.Field.TARGET_CPA)
        h.check("rounding_steps đọc bảng", st == [(5.0, 0.01), (None, 0.1)], str(st))
        h.raises("tiền tệ chưa khai → ConfigError (G26)", T.ConfigError, C.rounding_steps, pb, "ABC",
                 T.Field.DAILY_BUDGET)
        h.raises("status không làm tròn", T.ConfigError, C.rounding_steps, pb, F.FAKE_CURRENCY, T.Field.STATUS)
        h.check("máy selftest không giữ khoá (gốc giả không có machine.json / sổ khoá)", C.is_runner(pb) is False
                and C.holds_claim(CODE) is False)
        h.check("policy nạp được không bắt khai runner + bỏ runner cũ khỏi global (không băm danh tính máy)",
                not set(C.LEGACY_RUNNER_KEYS) & set(pb.global_))
        pol_r = copy.deepcopy(F.SAMPLE_POLICY)
        pol_r["global"]["runner_host"], pol_r["global"]["runner_user"] = "MAY-KHAC", "nguoi-khac"
        fr.write_policy(pol_r)
        pr = C.load_policy(CODE)
        h.check("đổi runner_host/user cũ trong file KHÔNG đổi policy_sha", pr.sha == pb.sha)
        fr.write_policy(F.SAMPLE_POLICY)

        class _Hold:
            def __init__(self, ok: bool, reason: str = "") -> None:
                self.ok, self.reason, self.claim, self.offline = ok, reason, None, False

        seen: list[tuple] = []

        def fake_holds(net: str, code: str, *, fetch: bool = False) -> Any:
            seen.append((net, code, fetch))
            return _Hold(code == CODE, "giữ" if code == CODE else "máy khác giữ")
        h.check("holds_claim hỏi sổ khoá (GG, MÃ) — giữ → True",
                C.holds_claim(CODE, holds=fake_holds) is True and seen[-1] == ("GG", CODE, False))
        h.check("holds_claim fetch=True truyền xuống", C.holds_claim(CODE, fetch=True, holds=fake_holds)
                and seen[-1][2] is True)

        def boom(*a: Any, **k: Any) -> Any:
            raise OSError("không có git")
        h.check("holds_claim lỗi sổ khoá → False (fail-closed)", C.holds_claim(CODE, holds=boom) is False)
        cr = C.claim_hold(CODE, holds=boom)
        h.check("claim_hold lỗi → HoldResult ok=False kèm lý do", cr is not None and not cr.ok and "sổ khoá" in cr.reason)


# ----------------------------------------------------------------------------- 2. control + định danh
def _control(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    with F.fake_root(tmp / "ctl") as fr:
        ctx = C.product_ctx(CODE)
        h.check("product_ctx: tài khoản + app → nền tảng",
                ctx.accounts == [F.FAKE_ACCOUNT] and ctx.app_ids == {F.FAKE_APP: T.Platform.ANDROID,
                                                                    F.FAKE_APP_IOS: T.Platform.IOS})
        h.check("product_ctx: cờ autopilot + hộp thư", ctx.autopilot_enabled and ctx.mailbox_account == F.FAKE_MAILBOX)
        h.check("product_ctx: không GA4, không productPerf → NONE", ctx.quality_level is T.QualityLevel.NONE)
        cy = C.product_ctx(F.FAKE_OTHER_CODE)
        h.check("sản phẩm chưa bật autopilot", cy.autopilot_enabled is False)
        h.check("control_path qua product_info_dir", C.control_path(CODE).resolve() == fr.control_path(CODE).resolve())
        cf = C.load_control(CODE)
        h.check("load_control: 2 ô, 3 camp", len(cf.cells) == 2 and sorted(cf.campaigns) == ["501", "502", "503"])
        h.check("503 chỉ ngân sách + trạng thái",
                cf.campaigns["503"].allowed_levers == [T.Field.DAILY_BUDGET, T.Field.STATUS])
        raw = C.load_control_raw(CODE)
        h.check("ControlFile.sha = control_sha(raw, sha product_core)",
                cf.sha == C.control_sha(raw, core_sha=cf.core_sha) and cf.core_sha and cf.sha != C.control_sha(raw))
        r2 = copy.deepcopy(raw)
        r2["activation"]["control_sha"] = "f" * 64
        r2["_doc"] = "đổi chú thích"
        h.check("control_sha bỏ qua activation + chú thích", C.control_sha(r2, core_sha=cf.core_sha) == cf.sha)
        r2["cells"][0]["plan"][0]["kpi_cpi"] = 11.0
        h.check("control_sha đổi khi KPI đổi", C.control_sha(r2) != cf.sha)

        def errs(mut) -> list[str]:
            r = copy.deepcopy(raw)
            mut(r)
            return C.validate_control(r, ctx)

        h.check("control mẫu hợp lệ", C.validate_control(raw, ctx) == [], str(C.validate_control(raw, ctx)[:3]))
        h.check("camp dùng app của sản phẩm khác bị bắt",
                any("app_id" in e for e in errs(lambda r: r["campaigns"][0].update(app_id=F.FAKE_OTHER_APP))))
        h.check("camp ở tài khoản lạ bị bắt",
                bool(errs(lambda r: r["campaigns"][0].update(customer_id="9990000001"))))
        h.check("camp trỏ ô chưa khai bị bắt", bool(errs(lambda r: r["campaigns"][0].update(cell="M9|android|install"))))
        h.check("đòn bẩy lạ bị bắt", bool(errs(lambda r: r["campaigns"][0].update(allowed_levers=["bid_strategy"]))))
        h.check("handle sai dạng bị bắt", bool(errs(lambda r: r["approver_tiers"].update(T1=["a b"]))))
        h.check("product khác bị bắt", bool(errs(lambda r: r.update(product=F.FAKE_OTHER_CODE))))
        h.check("mode lạ bị bắt", bool(errs(lambda r: r.update(mode="TURBO"))))
        h.check("app iOS gắn ô android bị bắt",
                bool(errs(lambda r: r["campaigns"][0].update(app_id=F.FAKE_APP_IOS))))
        h.check("camp khai trùng bị bắt", bool(errs(lambda r: r["campaigns"].append(dict(r["campaigns"][0])))))
        h.check("activation sha sai dạng bị bắt", bool(errs(lambda r: r["activation"].update(engine_sha="xyz"))))
        h.check("cpi_definition lạ KHÔNG làm hỏng control (ô INVALID)",
                errs(lambda r: r["cells"][0].update(cpi_definition="ga4_first_open")) == [])
        h.check("sản phẩm chưa bật autopilot → control lỗi",
                any("google_uac_autopilot" in e for e in C.validate_control(raw, cy)))
        h.raises("load_control sản phẩm chưa có control → ConfigError", T.ConfigError, C.load_control,
                 F.FAKE_OTHER_CODE)
        r3 = copy.deepcopy(raw)
        r3["cells"][1]["cpi_definition"] = "ga4_first_open"
        fr.write_control(r3)
        cf3 = C.load_control(CODE)
        h.check("cell_invalid_reasons: cpi_definition lạ", bool(C.cell_invalid_reasons(cf3, F.CELL_M2, "2026-11"))
                and C.cell_invalid_reasons(cf3, F.CELL_M1, "2026-11") == [])
        h.check("cell_invalid_reasons: thiếu plan tháng", bool(C.cell_invalid_reasons(cf3, F.CELL_M1, "2026-12")))
        h.check("month_plan đọc KPI", C.month_plan(cf3, F.CELL_M1, "2026-11").kpi_cpi == 10.0)
        h.raises("month_plan thiếu tháng → ConfigError", T.ConfigError, C.month_plan, cf3, F.CELL_M1, "2026-12")
        fr.write_control(raw)

        pb = C.load_policy(CODE)
        fw = C.freeze_windows(cf, pb, date(2026, 11, 1), date(2026, 11, 30))
        h.check("freeze_windows: mốc mùa vụ M2 ± 14 ngày, chỉ chặn tăng",
                any(w.scope == "M2" and w.start == date(2026, 11, 6) and w.end == date(2026, 12, 4)
                    and w.blocks_increase_only for w in fw) and not any(w.scope == "M1" for w in fw), str(fw))
        # hồi quy F3: mốc riêng ngành (kỳ thi) chỉ tính khi control khai trong season_events — không mượn ngành khác
        r5 = copy.deepcopy(raw)
        r5["season_events"] = []
        fr.write_control(r5)
        fw5 = C.freeze_windows(C.load_control(CODE), pb, date(2026, 11, 1), date(2026, 11, 30))
        h.check("freeze_windows: kỳ thi không khai trong season_events → KHÔNG đóng băng",
                not any(w.scope == "M2" for w in fw5), str(fw5))
        fr.write_control(raw)
        # hồi quy ML-11: mốc đã công bố áp cho sản phẩm mà ngày sai dạng → ConfigError (không âm thầm bỏ)
        import json as _json
        cal_p = fr.root / "config" / "seasonal_calendar.json"
        cal_old = cal_p.read_text(encoding="utf-8")
        cal = _json.loads(cal_old)
        cal["markets"]["M2"][0]["ngay_bat_dau"] = "2026-11-2"
        cal_p.write_text(_json.dumps(cal, ensure_ascii=False), encoding="utf-8")
        h.raises("freeze_windows: ngày mốc đọc lỗi → ConfigError", T.ConfigError, C.freeze_windows, cf, pb,
                 date(2026, 11, 1), date(2026, 11, 30))
        cal_p.write_text(cal_old, encoding="utf-8")
        r4 = copy.deepcopy(raw)
        r4["blackouts"] = [{"from": "2026-11-10", "to": "2026-11-12", "why": "bảo trì app", "scope": "ALL"}]
        fr.write_control(r4)
        fw4 = C.freeze_windows(C.load_control(CODE), pb, date(2026, 11, 1), date(2026, 11, 30))
        h.check("blackout của control chặn mọi lệnh",
                any(w.scope == "ALL" and not w.blocks_increase_only for w in fw4))
        fr.write_control(raw)


# ----------------------------------------------------------------------------- 3. khoá runner + kích hoạt
def _activation(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    from uac_autopilot import ledger as L
    with F.fake_root(tmp / "act", control_mode="AUTO") as fr:
        h.check("load_secret_key đọc khoá máy", C.load_secret_key("ledger") == KEY)
        h.raises("tên khoá lạ → ConfigError", T.ConfigError, C.load_secret_key, "mail")
        d = C.load_approvers()
        h.check("load_approvers: 3 handle, có sha", d is not None and sorted(d.approvers) == ["ZzLead1", "ZzLead2",
                                                                                              "ZzOwner"] and bool(d.sha))
        h.check("engine_sha không phụ thuộc gốc giả", C.engine_sha() == _ENGINE_OUTSIDE[0])
        cf, pb = C.load_control(CODE), C.load_policy(CODE)
        comp = C.computed_hashes(cf, pb, d)
        empty = L.load_state(CODE, key=KEY, now=NOW, policy=pb)
        a0 = C.activation_status(cf, pb, d, empty)
        kill0 = C.kill_state(CODE, cf, pb, empty)
        h.check("chưa CONTROL_ACTIVATE → NOT_ACTIVATED → SHADOW",
                a0.status is T.ActivationStatus.NOT_ACTIVATED
                and C.effective_mode(cf, a0, kill0, is_runner=True) is T.Mode.SHADOW)
        h.check("NOT_ACTIVATED không đòi khối activation (mismatched rỗng)", a0.mismatched == [])
        raw = C.load_control_raw(CODE)
        raw.pop("activation", None)            # D5: khối activation không còn bắt buộc
        fr.write_control(raw)
        cf = C.load_control(CODE)
        h.check("control KHÔNG có khối activation vẫn hợp lệ, cùng control_sha", cf.sha == comp["control_sha"])
        L.append(CODE, {"event": "CONTROL_ACTIVATE", "run_id": "r", "actor": "human:ZzOwner",
                        "approval": {"verb": "KICHHOAT", "by": "ZzOwner", "header_sha256": "h" * 64}, **comp},
                 key=KEY, now=NOW)
        led = L.load_state(CODE, key=KEY, now=NOW, policy=pb)
        act = C.activation_status(cf, pb, d, led)
        h.check("mã khoá khớp dòng CONTROL_ACTIVATE (không khối activation) → ACTIVE",
                act.status is T.ActivationStatus.ACTIVE and act.activated_by == "ZzOwner", str(act.mismatched))
        h.check("LOCK_KEYS = control_sha + approvers_sha", tuple(C.LOCK_KEYS) == ("control_sha", "approvers_sha"))
        raw_d = copy.deepcopy(raw)
        raw_d["activation"] = {"control_sha": "f" * 64, "policy_sha": "", "engine_sha": "", "approvers_sha": ""}
        fr.write_control(raw_d)
        h.check("khối activation khai SAI vẫn không đổi trạng thái (chỉ để hiển thị)",
                C.activation_status(C.load_control(CODE), pb, d, led).status is T.ActivationStatus.ACTIVE)
        fr.write_control(raw)
        h.check("ACTIVE + giữ khoá sản phẩm → AUTO", C.effective_mode(cf, act, kill0, is_runner=True) is T.Mode.AUTO)
        h.check("ACTIVE nhưng không giữ khoá sản phẩm → SHADOW",
                C.effective_mode(cf, act, kill0, is_runner=False) is T.Mode.SHADOW)
        h.check("camp không khai → OFF", C.effective_mode(cf, act, kill0, is_runner=True, campaign_id="509") is T.Mode.OFF)

        # đổi control
        raw2 = copy.deepcopy(raw)
        raw2["cells"][0]["plan"][0]["kpi_cpi"] = 12.0
        fr.write_control(raw2)
        a1 = C.activation_status(C.load_control(CODE), pb, d, led)
        h.check("đổi control → HASH_MISMATCH (control_sha) → SHADOW",
                a1.status is T.ActivationStatus.HASH_MISMATCH and a1.mismatched == ["control_sha"]
                and C.effective_mode(C.load_control(CODE), a1, kill0, is_runner=True) is T.Mode.SHADOW)
        fr.write_control(raw)
        # đổi policy
        pol = copy.deepcopy(F.SAMPLE_POLICY)
        pol[CODE] = {"auto_caps": {"budget_up_pct": 10}}
        fr.write_policy(pol)
        a2 = C.activation_status(cf, C.load_policy(CODE), d, led)
        h.check("D5: đổi policy → VẪN ACTIVE (policy_sha là mã kiểm toán) + drift policy_sha",
                a2.status is T.ActivationStatus.ACTIVE and a2.mismatched == []
                and set(C.activation_drift(a2)) == {"policy_sha"}, f"{a2.status} {a2.mismatched}")
        h.check("D5: đổi policy vẫn AUTO", C.effective_mode(cf, a2, kill0, is_runner=True) is T.Mode.AUTO)
        fr.write_policy(F.SAMPLE_POLICY)
        h.check("không đổi gì → không drift", C.activation_drift(act) == {})
        # đổi danh bạ người duyệt: chỉ EMAIL (địa chỉ) → không lệch; đổi QUYỀN (bậc / sản phẩm) → lệch
        d2 = copy.deepcopy(d)
        d2.sha = "0" * 64
        for e in d2.approvers.values():
            e.emails = [x.replace("@", ".moi@") for x in e.emails]
        a3 = C.activation_status(cf, pb, d2, led)
        h.check("D5: đổi email trong danh bạ → KHÔNG lệch (approvers_lock không gồm email)",
                a3.status is T.ActivationStatus.ACTIVE and a3.mismatched == [], str(a3.mismatched))
        d3 = copy.deepcopy(d)
        d3.approvers["ZzLead1"].max_tier = T.ActionClass.T2 if d3.approvers["ZzLead1"].max_tier is not \
            T.ActionClass.T2 else T.ActionClass.T1
        a3c = C.activation_status(cf, pb, d3, led)
        h.check("đổi BẬC người duyệt trong danh bạ → HASH_MISMATCH (approvers_sha)",
                a3c.mismatched == ["approvers_sha"], str(a3c.mismatched))
        h.check("approvers_sha đổi theo super_approvers",
                C.approvers_sha(cf, d, super_approvers=["ZzOwner"]) != C.approvers_sha(cf, d, super_approvers=[]))
        h.check("approvers_sha không phụ thuộc danh tính máy (cùng người + quyền → cùng mã)",
                C.approvers_sha(cf, d) == C.approvers_sha(copy.deepcopy(cf), copy.deepcopy(d2)))
        cf_t = copy.deepcopy(cf)
        cf_t.approver_tiers["T3"] = ["ZzLead2"]
        a3b = C.activation_status(cf_t, pb, d, led)
        h.check("đổi tier người duyệt trong control → lệch", "approvers_sha" in a3b.mismatched)
        # đổi engine: mã kích hoạt ghi engine cũ → D5: vẫn ACTIVE (code mới áp ngay), chỉ drift để ghi ENGINE_UPDATE
        stale = copy.deepcopy(led)
        stale.activation["engine_sha"] = "1" * 64
        a4 = C.activation_status(cf, pb, d, stale)
        h.check("D5: đổi mã engine → VẪN ACTIVE + AUTO (pull code mới không rơi SHADOW)",
                a4.status is T.ActivationStatus.ACTIVE and "engine_sha" not in a4.mismatched
                and C.effective_mode(cf, a4, kill0, is_runner=True) is T.Mode.AUTO)
        h.check("D5: drift engine_sha = (lúc kích hoạt, nay)",
                C.activation_drift(a4).get("engine_sha") == ("1" * 64, comp["engine_sha"]))
        stale_c = copy.deepcopy(led)
        stale_c.activation["control_sha"] = "2" * 64
        a4c = C.activation_status(cf, pb, d, stale_c)
        h.check("dòng kích hoạt ghi control khác → HASH_MISMATCH (control_sha) → SHADOW",
                a4c.mismatched == ["control_sha"]
                and C.effective_mode(cf, a4c, kill0, is_runner=True) is T.Mode.SHADOW)
        f1 = tmp / "eng_a.py"
        f1.write_text("x = 1\n", encoding="utf-8")
        s1 = C.engine_sha([f1])
        f1.write_bytes(b"x = 2\n")
        s2 = C.engine_sha([f1])
        h.check("engine_sha đổi khi nội dung mã đổi", s1 != s2)
        f1.write_bytes(b"x = 2\r\n")
        h.check("engine_sha không đổi theo CRLF/LF", C.engine_sha([f1]) == s2)
        a5 = C.activation_status(cf, pb, None, led)
        h.check("không có approvers.json trên máy → UNVERIFIABLE",
                a5.status is T.ActivationStatus.UNVERIFIABLE)
        broken = copy.deepcopy(led)
        broken.chain_ok = False
        h.check("chuỗi sổ hỏng → UNVERIFIABLE",
                C.activation_status(cf, pb, d, broken).status is T.ActivationStatus.UNVERIFIABLE)

        # kill
        pk = copy.deepcopy(pb)
        pk.global_["kill_switch"] = True
        k1 = C.kill_state(CODE, cf, pk, led)
        h.check("global.kill_switch → OFF", k1.active and k1.source == "global"
                and C.effective_mode(cf, act, k1, is_runner=True) is T.Mode.OFF)
        pk.global_["kill_switch"] = "yes"
        h.check("kill_switch đọc lỗi → dừng", C.kill_state(CODE, cf, pk, led).active)
        cf_off = copy.deepcopy(cf)
        cf_off.mode = T.Mode.OFF
        h.check("control mode OFF → kill", C.kill_state(CODE, cf_off, pb, led).source == "control_off")
        kl = C.kill_state(CODE, cf, pb, led, labels={"502": ["foo", "claude-hold"]})
        h.check("nhãn claude-hold → OFF đúng camp đó",
                kl.active and C.effective_mode(cf, act, kl, is_runner=True, campaign_id="502") is T.Mode.OFF
                and C.effective_mode(cf, act, kl, is_runner=True, campaign_id="501") is T.Mode.AUTO)
        L.append(CODE, {"event": "KILL", "run_id": "r", "actor": "human:ZzLead1", "note": "DUNG qua email",
                        "detail": {"scope": CODE, "source": "email"}}, key=KEY, now=NOW + timedelta(minutes=5))
        led2 = L.load_state(CODE, key=KEY, now=NOW, policy=pb)
        k2 = C.kill_state(CODE, cf, pb, led2)
        h.check("KILL trong sổ → OFF", k2.active and k2.source == "email"
                and C.effective_mode(cf, act, k2, is_runner=True) is T.Mode.OFF)
        cf_m = copy.deepcopy(cf)
        cf_m.campaigns["502"].mode = T.Mode.APPROVE
        h.check("mode hiệu lực = min(control, camp)",
                C.effective_mode(cf_m, act, kill0, is_runner=True, campaign_id="502") is T.Mode.APPROVE)

    with F.fake_root(tmp / "act_nr", with_secrets=False):
        h.check("máy chưa cài: approvers = None", C.load_approvers() is None)
        h.raises("máy chưa cài: thiếu khoá → ConfigError", T.ConfigError, C.load_secret_key, "ledger")
        k = C.load_secret_key("permit", create=True)
        h.check("create=True sinh khoá 32 byte rồi đọc lại được", len(k) == 32 and C.load_secret_key("permit") == k)


_ENGINE_OUTSIDE: list[str] = []


# ----------------------------------------------------------------------------- 4. sổ: chuỗi, giả mạo, đồng thời
def _ledger_chain(h: Harness, tmp: Path) -> None:
    from uac_autopilot import ledger as L
    with F.fake_root(tmp / "led"):
        h.check("sổ rỗng → state rỗng, chuỗi ok", L.load_state(CODE, key=KEY, now=NOW).chain_ok)
        l1 = L.append(CODE, {"event": "RUN_START", "run_id": "r1"}, key=KEY, now=NOW)
        h.check("dòng đầu: seq 1, prev = GENESIS", l1["seq"] == 1 and l1["prev_hash"] == T.GENESIS_HASH
                and l1["product"] == CODE)
        h.check("file tháng theo UTC", L.ledger_file(CODE, "2026-11").exists())
        h.raises("khoá lạ → LedgerError", T.LedgerError, L.append, CODE, {"event": "ALERT", "foo": 1}, key=KEY, now=NOW)
        h.raises("tự gán seq → LedgerError", T.LedgerError, L.append, CODE, {"event": "ALERT", "seq": 9}, key=KEY,
                 now=NOW)
        h.raises("sự kiện lạ → LedgerError", T.LedgerError, L.append, CODE, {"event": "BOOM"}, key=KEY, now=NOW)
        h.raises("dòng của sản phẩm khác → LedgerError", T.LedgerError, L.append, F.FAKE_OTHER_CODE,
                 {"event": "ALERT", "product": CODE}, key=KEY, now=NOW)
        h.raises("action_id của sản phẩm khác → LedgerError", T.LedgerError, L.append, F.FAKE_OTHER_CODE,
                 {"event": "ALERT", "action_id": "GA-ZZ-20261106-01"}, key=KEY, now=NOW)
        h.raises("địa chỉ email trong sổ → LedgerError", T.LedgerError, L.append, CODE,
                 {"event": "ALERT", "note": f"từ {F.FAKE_HUMAN}"}, key=KEY, now=NOW)
        h.raises("now không có múi giờ → LedgerError", T.LedgerError, L.append, CODE, {"event": "ALERT"}, key=KEY,
                 now=datetime(2026, 11, 6, 3, 0))
        h.raises("không có khoá → LedgerError", T.LedgerError, L.append, CODE, {"event": "ALERT"}, key=b"", now=NOW)
        L.append_many(CODE, [{"event": "ALERT", "note": f"n{i}"} for i in range(3)], key=KEY, now=NOW)
        # tháng sau + đồng hồ lùi
        L.append(CODE, {"event": "ALERT", "note": "tháng 12"}, key=KEY, now=datetime(2026, 12, 1, 1, tzinfo=UTC))
        L.append(CODE, {"event": "ALERT", "note": "đồng hồ lùi"}, key=KEY, now=NOW)
        lines = L.read(CODE)
        ok, bad, why = L.verify_chain(lines, KEY)
        h.check("chuỗi nối xuyên tháng hợp lệ", ok and [x["seq"] for x in lines] == list(range(1, 7)), why)
        h.check("đồng hồ lùi vẫn ghi vào file tháng mới nhất", len(L.read(CODE, months=["2026-12"])) == 2)
        h.check("sai khoá → hỏng từ seq 1", L.verify_chain(lines, b"k" * 32)[:2] == (False, 1))

        # giả mạo: sửa một dòng, tính lại băm KHÔNG có khoá (sha256 thường) và nối lại cả chuỗi phía sau
        path = L.ledger_file(CODE, "2026-11")
        orig = path.read_text(encoding="utf-8")
        rows = [json.loads(x) for x in orig.splitlines() if x.strip()]
        rows[1]["note"] = "đã sửa"
        prev = rows[0]["hash"]
        for r in rows[1:]:
            r["prev_hash"] = prev
            body = {k: v for k, v in r.items() if k != "hash"}
            r["hash"] = T.sha256_hex(prev + T.canonical_json(body))
            prev = r["hash"]
        path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        ok2, bad2, _ = L.verify_chain(L.read(CODE), KEY)
        h.check("sửa 1 dòng + tính lại băm không khoá → bắt được đúng seq", not ok2 and bad2 == 2, str(bad2))
        st = L.load_state(CODE, key=KEY, now=NOW)
        h.check("chuỗi hỏng → chain_ok False + KILL", not st.chain_ok and st.kill.active and st.kill.source == "ledger")
        # xoá một dòng
        path.write_text("".join(x + "\n" for i, x in enumerate(orig.splitlines()) if i != 2), encoding="utf-8")
        h.check("xoá 1 dòng → bắt được", not L.verify_chain(L.read(CODE), KEY)[0])
        # sửa dòng cuối → không cho ghi thêm
        path.write_text(orig, encoding="utf-8")
        p12 = L.ledger_file(CODE, "2026-12")
        o12 = p12.read_text(encoding="utf-8")
        p12.write_text(o12.replace("đồng hồ lùi", "giả"), encoding="utf-8")
        h.raises("dòng cuối bị sửa → append từ chối", T.LedgerError, L.append, CODE, {"event": "ALERT"}, key=KEY,
                 now=NOW)
        p12.write_text(o12, encoding="utf-8")
        p12.write_text(o12 + "{không phải json\n", encoding="utf-8")
        st2 = L.load_state(CODE, key=KEY, now=NOW)
        h.check("dòng không đọc được → KILL", not st2.chain_ok and st2.kill.active)
        p12.write_text(o12, encoding="utf-8")
        h.check("khôi phục → chuỗi lại hợp lệ", L.verify_chain(L.read(CODE), KEY)[0])

        # run_lock
        def nested() -> None:
            with L.run_lock(CODE):
                with L.run_lock(CODE):
                    pass
        h.raises("run_lock đang giữ → LedgerError (G03)", T.LedgerError, nested)
        with L.run_lock(CODE):
            pass
        h.check("run_lock nhả rồi lấy lại được", True)

        # ghi đồng thời: 4 luồng × 10 dòng
        errs: list[str] = []

        def worker(i: int) -> None:
            try:
                for j in range(10):
                    L.append(CODE, {"event": "ALERT", "note": f"t{i}-{j}"}, key=KEY, now=NOW)
            except Exception as e:  # noqa: BLE001
                errs.append(repr(e))
        before = len(L.read(CODE))
        ths = [threading.Thread(target=worker, args=(i,)) for i in range(4)]
        for t in ths:
            t.start()
        for t in ths:
            t.join()
        lines = L.read(CODE)
        h.check("4 luồng × 10 dòng: đủ 40 dòng, chuỗi hợp lệ",
                not errs and len(lines) == before + 40 and L.verify_chain(lines, KEY)[0], str(errs[:2]))

        # ghi đồng thời giữa các TIẾN TRÌNH
        script = tmp / "child_append.py"
        script.write_text(
            "import sys\n"
            "from datetime import datetime, timezone\n"
            "from uac_autopilot import ledger\n"
            "key = bytes.fromhex(sys.argv[1])\n"
            "for j in range(int(sys.argv[2])):\n"
            "    ledger.append(sys.argv[3], {'event': 'ALERT', 'note': 'p%d' % j}, key=key,\n"
            "                  now=datetime.now(timezone.utc))\n", encoding="utf-8")
        env = dict(os.environ)
        env["PYTHONPATH"] = str(_SCRIPTS) + os.pathsep + env.get("PYTHONPATH", "")
        env["PYTHONIOENCODING"] = "utf-8"
        before = len(L.read(CODE))
        procs = [subprocess.Popen([sys.executable, str(script), KEY.hex(), "8", CODE], env=env, cwd=str(tmp),
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE) for _ in range(3)]
        outs = [p.communicate(timeout=50) for p in procs]
        rcs = [p.returncode for p in procs]
        lines = L.read(CODE)
        h.check("3 tiến trình × 8 dòng: đủ 24 dòng, chuỗi hợp lệ",
                rcs == [0, 0, 0] and len(lines) == before + 24 and L.verify_chain(lines, KEY)[0],
                f"rc={rcs} {outs[0][1][-300:]!r}")


# ----------------------------------------------------------------------------- 5. derive_state tất định
def _derive(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    from uac_autopilot import ledger as L
    with F.fake_root(tmp / "drv"):
        pb = C.load_policy(CODE)
        t = lambda m: NOW + timedelta(minutes=m)  # noqa: E731
        a1 = _action("GA-ZZ-20261106-01", "501", "target_cpa", 10.0, 9.5, "AUTO", "PENDING_VETO")
        a2 = _action("GA-ZZ-20261106-02", "502", "daily_budget", 250.0, 300.0, "T1", "PENDING_APPROVAL",
                     rule="R4_SCALE_BUDGET")
        a3 = _action("GA-ZZ-20261106-03", "503", "daily_budget", 400.0, 320.0, "AUTO", "APPROVED", rule="R3_REPAIR_BUDGET")
        app = {"verb": "DUYET", "by": "ZzLead1", "header_sha256": "1" * 64, "message_id_sha256": "2" * 64,
               "token_sha256": "3" * 64}
        L.append(CODE, _ent(T.LedgerEvent.PROPOSED, a1), key=KEY, now=t(0))
        L.append(CODE, _ent(T.LedgerEvent.PROPOSED, a2), key=KEY, now=t(0))
        L.append(CODE, _ent(T.LedgerEvent.PROPOSED, a3), key=KEY, now=t(0))
        L.append(CODE, _ent(T.LedgerEvent.APPROVED, a1, actor="system"), key=KEY, now=t(120))
        L.append(CODE, _ent(T.LedgerEvent.INTENT, a1), key=KEY, now=t(121))
        L.append(CODE, _ent(T.LedgerEvent.EXECUTED, a1, readback={"ok": True, "value": 9.5},
                            google={"outcome": "APPLIED", "exit_code": 0, "request_ids": ["x"]}), key=KEY, now=t(122))
        L.append(CODE, _ent(T.LedgerEvent.REJECTED, a2, approval={**app, "verb": "TUCHOI"}, note="chưa cần"),
                 key=KEY, now=t(130))
        L.append(CODE, _ent(T.LedgerEvent.INTENT, a3), key=KEY, now=t(131))
        L.append(CODE, _ent(T.LedgerEvent.UNKNOWN, a3), key=KEY, now=t(132))
        L.append(CODE, {"event": "RESUME", "run_id": "r", "actor": "human:ZzLead2",
                        "approval": {"verb": "TIEPTUC", "by": "ZzLead2", "token_sha256": "4" * 64}}, key=KEY, now=t(140))
        L.append(CODE, {"event": "HUMAN_EDIT", "run_id": "r", "actor": "system", "campaign_id": "502",
                        "field": "target_cpa", "before": 9.0, "after": 14.0,
                        "detail": {"lever": "target_cpa", "client_type": "GOOGLE_ADS_WEB_CLIENT", "user_hash": "u" * 64,
                                   "outside_policy_band": True}}, key=KEY, now=t(150))
        L.append(CODE, {"event": "HUMAN_EDIT", "run_id": "r", "actor": "system", "campaign_id": "501",
                        "detail": {"lever": "asset", "client_type": "GOOGLE_ADS_WEB_CLIENT", "user_hash": "u" * 64}},
                 key=KEY, now=t(151))
        L.append(CODE, {"event": "MEMORY_UPDATE", "run_id": "r", "actor": "system", "campaign_id": "501",
                        "detail": {"set": {"floor_memory": 8.0}, "append": {"eps_samples": [1.5]},
                                   "rule_hit": {"rule": "R6_PRESSURE", "keep": True}}}, key=KEY, now=t(152))
        # hoàn a1: con chạy xong → ROLLED_BACK trên cha
        c1 = _action("GA-ZZ-20261106-04", "501", "target_cpa", 9.5, 10.0, "AUTO", "APPROVED", rule="WATCH_ROLLBACK",
                     parent=a1.action_id)
        L.append(CODE, _ent(T.LedgerEvent.PROPOSED, c1), key=KEY, now=t(160))
        L.append(CODE, _ent(T.LedgerEvent.EXECUTED, c1, readback={"ok": True, "value": 10.0}), key=KEY, now=t(161))
        L.append(CODE, _ent(T.LedgerEvent.ROLLED_BACK, a1, detail={"by": c1.action_id}), key=KEY, now=t(162))
        L.append(CODE, {"event": "RUN_DONE", "run_id": "r", "actor": "system",
                        "detail": {"day": "2026-11-06", "slot": "MAIN", "regimes": {F.CELL_M1: "CPI_DOWN"}}},
                 key=KEY, now=t(170))
        L.append(CODE, _ent(T.LedgerEvent.WATCH_RESULT, a1, detail={"verdict": "KEEP", "eval_day": 3}), key=KEY,
                 now=t(171))

        # W1: lượt khác (ảnh chụp sổ cũ) ghi PROPOSED trùng mã đã có → sổ từ chối, không ghi dòng nào
        n_before = len(L.read(CODE))
        dup = _action("GA-ZZ-20261106-04", "509", "daily_budget", 100.0, 80.0, "AUTO", "APPROVED",
                      rule="R2_QUALITY_ROLLBACK")
        try:
            L.append_many(CODE, [_ent(T.LedgerEvent.PROPOSED, dup), _ent(T.LedgerEvent.CLASSIFIED, dup)], key=KEY,
                          now=t(172))
            h.check("W1 sổ từ chối PROPOSED trùng mã action", False)
        except L.ActionIdTaken as exc:
            h.check("W1 sổ từ chối PROPOSED trùng mã action (không ghi dòng nào)",
                    exc.ids == ["GA-ZZ-20261106-04"] and len(L.read(CODE)) == n_before, str(exc))
        dup2 = _action("GA-ZZ-20261106-09", "509", "daily_budget", 100.0, 80.0, "AUTO", "APPROVED",
                       rule="R2_QUALITY_ROLLBACK")
        try:
            L.append_many(CODE, [_ent(T.LedgerEvent.PROPOSED, dup2)] * 2, key=KEY, now=t(172))
            h.check("W1 sổ từ chối hai PROPOSED cùng mã trong một lượt ghi", False)
        except L.ActionIdTaken:
            h.check("W1 sổ từ chối hai PROPOSED cùng mã trong một lượt ghi", len(L.read(CODE)) == n_before)

        lines = L.read(CODE)
        s1 = L.derive_state(CODE, lines, now=t(200), policy=pb)
        s2 = L.load_state(CODE, key=KEY, now=t(200), policy=pb)
        h.check("replay tất định (derive 2 lần cùng kết quả)", T.canonical_json(s1) == T.canonical_json(s2)
                and T.canonical_json(L.derive_state(CODE, lines, now=t(200), policy=pb)) == T.canonical_json(s1))
        A = s1.actions
        h.check("state cuối từng action",
                A[a1.action_id].state is T.ActionState.ROLLED_BACK and A[a2.action_id].state is T.ActionState.REJECTED
                and A[a3.action_id].state is T.ActionState.UNKNOWN and A[c1.action_id].state is T.ActionState.EXECUTED,
                str({k: v.state.value for k, v in A.items()}))
        h.check("action dựng lại đủ proposal", A[a1.action_id].proposal.rule_id is T.RuleId.R6_PRESSURE
                and A[a1.action_id].proposal.expectation.metric == "CPI7"
                and A[a1.action_id].proposal.diag_codes == [T.DiagCode.D02]
                and A[a2.action_id].classification.action_class is T.ActionClass.T1)
        h.check("rolled_back_by + executed_after", A[a1.action_id].rolled_back_by == c1.action_id
                and A[a1.action_id].executed_after == 9.5)
        h.check("bản ghi duyệt (handle, không email)",
                [x.by_handle for x in A[a2.action_id].approvals] == ["ZzLead1"]
                and A[a2.action_id].approvals[0].verb is T.ApprovalVerb.TUCHOI)
        h.check("mã đã dùng", s1.used_tokens == {"3" * 64, "4" * 64})
        h.check("hoạt động người duyệt cuối", s1.last_approver_activity == t(140).isoformat(),
                str(s1.last_approver_activity))
        h.check("TUCHOI → chặn đề xuất lại 7 ngày",
                s1.suppressed_until.get("502|R4_SCALE_BUDGET|UP") == (t(130) + timedelta(days=7)).isoformat())
        h.check("UNKNOWN tự KILL rồi RESUME xoá", not s1.kill.active)
        h.check("người sửa tCPA → đóng băng 14 ngày đòn đó, 3 ngày đòn kia + HUMAN_OWNED",
                s1.lever_frozen_until.get("502|target_cpa") == (t(150) + timedelta(days=14)).isoformat()
                and s1.lever_frozen_until.get("502|daily_budget") == (t(150) + timedelta(days=3)).isoformat()
                and "502|target_cpa" in s1.human_owned)
        h.check("người sửa asset → khoá tCPA 3 ngày",
                s1.lever_frozen_until.get("501|target_cpa") == (t(151) + timedelta(days=3)).isoformat())
        h.check("bộ nhớ camp", s1.memory["501"].floor_memory == 8.0 and s1.memory["501"].eps_samples == [1.5]
                and s1.memory["501"].rule_hits == {"R6_PRESSURE": {"n": 1, "keep": 1}})
        h.check("giá trị bị HOÀN được nhớ 28 ngày",
                s1.memory["501"].reverted_values == [{"field": "target_cpa", "value": 9.5,
                                                       "until": (t(162) + timedelta(days=28)).isoformat()}])
        h.check("RUN_DONE + regime", "2026-11-06/MAIN" in s1.run_done and s1.regimes[F.CELL_M1] is T.CellRegime.CPI_DOWN)
        h.check("WATCH_RESULT gắn vào action", A[a1.action_id].watch and A[a1.action_id].watch[-1]["verdict"] == "KEEP")
        bot = [c for c in s1.changes if c.actor_kind == "bot"]
        h.check("ChangeRecord: 2 lần bot ghi (1 là hoàn) + 1 lần người",
                len(bot) == 2 and bot[1].is_rollback and any(c.actor_kind == "human" for c in s1.changes))
        # trạng thái chưa RESUME: KILL còn
        s_mid = L.derive_state(CODE, [x for x in lines if x["seq"] <= 9], now=t(200), policy=pb)
        h.check("UNKNOWN chưa đối soát → KILL", s_mid.kill.active and s_mid.kill.by == "auto")
        h.check("policy=None vẫn dựng được (không mốc cần policy)",
                L.derive_state(CODE, lines, now=t(200)).suppressed_until == {})

        # truy vấn trên state
        h.check("pending_actions: chỉ còn action UNKNOWN chờ đối soát",
                [a.action_id for a in L.pending_actions(s1)] == [a3.action_id])
        since = NOW - timedelta(days=28)
        h.check("cumulative_ratio bot tCPA 10→9,5→10 = 1,0",
                abs(L.cumulative_ratio(s1, "501", "target_cpa", since=since) - 1.0) < 1e-9)
        h.check("direction_reversals = 1", L.direction_reversals(s1, "501", "target_cpa", since=since) == 1)
        h.check("count_changes = 2", L.count_changes(s1, "501", "target_cpa", since=since) == 2)
        cu = L.cooldown_until(s1, "501", "target_cpa", pb)
        h.check("cooldown sau hoàn = 14 ngày", cu == t(161) + timedelta(days=14), str(cu))
        h.check("changes_on_day theo múi giờ tài khoản",
                L.changes_on_day(s1, date(2026, 11, 6), tz=F.FAKE_TZ) == {"501": 2})
        h.check("last_value", L.last_value(s1, "501", "target_cpa") == 10.0)

        # next_action_id
        h.check("next_action_id tiếp số trong ngày", L.next_action_id(CODE, date(2026, 11, 6), s1) == "GA-ZZ-20261106-05")
        h.check("next_action_id + taken", L.next_action_id(CODE, date(2026, 11, 6), s1,
                                                           taken=["GA-ZZ-20261106-05"]) == "GA-ZZ-20261106-06")
        h.check("next_action_id ngày mới = 01", L.next_action_id(CODE, date(2026, 11, 7), s1) == "GA-ZZ-20261107-01")
        big = T.LedgerState(product=CODE, actions={f"GA-ZZ-20261106-{n:02d}": None for n in (99,)})  # type: ignore[dict-item]
        h.check("sau 99 → 3 chữ số", L.next_action_id(CODE, date(2026, 11, 6), big) == "GA-ZZ-20261106-100")

        # action_entry
        e = _ent(T.LedgerEvent.EXECUTED, a3)
        h.check("action_entry: state sau sự kiện = EXECUTED dù action.state cũ", e["state"] == "EXECUTED")
        h.raises("action_entry khoá lạ → LedgerError", T.LedgerError, _ent, T.LedgerEvent.NOTIFIED, a3, foo=1)
        h.check("action_entry gộp detail", _ent(T.LedgerEvent.NOTIFIED, a3, detail={"msg": "x"})["detail"]["msg"] == "x"
                and "proposal" in _ent(T.LedgerEvent.NOTIFIED, a3, detail={"msg": "x"})["detail"])

        # luật tự tắt sau 2 lần người sửa ngược
        for k in range(2):
            ak = _action(f"GA-ZZ-20261106-{10 + k}", "502", "daily_budget", 300.0, 330.0, "AUTO", "APPROVED",
                         rule="R4_SCALE_BUDGET")
            L.append(CODE, _ent(T.LedgerEvent.PROPOSED, ak), key=KEY, now=t(300 + k))
            L.append(CODE, _ent(T.LedgerEvent.EXECUTED, ak), key=KEY, now=t(310 + k))
            L.append(CODE, _ent(T.LedgerEvent.REVERTED_BY_HUMAN, ak), key=KEY, now=t(320 + k))
        s3 = L.load_state(CODE, key=KEY, now=t(400), policy=pb)
        h.check("2 lần người sửa ngược trong 30 ngày → tắt luật",
                s3.rule_disabled_until.get("502|R4_SCALE_BUDGET") == (t(321) + timedelta(days=30)).isoformat())

        # bản xuất làm sạch
        p = L.export_sanitized(CODE, "2026-11", key=KEY)
        rows = [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines()]
        txt = p.read_text(encoding="utf-8")
        h.check("export: đúng chỗ KB actions", p.parent.name == T.AUDIT_AREA and p.parent.parent.name == "actions"
                and p.name == f"{CODE}_uac-autopilot-ledger_2026-11.jsonl")
        h.check("export: chỉ dòng gắn action / WATCH_RESULT", rows and all(r.get("action_id") for r in rows)
                and not any(r["event"] in ("RUN_DONE", "KILL", "HUMAN_EDIT") for r in rows))
        h.check("export: bỏ header/mã/message id", "header_sha256" not in txt and "token_sha256" not in txt
                and "message_id_sha256" not in txt and any(r.get("approval", {}).get("by") == "ZzLead1" for r in rows))


# ----------------------------------------------------------------------------- 6. bộ đếm cấp tài khoản
def _accounts(h: Harness, tmp: Path) -> None:
    from uac_autopilot import account_state as S
    from uac_autopilot import config as C
    with F.fake_root(tmp / "acc"):
        pb = C.load_policy(CODE)
        h.check("bộ đếm ở Portfolio/Audited/uac-autopilot/accounts",
                S.state_dir().parts[-3:] == ("Audited", T.AUDIT_AREA, "accounts")
                and S.state_dir().parts[-4] == "Portfolio")
        day = date(2026, 11, 6)
        for i in range(1, 11):
            S.record_change(F.FAKE_ACCOUNT, CODE, f"GA-ZZ-20261106-{i:02d}", NOW + timedelta(minutes=i), key=AKEY)
        S.record_change(F.FAKE_ACCOUNT, F.FAKE_OTHER_CODE, "GA-YY-20261106-01", NOW, key=AKEY)
        S.record_change(F.FAKE_ACCOUNT, CODE, "GA-ZZ-20261106-03", NOW, key=AKEY)          # trùng → không đếm
        c = S.counts_on([F.FAKE_ACCOUNT, F.FAKE_ACCOUNT_OTHER], day, tz=F.FAKE_TZ, key=AKEY)
        h.check("đếm theo tài khoản gộp mọi sản phẩm, idempotent", c == {F.FAKE_ACCOUNT: 11, F.FAKE_ACCOUNT_OTHER: 0},
                str(c))
        h.check("vượt trần 10/tài khoản/ngày nhìn thấy được", c[F.FAKE_ACCOUNT] > pb.get("caps.per_account_day"))
        S.record_change(F.FAKE_ACCOUNT, CODE, "GA-ZZ-20261107-01", datetime(2026, 11, 6, 17, 30, tzinfo=UTC), key=AKEY)
        h.check("ranh giới ngày theo múi giờ tài khoản",
                S.counts_on([F.FAKE_ACCOUNT], date(2026, 11, 7), tz=F.FAKE_TZ)[F.FAKE_ACCOUNT] == 1)
        h.raises("action_id không thuộc sản phẩm → LedgerError", T.LedgerError, S.record_change, F.FAKE_ACCOUNT,
                 F.FAKE_OTHER_CODE, "GA-ZZ-20261106-99", NOW, key=AKEY)
        h.raises("customer_id sai dạng → LedgerError", T.LedgerError, S.record_change, "123", CODE,
                 "GA-ZZ-20261106-98", NOW, key=AKEY)
        # quota API
        h.check("quota đầu ngày = ngân sách", S.api_ops_left(day, pb) == 500)
        h.check("giữ 400 lượt thường được", S.reserve_api_ops(400, day=day, purpose="normal", policy=pb, key=AKEY))
        h.check("thêm 1 lượt thường KHÔNG ăn vào phần an toàn",
                not S.reserve_api_ops(1, day=day, purpose="normal", policy=pb, key=AKEY))
        h.check("phần an toàn dùng được cho phanh/hoàn",
                S.reserve_api_ops(100, day=day, purpose="safety", policy=pb, key=AKEY))
        h.check("hết sạch → từ chối cả an toàn", not S.reserve_api_ops(1, day=day, purpose="safety", policy=pb, key=AKEY)
                and S.api_ops_left(day, pb, key=AKEY) == 0)
        h.check("ngày khác quota riêng", S.api_ops_left(date(2026, 11, 7), pb) == 500)
        ok, _, why = S.verify(AKEY)
        h.check("chuỗi bộ đếm hợp lệ", ok, why)
        # giả mạo bộ đếm
        f = sorted(S.state_dir().glob("*.jsonl"))[0]
        orig = f.read_text(encoding="utf-8")
        f.write_text(orig.replace('"n": 400', '"n": 4'), encoding="utf-8")
        h.raises("bộ đếm bị sửa → đọc có khoá từ chối", T.LedgerError, S.counts_on, [F.FAKE_ACCOUNT], day,
                 tz=F.FAKE_TZ, key=AKEY)
        h.raises("bộ đếm bị sửa → không giữ quota được", T.LedgerError, S.reserve_api_ops, 1, day=date(2026, 11, 8),
                 purpose="safety", policy=pb, key=AKEY)
        f.write_text(orig, encoding="utf-8")


# ----------------------------------------------------------------------------- 7. SPEC v3 (gói U2)
def _policy_v3(h: Harness, tmp: Path) -> None:
    """Khoá mới scale_v3 / scale_v3_down / structure / testing: có trong _default (mẫu + file thật), mỗi khoá có chiều
    siết; siết → nhận, nới → từ chối; khối testing theo chiều của lõi."""
    from autopilot_core import testing as TS
    from uac_autopilot import config as C
    d = F.SAMPLE_POLICY["_default"]
    h.check("v3: _default có scale_v3, scale_v3_down, structure, testing (bắt buộc)",
            all(s in d and s in C.REQUIRED_SECTIONS for s in ("scale_v3", "scale_v3_down", "structure", "testing")))
    h.check("v3: khối testing của engine = mặc định lõi (§D.10)", d["testing"] == TS.DEFAULTS)
    h.check("v3: scale_v3 đủ khoá budget_ladder đọc (cổng thiếu khoá → KeyError ở lõi)",
            {"hit_ratio", "hit_days_min_post_change", "ladder_gap_days", "eval_window_days", "response_block_days",
             "propose_cpi7_hi80_max_x_kpi", "trim_to_x_spend", "min_step_pct"} <= set(d["scale_v3"]))
    pol = copy.deepcopy(F.SAMPLE_POLICY)
    del pol["_default"]["structure"]
    h.check("v3: thiếu khối structure → policy lỗi", any("structure" in e for e in C.validate_policy(pol)))

    def with_block(block: dict[str, Any]) -> list[str]:
        p = copy.deepcopy(F.SAMPLE_POLICY)
        p[CODE] = block
        return C.validate_policy(p)
    for name, blk, ok in (
            ("scale_v3.step_pct 10→5 (siết)", {"scale_v3": {"step_pct": 5}}, True),
            ("scale_v3.step_pct 10→15 (nới)", {"scale_v3": {"step_pct": 15}}, False),
            ("scale_v3.hit_days_min 4→5 (siết)", {"scale_v3": {"hit_days_min": 5}}, True),
            ("scale_v3.hit_days_min 4→3 (nới)", {"scale_v3": {"hit_days_min": 3}}, False),
            ("scale_v3.ladder_max_pct 30→40 (nới)", {"scale_v3": {"ladder_max_pct": 40}}, False),
            ("scale_v3.marginal_cpi_max_x_kpi 1,0→1,2 (nới — quyết định kinh doanh, chỉ bằng commit _default)",
             {"scale_v3": {"marginal_cpi_max_x_kpi": 1.2}}, False),
            ("scale_v3.use_budget_constrained true→false (siết)", {"scale_v3": {"use_budget_constrained": False}}, True),
            ("scale_v3.cpi7_lt_target true→false (nới)", {"scale_v3": {"cpi7_lt_target": False}}, False),
            ("scale_v3.eval_window_days đổi (định nghĩa đo)", {"scale_v3": {"eval_window_days": 21}}, False),
            ("scale_v3.trim_after_days 14→10 (cắt sớm hơn)", {"scale_v3": {"trim_after_days": 10}}, True),
            ("scale_v3_down.cpi7_over_x_target 1,10→1,05 (cắt sớm hơn)",
             {"scale_v3_down": {"cpi7_over_x_target": 1.05}}, True),
            ("scale_v3_down.step_pct đổi (thiết kế luật)", {"scale_v3_down": {"step_pct": -15}}, False),
            ("structure.enabled → false (tắt)", {"structure": {"enabled": False}}, True),
            ("structure.caps.campaigns.7d 2→1 (siết)", {"structure": {"caps": {"campaigns": {"7d": 1}}}}, True),
            ("structure.caps.ad_groups.30d 20→25 (nới)", {"structure": {"caps": {"ad_groups": {"30d": 25}}}}, False),
            ("structure.regen_relock_days 90→120 (siết)", {"structure": {"regen_relock_days": 120}}, True),
            ("structure.regen_max_generations 3→4 (nới)", {"structure": {"regen_max_generations": 4}}, False),
            ("structure.new_thing_kill.zero_conv_spend_x_tcpa 10→8 (dừng sớm hơn)",
             {"structure": {"new_thing_kill": {"zero_conv_spend_x_tcpa": 8}}}, True),
            ("testing.max_share_month 0,20→0,10 (siết)", {"testing": {"max_share_month": 0.10}}, True),
            ("testing.max_share_month 0,20→0,30 (nới)", {"testing": {"max_share_month": 0.30}}, False),
            ("testing.require_media → false (nới)", {"testing": {"require_media": False}}, False),
            ("testing.extend_once true→false (siết)", {"testing": {"extend_once": False}}, True),
            ("testing.burn_in_days 7→10 (siết)", {"testing": {"burn_in_days": 10}}, True),
            ("testing.camp_min_budget_x_tcpa 50→40 (nới)", {"testing": {"camp_min_budget_x_tcpa": 40}}, False),
            ("khoá lạ trong structure", {"structure": {"khoa_la": 1}}, False)):
        e = with_block(blk)
        h.check(f"v3 TIGHTEN: {name} → {'nhận' if ok else 'từ chối'}", (e == []) if ok else bool(e), str(e[:2]))


def _control_v2(h: Harness, tmp: Path) -> None:
    """Control v2 (§C.2): hợp lệ + từng phép kiểm 1–9; v1 vẫn hợp lệ; dựng dataclass đúng."""
    from uac_autopilot import config as C
    with F.fake_root(tmp / "ctl2") as fr:
        fr.write_core(F.sample_product_core_v2())
        ctx = C.product_ctx(CODE)
        core = C.load_product_core(CODE)
        h.check("product_core v2 giả hợp lệ", core.ok, str(getattr(core, "errors", None)))
        raw = F.sample_control_v2()
        h.check("control v2 mẫu hợp lệ", C.validate_control(raw, ctx, core=core) == [],
                str(C.validate_control(raw, ctx, core=core)[:3]))
        h.check("control v1 mẫu vẫn hợp lệ (tương thích ngược)", C.validate_control(F.sample_control(), ctx, core=core)
                == [])

        def errs(mut, *, with_core: bool = True) -> list[str]:
            r = copy.deepcopy(raw)
            mut(r)
            return C.validate_control(r, ctx, core=core if with_core else None)
        kc = 2   # index ô thematic
        cases = (
            ("schema_version 3 → lỗi", lambda r: r.update(schema_version=3)),
            ("schema_version true → lỗi", lambda r: r.update(schema_version=True)),
            ("1. role test → lỗi (test sống trên sổ)", lambda r: r["cells"][kc].update(role="test")),
            ("1. segment_kind lạ → lỗi", lambda r: r["cells"][kc].update(segment_kind="theme")),
            ("1. segment sai dạng → lỗi", lambda r: r["cells"][kc].update(segment="Quiz")),
            ("id ô lệch objective + segment → lỗi", lambda r: r["cells"][kc].update(segment="glyph")),
            ("2. thematic thiếu parent_cell → lỗi", lambda r: r["cells"][kc].pop("parent_cell")),
            ("2. parent_cell khác thị trường → lỗi", lambda r: r["cells"][kc].update(parent_cell=F.CELL_M2)),
            ("2. thematic thiếu key_content → lỗi", lambda r: r["cells"][kc].update(key_content=[])),
            ("2. ô core có parent_cell → lỗi", lambda r: r["cells"][0].update(parent_cell=F.CELL_M2)),
            ("3. thị trường không có ô core → lỗi", lambda r: r["cells"][1].update(
                role="thematic", segment="quiz", segment_kind="key_content", cell="M2|android|install_quiz",
                parent_cell=F.CELL_M1, key_content=["quiz"])),
            ("4. on_end remove → lỗi", lambda r: r["cells"][kc].update(on_end="re" + "move")),
            ("4. on_end delete → lỗi", lambda r: r["cells"][kc].update(on_end="delete")),
            ("end_after sai dạng → lỗi", lambda r: r["cells"][kc].update(end_after="06/12/2026")),
            ("structure ô: create_campaign ở ô core → lỗi",
             lambda r: r["cells"][0].update(structure={"create_campaign": True})),
            ("structure ô: max_new_campaigns_month 9 (> trần writer) → lỗi",
             lambda r: r["cells"][kc]["structure"].update(max_new_campaigns_month=9)),
            ("structure ô: khoá lạ → lỗi", lambda r: r["cells"][kc]["structure"].update(allow_delete=True)),
            ("5. ad group vừa key_content vừa mixed → lỗi",
             lambda r: r["campaigns"][0]["ad_groups"][0].update(mixed=True)),
            ("5. ad group không key_content cũng không mixed → lỗi",
             lambda r: r["campaigns"][0]["ad_groups"][1].pop("mixed")),
            ("5. language ngoài text_languages → lỗi", lambda r: r["campaigns"][0]["ad_groups"][0].update(language="vi")),
            ("5. ad_group_id trùng → lỗi", lambda r: r["campaigns"][0]["ad_groups"][1].update(ad_group_id="7011")),
            ("5. ad_group_id không phải số → lỗi", lambda r: r["campaigns"][0]["ad_groups"][0].update(ad_group_id="x7")),
            ("5. ad_group_plan language lạ → lỗi", lambda r: r["campaigns"][0]["ad_group_plan"][0].update(language="ja")),
            ("5. unlisted_ad_groups khác report_only → lỗi",
             lambda r: r["campaigns"][0].update(unlisted_ad_groups="pause")),
            ("6. key_content chưa khai trong product_core → lỗi",
             lambda r: r["campaigns"][0]["ad_groups"][0].update(key_content=["zzz"])),
            ("7. ignore ∩ campaigns → lỗi", lambda r: r["ignore"].append("501")),
            ("7. unmanaged_assign trùng ignore → lỗi", lambda r: r["unmanaged_assign"].update({"508": F.CELL_M1})),
            ("7. unmanaged_assign trỏ ô chưa khai → lỗi", lambda r: r["unmanaged_assign"].update({"509": "M9|android|x"})),
            ("8. status_on_create ENABLED → lỗi", lambda r: r["structure"]["create"].update(status_on_create="ENABLED")),
            ("9. min_budget_x_tcpa 40 (< 50 Google) → lỗi", lambda r: r["structure"]["create"].update(min_budget_x_tcpa=40)),
            ("9. start_tcpa_x_kpi 1,0 (> 0,90) → lỗi", lambda r: r["structure"]["create"].update(start_tcpa_x_kpi=1.0)),
            ("9. text_min dưới 3 + 2 → lỗi", lambda r: r["structure"]["create"].update(
                ad_group={"text_min": {"HEADLINE": 2, "DESCRIPTION": 2}})),
            ("9. text_target trên 5 + 5 → lỗi", lambda r: r["structure"]["create"].update(
                ad_group={"text_target": {"HEADLINE": 6, "DESCRIPTION": 5}})),
            ("9. text_min > text_target → lỗi", lambda r: r["structure"]["create"].update(ad_group={
                "text_min": {"HEADLINE": 5, "DESCRIPTION": 4}, "text_target": {"HEADLINE": 4, "DESCRIPTION": 4}})),
            ("9. media_source lạ → lỗi", lambda r: r["structure"]["create"].update(ad_group={"media_source": "ai_gen"})),
            ("camp khai tay đòn end_date → lỗi", lambda r: r["campaigns"][0]["allowed_levers"].append("end_date")),
        )
        for name, mut in cases:
            e = errs(mut)
            h.check(f"control v2: {name}", bool(e), "không bắt được")
        h.check("control v2: key_content lạ KHÔNG lỗi khi chưa có product_core (đã tối đa SHADOW — lỗi mềm)",
                errs(lambda r: r["campaigns"][0]["ad_groups"][0].update(key_content=["zzz"]), with_core=False) == [])
        fr.write_control(raw)
        cf = C.load_control(CODE, ctx)
        cell = cf.cells[F.CELL_M1_KC]
        h.check("dựng Cell v2", cell.role == "thematic" and cell.segment == F.FAKE_KC_THEME
                and cell.parent_cell == F.CELL_M1 and cell.key_content == (F.FAKE_KC_THEME,)
                and cell.end_after == "2026-12-06" and cell.structure.create_campaign
                and cell.structure.max_new_campaigns_month == 1 and cf.cells[F.CELL_M1].structure.allow_test)
        m = cf.campaigns["501"]
        h.check("dựng ad_groups / ad_group_plan / đòn cấu trúc của camp",
                m.ad_group("7011").key_content == (F.FAKE_KC_THEME,) and m.ad_group("7012").mixed
                and m.ad_group_plan == ({"key_content": [F.FAKE_KC_THEME2], "language": "en"},)
                and T.Field.CAMPAIGN_CLONE in m.allowed_levers and T.Field.AD_GROUP_CREATE in m.allowed_levers)
        h.check("dựng ignore / unmanaged_assign / structure.create (điền mặc định)",
                cf.ignore == ["508"] and cf.unmanaged_assign == {"509": F.CELL_M1}
                and C.structure_create(cf)["ad_group"]["text_target"] == {"HEADLINE": 5, "DESCRIPTION": 5}
                and C.structure_create(cf)["min_budget_x_tcpa"] == 50)
        h.check("control_sha đổi khi khối v2 đổi (đổi control = về SHADOW)",
                C.control_sha({**raw, "ignore": ["507"]}, core_sha=cf.core_sha) != cf.sha)
        # AGN-INT-1: control chỉ bật đòn tạo ad group / nhân bản / allow_test (KHÔNG text_assets) vẫn ghi chữ quảng
        # cáo → bộ từ brand safety + danh sách tên đối thủ băm chung (sửa hai file = về SHADOW)
        import copy as _cp
        r_ag = _cp.deepcopy(raw)
        for c in r_ag.get("campaigns") or []:
            c["allowed_levers"] = [x for x in c.get("allowed_levers") or [] if x != "text_assets"]
        r_none = _cp.deepcopy(r_ag)
        for c in r_none.get("campaigns") or []:
            c["allowed_levers"] = [x for x in c["allowed_levers"] if x not in ("ad_group_create", "campaign_clone")]
        for cl in r_none.get("cells") or []:
            if isinstance(cl.get("structure"), dict):
                cl["structure"] = {**cl["structure"], "allow_create": False, "allow_test": False}
        orig = (C._lexicon_sha, C._brand_filter_sha)

        def sha_with(r: dict, lex: str, br: str) -> str:
            C._lexicon_sha, C._brand_filter_sha = (lambda: lex), (lambda: br)
            try:
                return C.control_sha(r, core_sha="c" * 64)
            finally:
                C._lexicon_sha, C._brand_filter_sha = orig
        h.check("AGN-INT-1: control có đòn tạo ad group / nhân bản (không text_assets) → sửa bộ từ / tên đối thủ đổi "
                "control_sha; control không ghi chữ đường nào → không đổi",
                C._text_enabled_raw(r_ag) and sha_with(r_ag, "L1", "B1") != sha_with(r_ag, "L2", "B1")
                and sha_with(r_ag, "L1", "B1") != sha_with(r_ag, "L1", "B2")
                and not C._text_enabled_raw(r_none) and sha_with(r_none, "L1", "B1") == sha_with(r_none, "L2", "B2"),
                str((C._text_enabled_raw(r_ag), C._text_enabled_raw(r_none))))
        r_t = _cp.deepcopy(r_none)
        for cl in r_t.get("cells") or []:
            if isinstance(cl.get("structure"), dict):
                cl["structure"]["allow_test"] = True
                break
        h.check("AGN-INT-1: chỉ một ô bật allow_test (test viết chữ) → băm chung bộ từ", C._text_enabled_raw(r_t)
                or not any(isinstance(cl.get("structure"), dict) for cl in r_t.get("cells") or []))


def _effective(h: Harness, tmp: Path) -> None:
    """effective_control (I19) + control_write_terms(ledger_lines=) (§A.5.3-b)."""
    from uac_autopilot import config as C
    from uac_autopilot import ledger as L
    with F.fake_root(tmp / "eff") as fr:
        fr.write_core(F.sample_product_core_v2())
        fr.write_control(F.sample_control_v2())
        ctl = C.load_control(CODE)
        rec = F.struct_created_record(campaign_id="70001", ad_group_ids=["80001"])
        trec = F.struct_created_record(campaign_id="70002", purpose="test", test_id="GA-ZZ-20261106-9001",
                                       cell=F.CELL_M1, action_id="GA-ZZ-20261106-02", end_date="2026-11-27")
        agrec = F.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="key_content",
                                        key_content=[F.FAKE_KC_THEME2], ad_group_ids=["80009"], ad_ids=["90009"],
                                        cell=F.CELL_M1, action_id="GA-ZZ-20261106-03", source_campaign_id=None,
                                        parent="501")

        def ln(seq: int, d: dict) -> dict:
            return {"seq": seq, "ts": "2026-11-05T03:00:00+00:00", "event": "STRUCT_CREATED", "product": CODE,
                    "detail": d}
        bad = [
            ("tài khoản lạ", {**F.struct_created_record(campaign_id="70011", account="9990000001",
                                                       action_id="GA-ZZ-20261106-11")}),
            ("ô không còn", {**F.struct_created_record(campaign_id="70012", cell="M9|android|install",
                                                      action_id="GA-ZZ-20261106-12")}),
            ("app lệch", {**F.struct_created_record(campaign_id="70013", app_id=F.FAKE_OTHER_APP,
                                                   action_id="GA-ZZ-20261106-13")}),
            ("camp bị ignore", {**F.struct_created_record(campaign_id="508", action_id="GA-ZZ-20261106-14")}),
            ("camp unmanaged", {**F.struct_created_record(campaign_id="509", action_id="GA-ZZ-20261106-15")}),
            ("thiếu trường", {k: v for k, v in F.struct_created_record(
                campaign_id="70016", action_id="GA-ZZ-20261106-16").items() if k != "tree_sha256"}),
        ]
        asa = {**F.struct_created_record(campaign_id="70017", action_id="GA-ZZ-20261106-17"), "network": "ASA"}
        lines = [ln(1, rec), ln(2, trec), ln(3, agrec)] + [ln(10 + i, d) for i, (_n, d) in enumerate(bad)] + \
                [ln(30, asa), ln(31, F.struct_created_record(campaign_id="501", action_id="GA-ZZ-20261106-31"))]
        eff = C.effective_control(ctl, lines)
        h.check("effective: camp máy tạo hợp lệ được nhận, control.sha GIỮ NGUYÊN",
                {"70001", "70002"} <= set(eff.campaigns) and eff.sha == ctl.sha and eff.effective
                and eff.registered_ids == ["70001", "70002"] and "70001" not in ctl.campaigns)
        m = eff.campaigns["70001"]
        h.check("effective: camp thematic — đòn theo purpose (+ end_date, + target_cpa khi ô có KPI), ô của bản ghi",
                m.registered and m.purpose == "thematic" and m.cell == F.CELL_M1_KC and {f.value for f in m.allowed_levers}
                == {"daily_budget", "status", "ad_group_status", "ad_status", "ad_group_create", "end_date",
                    "target_cpa"} and m.struct_record["intent_key"] == rec["intent_key"])
        t = eff.campaigns["70002"]
        h.check("effective: camp test — đòn test (không ad_group_create, không target_cpa), test_id",
                t.purpose == "test" and t.test_id == "GA-ZZ-20261106-9001" and {f.value for f in t.allowed_levers}
                == {"status", "daily_budget", "end_date", "ad_group_status", "ad_status"})
        h.check("effective: ad group máy tạo vào camp chứa (registered, key content của bản ghi)",
                eff.campaigns["501"].ad_group("80009") is not None
                and eff.campaigns["501"].ad_group("80009").registered
                and eff.campaigns["501"].ad_group("80009").key_content == (F.FAKE_KC_THEME2,)
                and ctl.campaigns["501"].ad_group("80009") is None)
        h.check("effective: bản ghi lệch tài khoản / ô / app / ignore / unmanaged / thiếu trường → không nhận + cảnh báo",
                not {"70011", "70012", "70013", "70016"} & set(eff.campaigns) and "508" not in eff.campaigns
                and "509" not in eff.campaigns and len(eff.effective_warnings) >= len(bad), str(eff.effective_warnings))
        h.check("effective: bản ghi network ASA bỏ qua (không thuộc engine)", "70017" not in eff.campaigns)
        h.check("effective: camp khai tay thắng (bản ghi trùng id không đè)", not eff.campaigns["501"].registered)
        h.check("effective: allowed_levers của bản ghi chỉ SIẾT", {f.value for f in C.effective_control(ctl, [ln(
            1, {**rec, "allowed_levers": ["status"]})]).campaigns["70001"].allowed_levers} == {"status"})
        h.check("effective: không có sổ → bản sao đánh dấu hiệu lực, không thêm camp",
                sorted(C.effective_control(ctl, None).campaigns) == sorted(ctl.campaigns))
        h.check("effective_mode: camp đăng ký có chế độ như camp khai (không OFF)",
                C.effective_mode(eff, T.Activation(T.ActivationStatus.ACTIVE, {}, {}, None), T.KillState(),
                                 is_runner=True, campaign_id="70001") is not T.Mode.OFF)
        # qua LedgerState (phần sổ đã kiểm HMAC)
        L.append(CODE, {"event": "STRUCT_CREATED", "detail": rec}, key=KEY, now=NOW)
        st = L.load_state(CODE, key=KEY, now=NOW)
        eff2 = C.effective_control(ctl, st)
        h.check("effective: từ LedgerState sau load_state (chuỗi HMAC) cho cùng kết quả",
                "70001" in eff2.campaigns and eff2.campaigns["70001"].allowed_levers == m.allowed_levers)
        # control_write_terms
        mo = "2026-11"

        def cwt(cid: str, f: str, lines_=lines) -> dict:
            return C.control_write_terms(ctl, customer_id=F.FAKE_ACCOUNT, campaign_id=cid, field=f, month=mo,
                                         ledger_lines=lines_)
        r1 = cwt("70001", "status")
        h.check("control_write_terms: camp đăng ký — đổi status ok, registered + struct_record cho writer kiểm I20",
                r1["ok"] and r1["registered"] and r1["struct_record"]["campaign_id"] == "70001"
                and r1["purpose"] == "thematic", str(r1))
        h.check("control_write_terms: không truyền sổ → camp máy tạo như camp lạ (hành vi cũ)",
                not C.control_write_terms(ctl, customer_id=F.FAKE_ACCOUNT, campaign_id="70001", field="status",
                                          month=mo)["ok"])
        h.check("control_write_terms: tCPA camp đăng ký có KPI tháng của ô", cwt("70001", "target_cpa")["kpi"] == 10.0)
        h.check("control_write_terms: end_date — camp thematic / test máy tạo ok, camp khai tay từ chối",
                cwt("70001", "end_date")["ok"] and cwt("70002", "end_date")["ok"] and not cwt("501", "end_date")["ok"])
        h.check("control_write_terms: tạo — campaign_clone / ad_group_create trên camp nguồn / chứa có đòn",
                cwt("501", "campaign_clone")["ok"] and cwt("501", "ad_group_create")["ok"]
                and not cwt("502", "campaign_clone")["ok"])
        h.check("control_write_terms: camp đăng ký — tạo ad group được, làm nguồn nhân bản không",
                cwt("70001", "ad_group_create")["ok"] and not cwt("70001", "campaign_clone")["ok"]
                and not cwt("70002", "ad_group_create")["ok"])
        r9 = cwt("509", "status")
        h.check("control_write_terms: camp unmanaged_assign không ghi được (chỉ tính tải)",
                not r9["ok"] and "unmanaged_assign" in r9["why"])
        h.check("control_write_terms: sai tài khoản vẫn từ chối camp đăng ký",
                not C.control_write_terms(ctl, customer_id="9990000001", campaign_id="70001", field="status",
                                          month=mo, ledger_lines=lines)["ok"])


def _ledger_v3(h: Harness, tmp: Path) -> None:
    """Sổ v3: STRUCT_CREATED / TEST_* kiểm detail, mã test không làm action id, next_action_id từ chối ≥ 9000,
    registered_campaigns, open_tests / tests_for_commitment (định nghĩa 'đóng' như writer)."""
    from autopilot_core import structops as S
    from autopilot_core import testing as TS
    from uac_autopilot import ledger as L
    with F.fake_root(tmp / "led3"):
        rec = F.struct_created_record(campaign_id="70002", purpose="test", test_id="GA-ZZ-20261101-9001",
                                      cell=F.CELL_M1, end_date="2026-11-22", daily_budget=400.0)
        L.append(CODE, {"event": "STRUCT_CREATED", "campaign_id": "70002", "detail": rec}, key=KEY, now=NOW)
        h.raises("STRUCT_CREATED thiếu trường → LedgerError", T.LedgerError, L.append, CODE,
                 {"event": "STRUCT_CREATED", "detail": {k: v for k, v in rec.items() if k != "allowed_levers"}},
                 key=KEY, now=NOW)
        h.raises("STRUCT_CREATED network ASA trong sổ UAC → LedgerError", T.LedgerError, L.append, CODE,
                 {"event": "STRUCT_CREATED", "detail": {**rec, "network": "ASA"}}, key=KEY, now=NOW)
        h.raises("camp test thiếu end_date → LedgerError", T.LedgerError, L.append, CODE,
                 {"event": "STRUCT_CREATED", "detail": {**rec, "end_date": None}}, key=KEY, now=NOW)
        tid = "GA-ZZ-20261101-9001"
        plan = {"test_id": tid, "split": "CAMP", "cell": F.CELL_M1, "market": "M1", "budget_daily": 400.0,
                "budget_total": 8400.0, "end_date": "2026-11-22"}
        t0 = datetime(2026, 11, 1, 3, 0, tzinfo=UTC)
        rows = [("TEST_REQUEST", {"test_id": tid, "product": CODE, "network": "GG", "market": "M1",
                                  "requester": "ZzLead1", "source": "email", "request": {"theme": "quiz"}}),
                ("TEST_PLAN", {"test_id": tid, "plan": plan, "plan_sha256": TS.plan_sha256(plan),
                               "confirm_expires_at": "2026-11-04T03:00:00+00:00"}),
                ("TEST_CONFIRM", {"test_id": tid, "plan_sha256": TS.plan_sha256(plan), "by": "ZzLead1",
                                  "channel": "email"}),
                ("TEST_OPEN", {"test_id": tid, "action_ids": ["GA-ZZ-20261101-02"], "split": "CAMP",
                               "end_date": "2026-11-22"})]
        for i, (ev, d) in enumerate(rows):
            L.append(CODE, {"event": ev, "detail": d}, key=KEY, now=t0 + timedelta(minutes=i))
        h.raises("TEST_* thiếu trường → LedgerError", T.LedgerError, L.append, CODE,
                 {"event": "TEST_CHECK", "detail": {"test_id": tid}}, key=KEY, now=NOW)
        h.raises("TEST_* mã test của sản phẩm khác → LedgerError", T.LedgerError, L.append, CODE,
                 {"event": "TEST_CLOSE", "detail": {"test_id": "GA-YY-20261101-9001", "reason": "x"}}, key=KEY, now=NOW)
        h.raises("mã test ở action_id cấp đầu → LedgerError (mã test nằm ở detail.test_id)", T.LedgerError, L.append,
                 CODE, {"event": "ALERT", "action_id": tid}, key=KEY, now=NOW)
        st = L.load_state(CODE, key=KEY, now=NOW)
        h.check("derive_state: gom STRUCT_CREATED + dòng TEST_*, không sinh action giả, chuỗi ok",
                st.chain_ok and len(st.struct_created) == 1 and len(st.test_lines) == 4 and not st.actions)
        h.check("registered_campaigns: camp máy tạo theo id", set(L.registered_campaigns(st)) == {"70002"})
        h.check("test_state từ sổ = OPENING", L.test_records(st, now=NOW)[0]["state"] == "OPENING")
        ot = L.open_tests(st, now=NOW)
        h.check("open_tests: test đã mở thực thể, chưa dừng, chưa tới end_date → mở",
                len(ot) == 1 and ot[0]["campaign_ids"] == ["70002"] and ot[0]["kind"] == "campaign", str(ot))
        h.check("open_tests: lọc theo ô", L.open_tests(st, now=NOW, cell=F.CELL_M2) == [])
        tc = L.tests_for_commitment(st, now=NOW)
        commit = S.test_commitment(tc, now=NOW, spent={tid: None})
        h.check("tests_for_commitment → structops.test_commitment (chi ước ngân sách × ngày chạy + phần còn lại)",
                len(tc) == 1 and abs(commit - 400.0 * 21) < 1e-6, f"{tc} {commit}")
        h.check("open_tests: qua end_date → đóng (nền tảng tự dừng)",
                L.open_tests(st, now=datetime(2026, 11, 23, 3, tzinfo=UTC)) == [])
        # lệnh tạm dừng camp test đã EXECUTED → đóng (định nghĩa writer)
        a = _action("GA-ZZ-20261106-01", cid="70002", field="status", before="ENABLED", after="PAUSED",
                    rule="T_CLOSE", state="PROPOSED")
        L.append_many(CODE, [_ent(T.LedgerEvent.PROPOSED, a), _ent(T.LedgerEvent.EXECUTED, a, state="EXECUTED",
                                                                    readback={"ok": True, "value": "PAUSED"})],
                      key=KEY, now=NOW)
        st2 = L.load_state(CODE, key=KEY, now=NOW)
        recs = L.test_records(st2, now=NOW)
        h.check("open_tests: lệnh tạm dừng camp test thành công → đóng, closed_on = ngày ghi",
                L.open_tests(st2, now=NOW) == [] and recs[0]["closed_on"] == NOW.date().isoformat(), str(recs))
        h.check("tests_for_commitment: test đóng trong 30 ngày vẫn tính", len(L.tests_for_commitment(st2, now=NOW)) == 1
                and L.tests_for_commitment(st2, now=NOW + timedelta(days=31)) == [])
        # bộ cấp action id thường không bao giờ phát số trong dải mã test
        aid = L.next_action_id(CODE, date(2026, 11, 6), st2, taken=["GA-ZZ-20261106-9001"])
        h.check("next_action_id bỏ qua mã test khi tính số kế tiếp", aid == "GA-ZZ-20261106-02", aid)
        h.raises("next_action_id ≥ 9000 → LedgerError", T.LedgerError, L.next_action_id, CODE, date(2026, 11, 6), st2,
                 taken=["GA-ZZ-20261106-8999"])


# ----------------------------------------------------------------------------- nhiều máy (D6 hộp thư, D7 trần chung)
def _multi_machine(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    projects = {"AB": {"google_ads_customer_id": "111-000-0001", "google_ads_accounts": ["2220000002"]},
                "BB": {"google_ads_customer_id": "1110000001"},
                "CC": {"google_ads_accounts": ["2220000002", "3330000003"]},
                "DD": {"google_ads_customer_id": None}}
    ap = C.account_products(["1110000001", "2220000002"], projects=projects)
    h.check("account_products: sản phẩm dùng chung tài khoản (chuẩn hoá 10 số)",
            ap == {"1110000001": ["AB", "BB"], "2220000002": ["AB", "CC"]}, str(ap))

    def cl(prod: str, mid: str, status: str = "ACTIVE", expired: bool = False, net: str = "GG") -> dict:
        return {"network": net, "product": prod, "status": status, "_expired": expired,
                "holder": {"machine_id": mid, "host": "PC-" + mid}}
    claims = [cl("AB", "m1"), cl("BB", "m2"), cl("CC", "m3"), cl("CC", "m4", status="RELEASED"),
              cl("BB", "m5", expired=True), cl("AB", "m6", net="ASA")]
    ah = C.account_holders("AB", ["1110000001", "2220000002"], projects=projects, claims=claims)
    h.check("account_holders: đếm MÁY khác nhau giữ khoá GG ACTIVE còn hạn trên sản phẩm cùng tài khoản",
            ah == {"1110000001": 2, "2220000002": 2}, str(ah))
    h.check("account_holders: không có khoá nào → 1 (máy này)",
            C.account_holders("AB", ["1110000001"], projects=projects, claims=[]) == {"1110000001": 1})
    h.check("account_holders: một máy giữ nhiều sản phẩm cùng tài khoản → 1",
            C.account_holders("AB", ["1110000001"], projects=projects,
                              claims=[cl("AB", "m1"), cl("BB", "m1")]) == {"1110000001": 1})
    h.check("api_holders: mọi máy giữ khoá GG ACTIVE còn hạn (bỏ RELEASED / hết hạn / ASA)",
            C.api_holders(claims=claims) == 3)
    h.check("api_holders: rỗng → 1", C.api_holders(claims=[]) == 1)
    bad = [cl("AB", "m1"), {"network": "GG", "product": "BB", "status": "UNREADABLE"},
           {"network": "GG", "product": "CC", "status": "CORRUPT", "lease_until": "2099-01-01T00:00:00Z"},
           {"network": "GG", "product": "CC", "status": "CORRUPT", "lease_until": "2020-01-01T00:00:00Z",
            "holder": {"machine_id": "m-cu"}}]
    h.check("GIT-CLAIMS-2 (D7): khoá không đọc được / hỏng chưa chắc quá hạn = MỘT máy không rõ (trần chia nhỏ hơn); "
            "hỏng mà hạn đã qua → bỏ",
            C.account_holders("AB", ["1110000001", "2220000002"], projects=projects, claims=bad)
            == {"1110000001": 2, "2220000002": 2} and C.api_holders(claims=bad) == 3,
            str(C.account_holders("AB", ["1110000001", "2220000002"], projects=projects, claims=bad)))
    h.check("shared_cap = max(1, floor(trần / số máy))",
            (C.shared_cap(10, 1), C.shared_cap(10, 3), C.shared_cap(10, 20), C.shared_cap(500, 2),
             C.shared_cap(10, None), C.shared_cap(10, "x")) == (10, 3, 1, 250, 10, 10))
    with F.fake_root(tmp / "mm"):
        mi = C.mailbox_info(CODE)
        h.check("D6 hộp thư: máy chưa chọn → lùi về uac_autopilot_mailbox (projects.json)",
                mi["label"] == F.FAKE_MAILBOX and mi["source"] == "projects", str(mi))
        mm = C.mailbox_info(CODE, machine={"mailbox": "botmay1", "mailbox_address": "x@y.z"})
        h.check("D6 hộp thư: machine.json → nhãn của máy (cả gửi lẫn đọc)",
                mm["label"] == "botmay1" and mm["source"] == "machine", str(mm))
        mp = C.mailbox_info(CODE, machine={"mailbox": "personal"})
        h.check("D6 hộp thư: nhãn máy `personal` bị bỏ → lùi projects.json + cảnh báo",
                mp["label"] == F.FAKE_MAILBOX and bool(mp["warning"]), str(mp))
        h.check("product_ctx.mailbox_account = hộp hiệu lực", C.product_ctx(CODE).mailbox_account == F.FAKE_MAILBOX)
        h.check("account_holders (gốc giả, không sổ khoá) → mọi tài khoản = 1",
                set(C.account_holders(CODE).values()) == {1})


# ----------------------------------------------------------------------------- chạy
def run(tmp: Path) -> T.SelftestResult:
    h = Harness("config_ledger", verbose=os.environ.get("UAC_SELFTEST_VERBOSE") == "1")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    from uac_autopilot import config as C
    _ENGINE_OUTSIDE[:] = [C.engine_sha()]
    with F.no_network():
        for name, fn in (("chính sách", _policy), ("control", _control), ("kích hoạt", _activation),
                         ("sổ", _ledger_chain), ("derive", _derive), ("tài khoản", _accounts),
                         ("chính sách v3", _policy_v3), ("control v2", _control_v2),
                         ("control hiệu lực", _effective), ("sổ v3", _ledger_v3), ("nhiều máy", _multi_machine)):
            h.guarded(name, lambda fn=fn: fn(h, tmp))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    os.environ.setdefault("UAC_SELFTEST_VERBOSE", "1")
    with tempfile.TemporaryDirectory(prefix="uac_cfgled_") as d:
        r = run(Path(d))
    print(f"config_ledger: {r.passed}/{r.total}")
    for x in r.failures:
        print("  ✗", x)
    sys.exit(0 if r.passed == r.total and r.total else 1)
