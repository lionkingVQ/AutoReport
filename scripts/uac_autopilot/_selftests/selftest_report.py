"""Selftest nhóm `report` — chủ: report (report.py + scripts/email_report/uac_daily.py).

Hợp đồng: contract.md §6. Phải phủ: decisions JSON đúng schema types.DecisionsDoc, KHÔNG chứa token / email;
narrative lỗi hoặc hết giờ → vẫn ra bản số của engine; markdown qua scripts/report_lint.py; email ngày dựng được
(không gửi) với thẻ KPI + chế độ ô + bucket hành động + mã HOAN chỉ có trong email; `claude -p` được thay bằng
runner giả (không gọi CLI thật trong selftest).
Quy ước: `run(tmp) -> types.SelftestResult`; sản phẩm giả `fakes.fake_root(tmp / "...")`; bọc `fakes.no_network()`;
< 60 giây.
"""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
TZ = timezone(timedelta(hours=7))
AS_OF = fakes.FAKE_AS_OF
NOW = datetime(AS_OF.year, AS_OF.month, AS_OF.day, 10, 0, tzinfo=TZ)
C1, C2 = fakes.CELL_M1, fakes.CELL_M2
CUR = fakes.FAKE_CURRENCY
TOKEN_EXEC, TOKEN_OTHER, TOKEN_LEAK = "ABCDEFGHJK", "QRSTUVWXYZ", "MNPQRSTUVW"


# ----------------------------------------------------------------------------- đầu vào tổng hợp (dựng tay)
def _ctx() -> T.ProductCtx:
    return T.ProductCtx(code=CODE, name="Synthetic ZZ", accounts=[fakes.FAKE_ACCOUNT],
                        app_ids={fakes.FAKE_APP: T.Platform.ANDROID}, autopilot_enabled=True,
                        quality_level=T.QualityLevel.CAMPAIGN, markets=["M1", "M2"])


def _control(mode: str = "APPROVE") -> T.ControlFile:
    raw = fakes.sample_control(CODE, mode=mode)
    cells = {}
    for c in raw["cells"]:
        cells[c["cell"]] = T.Cell(cell=c["cell"], market=c["market"], platform=T.Platform(c["platform"]),
                                  countries=c["countries"], plan=[T.PlanMonth(**p) for p in c["plan"]],
                                  pre_autopilot_cpi=c["pre_autopilot_cpi"], owner_handle=c["owner_handle"])
    camps = {}
    for c in raw["campaigns"]:
        camps[c["campaign_id"]] = T.ManagedCampaign(
            campaign_id=c["campaign_id"], customer_id=c["customer_id"], app_id=c["app_id"], cell=c["cell"],
            allowed_levers=[T.Field(x) for x in c["allowed_levers"]], mode=T.Mode(c["mode"]),
            owner_handle=c["owner_handle"], name_hint=c["name_hint"], pre_autopilot=c["pre_autopilot"])
    return T.ControlFile(product=CODE, mode=T.Mode(mode), currency=CUR, time_zone=fakes.FAKE_TZ,
                         accounts=[fakes.FAKE_ACCOUNT], cells=cells, campaigns=camps,
                         approver_tiers=raw["approver_tiers"], recipients=raw["recipients"])


def _policy() -> T.PolicyBundle:
    return T.PolicyBundle(product=CODE, global_=dict(fakes.SAMPLE_POLICY["global"]),
                          params=json.loads(json.dumps(fakes.SAMPLE_POLICY["_default"])), sha="0" * 64)


def _metrics(cid: str, cell: str, cpi: float, ipd: float, mde: float) -> T.CampaignMetrics:
    return T.CampaignMetrics(
        campaign_id=cid, cell=cell, as_of=AS_OF, window_end=AS_OF - timedelta(days=2), spend7=cpi * ipd * 7,
        spend14=cpi * ipd * 14, installs7=ipd * 7, installs14=ipd * 14, conv7=ipd * 7.2,
        cpi7=T.CI(cpi, cpi * 0.9, cpi * 1.1), cpi14=T.CI(cpi, cpi * 0.93, cpi * 1.07), cpi28=cpi, phi=1.4,
        installs_per_day=ipd, tcpa=cpi * 1.02, budget=cpi * ipd * 1.3, spend_avg7=cpi * ipd, u7=0.77,
        binding_b=0.95, binding=T.BindingState.BINDING, budget_state=T.BudgetState.NOT_LIMITED, learning=False,
        learning_days=0, expected_spend=cpi * ipd, mcpi=None, cpr3=0.21, eps_hat=2.0, eps_source="prior", mde_rel=mde)


def _cell(cell: str, spend: float, inst: float, kpi: float, budget: float, b: float, pace: float) -> T.CellMetrics:
    return T.CellMetrics(cell=cell, month="2026-11", kpi_cpi=kpi, monthly_budget=budget, spend_mtd=spend,
                         installs_mtd=inst, cpi_mtd=spend / inst, days_elapsed=5, days_in_month=30,
                         envelope_day=budget / 30, expected_spend_day=b * budget / 30, unmanaged_load=50.0,
                         b_ratio=b, pace=pace, cpi7_lo80=None, cpi14_hi80=None, projected_month_spend=spend * 6)


def _proposal(cid: str, cell: str, rule: T.RuleId, field: T.Field | None, before: Any, after: Any, *,
              review: str = "2026-11-13", manual: str = "") -> T.Proposal:
    step = T.step_pct(field, before, after) if field is not None and field is not T.Field.STATUS else None
    direction = T.direction_of(field, before, after) if field is not None else T.Direction.NONE
    return T.Proposal(
        product=CODE, customer_id=fakes.FAKE_ACCOUNT, campaign_id=cid, app_id=fakes.FAKE_APP, cell=cell, rule_id=rule,
        field=field, before=before, after=after, step_pct=step, direction=direction, currency=CUR,
        evidence={"cpi7": 8.2, "kpi": 10.0, "installs7": 140},
        expectation=T.Expectation(metric="CPI7", lo=7.0, hi=9.5, eval_dates=["2026-11-09", "2026-11-13"],
                                  review_date=review),
        rollback_condition=T.RollbackCondition(text="Hoàn nếu mCPI lo80 > 1,2 × KPI",
                                               rules=[{"kind": "mcpi_lo80_gt", "x_kpi": 1.2}]),
        review_date=review, campaign_name=f"{CODE}_M_and_{cid}", manual_text=manual,
        is_increase=direction is T.Direction.UP)


def _action(aid: str, p: T.Proposal, state: T.ActionState, cls: T.ActionClass, **kw: Any) -> T.Action:
    return T.Action(action_id=aid, proposal=p, classification=T.Classification(cls, reasons=["lý do phân lớp mẫu"]),
                    state=state, run_id=f"{CODE}-20261106T100000-MAIN", created_at=kw.pop("created_at", NOW.isoformat()),
                    **kw)


def sample_inputs(*, report_only: bool = False, as_of: date = AS_OF) -> dict[str, Any]:
    """Bộ đầu vào đầy đủ cho build_decisions (dựng tay, không cần module khác)."""
    now = datetime(as_of.year, as_of.month, as_of.day, 10, 0, tzinfo=TZ)
    mode = T.Mode.SHADOW if report_only else T.Mode.APPROVE
    run = T.RunContext(run_id=f"{CODE}-{as_of:%Y%m%d}T100000-MAIN", product=CODE, slot=T.RunSlot.MAIN, now=now,
                       as_of=as_of, is_runner=not report_only, dry_run=report_only, host="FAKE-RUNNER")
    metrics = {"501": _metrics("501", C1, 8.2, 20.0, 0.18), "502": _metrics("502", C1, 7.5, 12.0, 0.24),
               "503": _metrics("503", C2, 12.5, 6.0, 0.41)}
    cells = {C1: _cell(C1, 9500.0, 1180.0, 10.0, 60000.0, 0.96, 1.02), C2: _cell(C2, 3100.0, 240.0, 10.0, 15000.0, 1.12, 0.8)}
    quality = {
        "501": T.QualityVerdict(campaign_id="501", cell=C1, level=T.QualityLevel.CAMPAIGN, state=T.QualityState.GREEN,
                                week="2026-10-26", n=1800, evidence_tier="T2", reasons=["R1 trong dải nền"]),
        "503": T.QualityVerdict(campaign_id="503", cell=C2, level=T.QualityLevel.CAMPAIGN, state=T.QualityState.RED,
                                cause=T.QualityCause.TRAFFIC_QUALITY, week="2026-10-26", n=900, evidence_tier="T2",
                                reasons=["R3 −24% so với nền 8 tuần"]),
    }
    flags = [T.Flag(code=T.DiagCode.D04, p=T.Priority.P1, where=f"camp 503 · {CODE}_M_and_503", flag="CPI vượt KPI",
                    detail={"cpi7": 12.5, "kpi": 10.0}, campaign_id="503", cell=C2),
             T.Flag(code=T.DiagCode.D17, p=T.Priority.P2, where=f"ô {C2}", flag="Volume chậm kế hoạch",
                    detail={"pace": 0.8}, cell=C2)]
    manual = _proposal("503", C2, T.RuleId.R9_ASSET, None, None, None, manual="Thay 2 video IPM thấp (brief cho designer)")
    p_scale = _proposal("501", C1, T.RuleId.R4_SCALE_BUDGET, T.Field.DAILY_BUDGET, 200.0, 240.0)
    p_bid = _proposal("502", C1, T.RuleId.R6_PRESSURE, T.Field.TARGET_CPA, 8.0, 7.6)
    plan = T.PlanResult(proposals=[p_scale, p_bid] if report_only else [], manual=[manual],
                        frozen={"502": ["người vừa sửa tCPA 2 ngày trước (G12)"]},
                        regimes={C1: T.CellRegime.SCALE, C2: T.CellRegime.REPAIR}, notes=["ghi chú mẫu của policy"])
    ledger = T.LedgerState(product=CODE)
    actions: list[T.Action] = []
    if not report_only:
        d = f"{as_of:%Y%m%d}"
        actions = [
            _action(f"GA-{CODE}-{d}-01", _proposal("502", C1, T.RuleId.R5_BUDGET_TRIM, T.Field.DAILY_BUDGET, 300.0, 240.0),
                    T.ActionState.EXECUTED, T.ActionClass.AUTO, executed_at=now.isoformat(), executed_after=240.0),
            _action(f"GA-{CODE}-{d}-02", _proposal("503", C2, T.RuleId.WATCH_ROLLBACK, T.Field.TARGET_CPA, 11.0, 10.0),
                    T.ActionState.EXECUTED, T.ActionClass.AUTO, executed_at=now.isoformat()),
            _action(f"GA-{CODE}-{d}-03", p_scale, T.ActionState.PENDING_VETO, T.ActionClass.AUTO,
                    veto_deadline=(now + timedelta(hours=2)).isoformat()),
            _action(f"GA-{CODE}-{d}-04", _proposal("501", C1, T.RuleId.R5_SCALE_BID, T.Field.TARGET_CPA, 8.0, 8.8),
                    T.ActionState.PENDING_APPROVAL, T.ActionClass.T1, expires_at=(now + timedelta(hours=24)).isoformat()),
            _action(f"GA-{CODE}-{d}-05", p_bid, T.ActionState.SHADOW_ONLY, T.ActionClass.AUTO),
            _action(f"GA-{CODE}-{d}-06", _proposal("503", C2, T.RuleId.R3_PAUSE, T.Field.STATUS, "ENABLED", "PAUSED"),
                    T.ActionState.FORBIDDEN, T.ActionClass.FORBIDDEN),
            _action(f"GA-{CODE}-{d}-07", _proposal("501", C1, T.RuleId.R1_BRAKE, T.Field.DAILY_BUDGET, 200.0, 100.0),
                    T.ActionState.BLOCKED, T.ActionClass.AUTO,
                    guards=[T.GuardResult(T.GuardId.G13, T.GuardOutcome.BLOCK, "Cooldown ngân sách 7 ngày chưa hết")]),
            _action(f"GA-{CODE}-{d}-08", _proposal("502", C1, T.RuleId.R6_SLACK, T.Field.TARGET_CPA, 8.0, 7.2),
                    T.ActionState.EXPIRED, T.ActionClass.T1),
        ]
        # action cũ trong sổ: đã chạy, tới mốc rà hôm nay → bảng theo dõi; có duyệt để thử thẻ điểm
        old_created = now - timedelta(days=6)
        old = _action(f"GA-{CODE}-{(as_of - timedelta(days=6)):%Y%m%d}-01",
                      _proposal("501", C1, T.RuleId.R4_SCALE_BUDGET, T.Field.DAILY_BUDGET, 160.0, 200.0,
                                review=as_of.isoformat()),
                      T.ActionState.VERIFIED, T.ActionClass.T1, created_at=old_created.isoformat(),
                      executed_at=(old_created + timedelta(hours=3)).isoformat(),
                      approvals=[T.ApprovalRecord(T.ApprovalVerb.DUYET, "ZzLead1",
                                                  (old_created + timedelta(hours=2)).isoformat(), "f" * 64)],
                      watch=[{"verdict": "KEEP", "eval_day": 7, "eps": 1.6, "numbers": {"cpi7_after": 8.6, "ipd_after": 24}}])
        rej = _action(f"GA-{CODE}-{(as_of - timedelta(days=3)):%Y%m%d}-02",
                      _proposal("502", C1, T.RuleId.R5_SCALE_BID, T.Field.TARGET_CPA, 8.0, 8.8),
                      T.ActionState.REJECTED, T.ActionClass.T1, created_at=(now - timedelta(days=3)).isoformat(),
                      approvals=[T.ApprovalRecord(T.ApprovalVerb.TUCHOI, "ZzLead1", (now - timedelta(days=3)).isoformat(),
                                                  "e" * 64, reason="đợi creative mới")])
        ledger.actions = {old.action_id: old, rej.action_id: rej}
        ledger.lever_frozen_until = {"503|target_cpa": (now + timedelta(days=3)).isoformat()}
    integrity = T.IntegrityResult(product=CODE, as_of=as_of, passed=True,
                                  checks=[T.CheckResult(T.IntegrityCheckId.DAILY_COVERAGE, True)],
                                  allowed_directions=[T.Direction.UP, T.Direction.DOWN],
                                  data_through=as_of - timedelta(days=1))
    activation = T.Activation(status=T.ActivationStatus.NOT_ACTIVATED if report_only else T.ActivationStatus.ACTIVE,
                              computed={}, declared={}, ledger=None)
    return dict(run=run, ctx=_ctx(), control=_control("SHADOW" if report_only else "APPROVE"), policy=_policy(),
                activation=activation, kill=T.KillState(), mode=mode, integrity=integrity, bundle=None, metrics=metrics,
                cells=cells, quality=quality, flags=flags, plan=plan, actions=actions, ledger=ledger,
                data_gaps=[{"field": "geo_daily", "source": "Raw Data/UA/Paid Ads/Google Ads/", "why": "mẫu"}])


def sample_doc(*, report_only: bool = False, as_of: date = AS_OF) -> dict[str, Any]:
    from uac_autopilot import report as R
    return dict(R.build_decisions(**sample_inputs(report_only=report_only, as_of=as_of)))


# ----------------------------------------------------------------------------- runner giả cho `claude -p`
class FakeClaude:
    def __init__(self, mode: str = "ok", text: str = ""):
        self.mode, self.text = mode, text
        self.argv: list[str] = []
        self.cwd_files: list[str] = []
        self.payload = ""

    def __call__(self, argv: list[str], *, cwd: str, input: str, timeout: int):  # noqa: A002
        self.argv = list(argv)
        root = Path(cwd)
        self.cwd_files = sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file())
        self.payload = (root / "decisions.json").read_text(encoding="utf-8")
        self.prompt = input
        if self.mode == "timeout":
            raise subprocess.TimeoutExpired(argv, timeout)
        if self.mode == "fail":
            return 1, "", "lỗi giả"
        if self.mode == "boom":
            raise RuntimeError("runner hỏng")
        if self.mode == "noout":
            return 0, "", ""
        out = root / "tmp" / "uac_autopilot" / "narrative.md"
        out.write_text(self.text, encoding="utf-8")
        return 0, "xong", ""


NARR_OK = ("## Chẩn đoán nguyên nhân\n- Camp `ZZ_M_and_503`: CPI7 12,5 so với KPI 10 (campaigns[].metrics.cpi7), "
           "R3 ĐỎ — tương quan, chưa chứng minh nhân quả.\n"
           f"DUYET GA-ZZ-20261106-04 {TOKEN_LEAK}\n"
           "Liên hệ pic@example.test để hỏi thêm.\n"
           "## Đề xuất việc tay (MANUAL)\n- Brief 2 video mới cho designer, kiểm lại IPM ngày 13/11.\n")


# ----------------------------------------------------------------------------- các phép
def _lint_blocking(R, path: Path, md: str) -> list[dict]:
    return R.lint_markdown(path, md)


def run_email_checks(tmp: Path, h: Harness | None = None) -> T.SelftestResult:
    """Phép của email ngày (dùng chung cho uac_daily.selftest())."""
    h = h or Harness("report")
    with fakes.no_network(), fakes.fake_root(tmp / "email_root"):
        from email_report import uac_daily as U
        doc = sample_doc()
        ex = doc["actions"]["executed"][0]["action_id"]
        pend = doc["actions"]["pending_approval"][0]["action_id"]
        h.check("email: tiêu đề '<Tên SP> UAC Autopilot [DDMM]'", U.subject_for(doc) == "Synthetic ZZ UAC Autopilot [0611]",
                U.subject_for(doc))
        subj, html, text = U.build_email(doc, narrative_md=NARR_OK, hoan_tokens={ex: TOKEN_EXEC, pend: TOKEN_OTHER},
                                         attachment=Path("all_ua_googleads_20261106_uac-autopilot-daily_2026-11.md"))
        for label in ("Thẻ KPI theo ô", "Chế độ từng ô", "Đã chạy", "Đã tự hoàn", "AUTO đang chờ", "Đang chờ duyệt",
                      "Chất lượng user", "Camp đang đóng băng", "MDE theo camp", "Kết quả theo dõi các đề xuất đã đặt",
                      "Diễn giải của Claude", "Cảnh báo"):
            h.check(f"email có mục '{label}'", label in html and label in text)
        h.check("email: mã HOAN đúng dòng đã chạy (HTML + chữ)",
                f"HOAN {ex} {TOKEN_EXEC}" in html and f"HOAN {ex} {TOKEN_EXEC}" in text)
        h.check("email: mã HOAN chỉ xuất hiện một lần", html.count(TOKEN_EXEC) == 1 and text.count(TOKEN_EXEC) == 1)
        h.check("email: mã của action chưa chạy KHÔNG lộ", TOKEN_OTHER not in html and TOKEN_OTHER not in text)
        h.check("email: diễn giải đã lọc lệnh duyệt + email", TOKEN_LEAK not in html and "pic@example.test" not in html
                and "DUYET GA-" not in text)
        h.check("email: hạn VETO có trong thư", doc["actions"]["pending_veto"][0]["veto_deadline"][:10] in html)
        h.check("email: nhãn trần AUTO + KPI trong thẻ", "trần AUTO" in html and "KPI" in html)
        h.check("email: tệp đính kèm được nhắc tên", "uac-autopilot-daily_2026-11.md" in html)
        _s2, html2, text2 = U.build_email(doc)
        h.check("email: không cấp mã → không có mã nào", TOKEN_EXEC not in html2 and "HOAN GA-" not in text2)
        h.check("email: không diễn giải → vẫn dựng đủ thư", "Thẻ KPI theo ô" in html2 and "Diễn giải của Claude" not in html2)
        h.check("email: bảng màu trung tính khi sản phẩm chưa có brand guideline",
                U.palette_for(CODE, "Synthetic ZZ").notes and "trung tính" in U.palette_for(CODE, "x").notes[0])
        # P0.5
        ro = sample_doc(report_only=True)
        _s3, html3, text3 = U.build_email(ro, hoan_tokens={"GA-ZZ-20261106-01": TOKEN_EXEC})
        h.check("email P0.5: nhãn chỉ đề xuất", "chỉ đề xuất" in html3 and "Đề xuất của engine (chưa chạy)" in html3)
        h.check("email P0.5: không có cột lệnh hoàn / mã", "Lệnh hoàn" not in html3 and TOKEN_EXEC not in html3)
        h.check("email P0.5: đề xuất ĐX-nn hiện trong thư", "ĐX-01" in html3 and "ĐX-01" in text3)
        paths = U.build_files(doc, tmp / "email_out")
        meta = json.loads(paths["json"].read_text(encoding="utf-8"))
        h.check("email: dựng ra html + txt + json", all(p.is_file() for p in paths.values())
                and meta["subject"] == subj and meta["counts"]["executed"] == 1)
        h.raises("email: sai schema → DataError", T.DataError, U.build_email, {"schema": "x"})
    return h.result()


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("report")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network(), fakes.fake_root(tmp / "root") as fr:
        from uac_autopilot import report as R
        import product

        # ---- JSON quyết định
        doc = sample_doc()
        h.check("doc: schema uac-decisions/1", doc.get("schema") == T.DECISIONS_SCHEMA)
        keys = {"schema", "product", "product_name", "run_id", "slot", "generated_at", "as_of", "data_through",
                "account_tz", "currency", "mode", "integrity", "cells", "campaigns", "actions", "quality", "mde",
                "followups", "alerts", "data_gaps", "scorecard"}
        h.check("doc: đủ khoá hợp đồng", keys <= set(doc), str(keys - set(doc)))
        h.check("doc: đủ 9 bucket", set(doc["actions"]) == set(T.DECISION_ACTION_BUCKETS))
        b = {k: [v.get("action_id") or v.get("display_id") for v in vs] for k, vs in doc["actions"].items()}
        d = f"{AS_OF:%Y%m%d}"
        expect = {"executed": f"GA-{CODE}-{d}-01", "auto_rolled_back": f"GA-{CODE}-{d}-02",
                  "pending_veto": f"GA-{CODE}-{d}-03", "pending_approval": f"GA-{CODE}-{d}-04",
                  "shadow": f"GA-{CODE}-{d}-05", "forbidden": f"GA-{CODE}-{d}-06", "blocked": f"GA-{CODE}-{d}-07",
                  "expired": f"GA-{CODE}-{d}-08"}
        for bucket, aid in expect.items():
            h.check(f"doc: {aid} vào bucket {bucket}", aid in b[bucket], str(b[bucket]))
        h.check("doc: R9 MANUAL vào bucket manual", len(doc["actions"]["manual"]) == 1
                and doc["actions"]["manual"][0]["display_id"].startswith("ĐX-"))
        h.check("doc: action cũ trong sổ đã rà (VERIFIED, ngoài 24 giờ) không lặp ở bucket hôm nay",
                all(f"GA-{CODE}-{(AS_OF - timedelta(days=6)):%Y%m%d}-01" not in v for v in b.values()))
        blk = doc["actions"]["blocked"][0]["guards_blocked"]
        h.check("doc: lý do guard chặn có trong view", blk and blk[0]["guard_id"] == "G13" and "Cooldown" in blk[0]["reason"])
        raw = json.dumps(doc, ensure_ascii=False)
        h.check("doc: canonical_json được (không NaN, kiểu JSON)", bool(T.canonical_json(doc)))
        h.check("doc: không email, không khoá nhạy cảm", not R.find_sensitive(doc) and "@" not in raw)
        h.check("doc: không chứa chuỗi trông như mã duyệt", not R._TOKEN_IN_TEXT_RE.search(raw),
                str(R._TOKEN_IN_TEXT_RE.findall(raw)[:3]))
        h.check("doc: cảnh báo P1 chất lượng ĐỎ tự sinh", any(a["code"] == "QUALITY_RED" and a["p"] == "P1"
                                                              for a in doc["alerts"]))
        cw = doc["quality"].get("cohort_week") or {}
        h.check("doc: ghi tuần cohort của verdict chất lượng + lịch kéo tuần",
                cw.get("start") == "2026-10-26" and cw.get("end") == "2026-11-01" and cw.get("cadence") == "weekly"
                and cw.get("pull") == "thứ Năm 13:45", str(cw))
        cwl = R.cohort_week_line(doc["quality"]) or ""
        h.check("câu tuần cohort cho báo cáo/email", "26/10–01/11/2026" in cwl and "1 lần/tuần" in cwl, cwl)
        h.check("doc: camp đóng băng gồm plan.frozen + sổ", {c["campaign_id"] for c in doc["campaigns"] if c["frozen"]}
                == {"502", "503"})
        c2 = next(c for c in doc["cells"] if c["cell"] == C2)
        h.check("doc: ô có trần AUTO = hệ số policy × KPI + install kế hoạch",
                abs(c2["auto_ceiling_cpi"] - 9.0) < 1e-9 and abs(c2["installs_plan_mtd"] - 250.0) < 1e-9
                and c2["regime"] == "REPAIR" and c2["mode"] == "APPROVE")
        h.check("doc: MDE theo camp", len(doc["mde"]) == 3 and doc["mde"][0]["mde_rel"] is not None)
        fu = doc["followups"]
        h.check("doc: bảng theo dõi có action cũ tới mốc + phán quyết watch",
                len(fu) == 1 and fu[0]["verdict"] == "GIỮ" and "CPI7" in fu[0]["target"], str(fu))
        h.check("doc: không phải chế độ chỉ đề xuất", doc["report_only"] is False)
        bad_in = sample_inputs()
        bad_in["run"] = T.RunContext(run_id="x", product=fakes.FAKE_OTHER_CODE, slot=T.RunSlot.MAIN, now=NOW,
                                     as_of=AS_OF, is_runner=True, dry_run=False)
        h.raises("doc: lệch sản phẩm ctx/run → ConfigError", T.ConfigError, R.build_decisions, **bad_in)
        leak = dict(doc)
        leak["mode"] = dict(doc["mode"], reasons=["liên hệ pic@example.test"])
        h.raises("write_decisions: chặn email trong JSON", T.DataError, R.write_decisions, leak)

        # ---- đường dẫn + ghi decisions
        p = R.write_decisions(doc)
        exp_dir = fr.product_dir(CODE) / "Audited" / T.AUDIT_AREA / "decisions"
        h.check("decisions: đúng thư mục + tên", p.parent.resolve() == exp_dir.resolve()
                and p.name == f"{CODE}_uac-autopilot_decisions_{AS_OF:%Y%m%d}_MAIN.json", str(p))
        h.check("decisions: decisions_path khớp", R.decisions_path(CODE, sample_inputs()["run"]) == p)
        h.check("decisions: đọc lại bằng nhau", json.loads(p.read_text(encoding="utf-8")) == json.loads(json.dumps(doc)))
        rp = R.report_path(CODE, AS_OF)
        h.check("report_path: Reports/UA/uac-autopilot/<năm>/all_ua_googleads_<ngày>_uac-autopilot-daily_<tháng>.md",
                rp.resolve() == (fr.product_dir(CODE) / "Reports" / "UA" / T.AUDIT_AREA / "2026"
                                 / "all_ua_googleads_20261106_uac-autopilot-daily_2026-11.md").resolve(), str(rp))

        # ---- diễn giải: runner giả
        dirty = json.loads(json.dumps(doc))
        dirty["mode"]["reasons"].append(f"mã {TOKEN_LEAK}")
        dirty["hoan_tokens"] = {"GA-ZZ-1": TOKEN_EXEC}
        dirty["campaigns"][0]["name"] = "camp pic@example.test"
        fake = FakeClaude("ok", NARR_OK)
        nar = R.narrative(dirty, runner=fake)
        h.check("narrative: runner giả trả markdown", bool(nar) and "Chẩn đoán nguyên nhân" in nar, str(R.last_narrative_error))
        h.check("narrative: thư mục tạm CHỈ có decisions JSON lúc gọi", fake.cwd_files == ["decisions.json"], str(fake.cwd_files))
        h.check("narrative: đầu vào LLM không có mã duyệt / email / khoá token",
                TOKEN_LEAK not in fake.payload and TOKEN_EXEC not in fake.payload and "@example.test" not in fake.payload
                and "hoan_tokens" not in fake.payload)
        argv = fake.argv
        allowed = argv[argv.index("--allowedTools") + 1: argv.index("--disallowedTools")]
        h.check("narrative: chỉ Read + Write(tmp/uac_autopilot/**), cấm Bash",
                allowed == ["Read", "Write(tmp/uac_autopilot/**)"] and "Bash" in argv[argv.index("--disallowedTools"):]
                and argv[argv.index("--tools") + 1] == "Read,Write" and "acceptEdits" not in argv
                and "bypassPermissions" not in argv)
        h.check("narrative: lọc dòng lệnh duyệt + email + hạ cấp tiêu đề",
                TOKEN_LEAK not in nar and "pic@example.test" not in nar and "DUYET" not in nar
                and "#### Chẩn đoán" in nar and "\n## " not in nar)
        for mode_ in ("timeout", "fail", "boom", "noout"):
            h.check(f"narrative: runner {mode_} → None, không ném", R.narrative(doc, runner=FakeClaude(mode_), timeout_s=5) is None
                    and R.last_narrative_error)
        h.check("narrative: không có lệnh claude → None", R.narrative(doc, claude_bin="claude-khong-ton-tai-xyz") is None)

        # ---- báo cáo .md + cổng hình thức
        md_engine = R.render_markdown(doc, None)
        h.check("md: không diễn giải vẫn ra bản số của engine", "Lượt này không có diễn giải của Claude" in md_engine
                and "## 2. Bảng số theo ô" in md_engine)
        bl = _lint_blocking(R, rp, md_engine)
        h.check("md: bản engine qua report_lint (không lỗi chặn)", not bl, str(bl[:2]))
        md_nar = R.render_markdown(doc, nar)
        bl = _lint_blocking(R, rp, md_nar)
        h.check("md: bản có diễn giải qua report_lint", not bl, str(bl[:2]))
        h.check("md: Chốt là mục H2 đầu tiên", md_nar.split("\n## ", 1)[1].startswith("0. Chốt"))
        h.check("md: không có mã duyệt / email", TOKEN_LEAK not in md_nar and "@" not in md_nar)
        wp = R.write_report(doc, md_nar)
        h.check("write_report: ghi đúng report_path", wp == rp and wp.read_text(encoding="utf-8") == md_nar)
        md_bad = R.render_markdown(doc, "- CPI tăng mạnh ở camp 503, nghiêm trọng.\n- thêm một dòng để đủ độ dài.")
        wp2 = R.write_report(doc, md_bad)
        txt2 = wp2.read_text(encoding="utf-8")
        h.check("write_report: diễn giải phạm từ cấm → bị loại, bản engine vẫn ghi",
                "tăng mạnh" not in txt2 and "bị loại vì không qua cổng hình thức" in txt2 and "## 2. Bảng số" in txt2)
        h.check("md: report_lint CLI cũng không báo FAIL", _cli_lint_ok(fr.root, wp2))

        # ---- P0.5 chỉ đề xuất + theo dõi đề xuất cũ từ decisions JSON trước
        yday = AS_OF - timedelta(days=1)
        old = R.build_decisions(**sample_inputs(report_only=True, as_of=yday))
        # đề xuất hôm qua có mốc rà = hôm nay
        for v in old["actions"]["shadow"]:
            v["review_date"] = AS_OF.isoformat()
            v["expectation"]["review_date"] = AS_OF.isoformat()
        R.write_decisions(old)
        ro = R.build_decisions(**sample_inputs(report_only=True))
        h.check("P0.5: report_only + đề xuất ĐX-nn ở bucket shadow",
                ro["report_only"] and [v["display_id"] for v in ro["actions"]["shadow"]] == ["ĐX-01", "ĐX-02"]
                and all(v["action_id"] is None for v in ro["actions"]["shadow"]))
        h.check("P0.5: không có bucket đã chạy", not ro["actions"]["executed"] and not ro["actions"]["pending_veto"])
        h.check("P0.5: lý do chế độ nêu chưa kích hoạt + dry_run",
                any("chưa kích hoạt" in r for r in ro["mode"]["reasons"]) and any("dry_run" in r for r in ro["mode"]["reasons"]))
        fu = ro["followups"]
        h.check("P0.5: theo dõi đề xuất hôm qua bằng số hôm nay",
                len(fu) == 2 and all("đề xuất chưa chạy" in f["verdict"] for f in fu)
                and any(f["result"].startswith("CPI7") for f in fu), str(fu))
        md_ro = R.render_markdown(ro, None)
        h.check("P0.5: báo cáo ghi rõ chỉ đề xuất", "Chế độ chỉ đề xuất" in md_ro and "Đề xuất của engine (chưa chạy)" in md_ro)
        bl = _lint_blocking(R, rp, md_ro)
        h.check("P0.5: báo cáo qua report_lint", not bl, str(bl[:2]))
        yy_dir = product.audited_dir(T.AUDIT_AREA, "decisions", code=fakes.FAKE_OTHER_CODE)
        h.check("P0.5: không đọc decisions của sản phẩm khác", not yy_dir.exists() or not any(yy_dir.iterdir()))

        # ---- SPEC v3: mục "Khung camp" + "Thử nghiệm nội dung" (§A.10, §D.8)
        v3_in = sample_inputs()
        led3 = v3_in["ledger"]
        rec = fakes.struct_created_record(campaign_id="70001", ad_group_ids=["80001"],
                                          action_id=f"GA-{CODE}-{(AS_OF - timedelta(days=2)):%Y%m%d}-03")
        led3.struct_created.append({**rec, "_ts": (NOW - timedelta(days=2)).isoformat(), "_seq": 1})
        old_rec = fakes.struct_created_record(campaign_id="70002", ad_group_ids=["80002"], action_id="GA-ZZ-20260901-01")
        led3.struct_created.append({**old_rec, "_ts": "2026-09-01T03:00:00+00:00", "_seq": 2})
        tid = f"GA-{CODE}-{AS_OF:%Y%m%d}-9001"
        from autopilot_core import testing as TSC
        led3.test_lines = [
            {"event": "TEST_REQUEST", "ts": (NOW - timedelta(hours=5)).isoformat(), "seq": 1,
             "detail": {"test_id": tid, "product": CODE, "network": "GG", "market": "M1", "requester": "ZzLead1",
                        "source": "email", "request": {"theme": fakes.FAKE_KC_THEME}, "cell": C1}},
            {"event": "TEST_PLAN", "ts": (NOW - timedelta(hours=5)).isoformat(), "seq": 2,
             "detail": {"test_id": tid, "plan": {"cell": C1, "market": "M1", "split": "CAMP", "budget_total": 10140.0,
                                                 "budget_daily": 482.86, "days_planned": 21, "theme":
                                                 fakes.FAKE_KC_THEME, "end_date": "2026-11-27"},
                        "plan_sha256": "a" * 64, "confirm_expires_at": (NOW + timedelta(hours=60)).isoformat(),
                        "product": CODE}}]
        doc3 = dict(R.build_decisions(**v3_in, struct_notes=["Ô M1|android|install_quiz: cần ≥ 450/ngày"]))
        ents = (doc3.get("structure") or {}).get("entities") or []
        h.check("v3 doc: khối `structure` liệt kê thực thể máy tạo 30 ngày (kèm ngày nền tảng tự dừng, mã lệnh tạo)",
                [e["campaign_id"] for e in ents] == ["70001"] and ents[0]["end_date"] == "2026-12-06"
                and ents[0]["action_id"] == rec["action_id"] and ents[0]["status"] == "PAUSED", str(ents)[:300])
        trows = (doc3.get("testing") or {}).get("rows") or []
        h.check("v3 doc: khối `testing` mỗi test một hàng (trạng thái, cách tách, trần)",
                len(trows) == 1 and trows[0]["test_id"] == tid and trows[0]["state"] == "PLANNED"
                and trows[0]["split"] == "CAMP" and trows[0]["budget_total"] == 10140.0, str(trows)[:300])
        md3 = R.render_markdown(doc3, None)
        h.check("v3 báo cáo: có mục 'Khung camp' (tên máy, ngày tự dừng, cách HOAN) + 'Thử nghiệm nội dung'",
                "Khung camp" in md3 and rec["name"] in md3 and "2026-12-06" in md3 and "HOAN <mã lệnh tạo>" in md3
                and "Thử nghiệm nội dung" in md3 and tid in md3 and "chờ xác nhận" in md3
                and "cần ≥ 450/ngày" in md3, md3[-1500:])
        h.check("v3 báo cáo: không in mã duyệt / email trong hai mục mới", not R.find_sensitive(doc3)
                and not R._TOKEN_IN_TEXT_RE.search(json.dumps(doc3.get("structure"), ensure_ascii=False)
                                                   + json.dumps(doc3.get("testing"), ensure_ascii=False)))
        bl3 = _lint_blocking(R, rp, md3)
        h.check("v3 báo cáo: hai mục mới qua report_lint", not bl3, str(bl3[:2]))
        md0 = R.render_markdown(sample_doc(), None)
        h.check("v3 báo cáo: không có thực thể / test → câu trạng thái rõ (không bảng rỗng)",
                "Máy chưa tạo camp / ad group nào" in md0 and "Không có test key content nào" in md0)
        h.check("v3 testing lõi nạp được (plan_from_dict)", TSC.plan_from_dict is not None)

        # ---- thẻ điểm tuần
        ledger = sample_inputs()["ledger"]
        sc = R.scorecard(CODE, ledger, week_end=AS_OF)
        h.check("scorecard: tỉ lệ PIC đồng ý 1 DUYET / 1 TUCHOI", sc["pic_agree"] == {"agree": 1, "disagree": 1, "rate": 0.5})
        h.check("scorecard: độ trễ duyệt trung vị 2 giờ", abs((sc["approval_latency_h"]["median"] or -1) - 2.0) < 1e-9, str(sc["approval_latency_h"]))
        h.check("scorecard: ε theo loại bước", sc["eps_by_step"].get("daily_budget:UP", {}).get("median") == 1.6)
        h.check("scorecard: phán quyết watch đếm được", sc["verdicts"] == {"KEEP": 1})
        h.raises("scorecard: sổ sản phẩm khác → ConfigError", T.ConfigError, R.scorecard, fakes.FAKE_OTHER_CODE, ledger,
                 week_end=AS_OF)

    run_email_checks(tmp, h)
    return h.result()


def _cli_lint_ok(root: Path, path: Path) -> bool:
    """Chạy đúng CLI `scripts/report_lint.py --json` trên file đã ghi (gốc giả; cấu hình lint chép từ repo)."""
    import os
    import shutil
    cfg = root / "config" / "report_lint.json"
    if not cfg.exists():
        shutil.copyfile(_SCRIPTS.parent / "config" / "report_lint.json", cfg)
    env = dict(os.environ, CLAUDE_PROJECT_DIR=str(root), PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, str(_SCRIPTS / "report_lint.py"), "--json", str(path)], capture_output=True,
                       text=True, encoding="utf-8", env=env, timeout=60)
    try:
        out = json.loads(r.stdout)
    except ValueError:
        return False
    return r.returncode == 0 and out["summary"].get("fail_files", 1) == 0 and len(out["files"]) == 1


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    import tempfile
    with tempfile.TemporaryDirectory(prefix="uac_report_selftest_") as _t:
        res = run(Path(_t))
    for f in res.failures:
        print("  ✗", f)
    print(f"report {res.passed}/{res.total}")
    sys.exit(0 if res.passed == res.total else 1)
