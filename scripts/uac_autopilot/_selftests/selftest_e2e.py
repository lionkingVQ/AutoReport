"""Selftest nhóm e2e (integrator) — trọn một ngày của UAC Autopilot trên sản phẩm giả ZZ, offline, client Google giả.

Phủ (contract §6 + yêu cầu integrator):
1. Lượt MAIN ở SHADOW: phân tích + JSON quyết định + báo cáo .md + email dựng; KHÔNG một lời gọi Google nào,
   chạy lại cùng slot bị RUN_DONE chặn; máy không phải runner: không một dòng sổ, không thư.
2. ZZ được kích hoạt giả (control.activation + dòng CONTROL_ACTIVATE khớp 4 mã băm, commit worktree) ở APPROVE:
   lượt MAIN ra đề xuất giảm tCPA (T1, chờ duyệt) + thư [UAC-DUYET]; thư DUYET hợp lệ → lượt POLL chạy qua MỌI
   guard pha EXECUTE (thật, không vá) → executor → writer với client giả → EXECUTED, đọc lại khớp.
3. Ngày hôm sau: HOAN qua thư → action hoàn (con) qua classify + guard → EXECUTED, cha ROLLED_BACK.
4. Gốc khác: đọc lại lệch → READBACK_MISMATCH → KILL sản phẩm, không ghi sửa; lượt sau không ghi gì.
5. DUNG qua thư → sản phẩm dừng (mode OFF), lượt sau không ghi gì.
6. "Mượn số": tên file mang mã sản phẩm khác bị product.assert_owner chặn; camp app khác bị lọc.
7. Quét chữ: không mã sản phẩm thật / ID 10 số / mã tiền tệ trong scripts/uac_autopilot/** (trừ fakes + selftest).
8. CLI: plan --out (chỉ đề xuất), pull với runner tiêm (mã lỗi = kéo hỏng), install chỉ in kế hoạch (không --yes):
   Task Scheduler cho NGƯỜI DÙNG HIỆN TẠI (Interactive, không mật khẩu — D8, nhiều máy 14/11/2026).
9. (SPEC v3, gói Z) test key content đầu-cuối qua run.cycle + writer thật: TEST → phiếu → DUYET → T_OPEN (VETO,
   end_date) → camp test PAUSED → TEST_OPEN → STRUCT_ENABLE → DUNG HOAN → KILL + P1.
"""
from __future__ import annotations

import contextlib
import csv
import dataclasses
import io
import json
import re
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

AS_OF = date(2026, 11, 4)                                   # thứ Tư
NOW = datetime(2026, 11, 4, 3, 30, tzinfo=timezone.utc)     # 10:30 giờ Etc/GMT-7
AS_OF2 = date(2026, 11, 5)                                  # thứ Năm
NOW2 = datetime(2026, 11, 5, 3, 40, tzinfo=timezone.utc)
COMMIT = "a" * 40
LEAD1 = f"lead1@{fakes.FAKE_DOMAIN}"
LEAD2 = f"lead2@{fakes.FAKE_DOMAIN}"


def _R():
    from uac_autopilot import run as R
    return R


def _write_user_ads(code: str, as_of: date) -> None:
    """`User Ads` BusMetrics theo ô = Σ install Google của camp được quản (để cổng CELL_USER_ADS đạt)."""
    import product
    import registry
    from uac_autopilot import config, facts
    ctx = config.product_ctx(code)
    pol = config.load_policy(code)
    ctl = config.load_control(code, ctx)
    b = facts.load_facts(ctx, ctl, pol, as_of=as_of)
    tok = {k.lower(): v for k, v in registry.platform_source_map().items()}
    for cell_id, cell in ctl.cells.items():
        per: dict[date, float] = {}
        for d in b.days:
            if d.managed and d.cell == cell_id:
                per[d.date] = per.get(d.date, 0.0) + float(d.installs or 0)
        p = (product.raw_dir("Business Metrics", code=code) / f"{as_of:%Y}"
             / f"{product.file_prefix(code)}busMetrics_{cell.market}_{tok[cell.platform.value.lower()]}_{as_of:%Y}.csv")
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["Date", "User Ads"])
            for k in sorted(per):
                w.writerow([k.isoformat(), per[k]])


def _scenario(fr: fakes.FakeRoot, as_of: date, *, long_quality: bool = True) -> None:
    """CSV Google Ads 30 ngày (không GA4). Chất lượng cấp ô (productPerf) mặc định 90 ngày để có nền 8 tuần —
    long_quality=False giữ đúng 30 ngày (chưa có nền → mọi lệnh tăng bị G17 chặn)."""
    fakes.make_scenario(fr, as_of=as_of, days=30, with_ga4=False, human_edit=False)
    if long_quality:
        fakes.write_productperf(fr, fakes.FAKE_CODE, as_of - timedelta(days=90), as_of - timedelta(days=1))
    _write_user_ads(fakes.FAKE_CODE, as_of)


def _activate(fr: fakes.FakeRoot, mode: str = "APPROVE") -> dict[str, str]:
    """Kích hoạt GIẢ trong gốc giả: control.activation = 4 mã băm tính được + dòng CONTROL_ACTIVATE (kèm commit)."""
    from uac_autopilot import config, ledger
    ctx = config.product_ctx(fakes.FAKE_CODE)
    pol = config.load_policy(fakes.FAKE_CODE)
    ctl = config.load_control(fakes.FAKE_CODE, ctx)
    h = config.computed_hashes(ctl, pol, config.load_approvers())
    raw = fakes.sample_control(mode=mode)
    raw["activation"].update(h)
    raw["activation"].update(requested_by="ZzOwner", requested_at=NOW.isoformat())
    fr.write_control(raw)
    ledger.append(fakes.FAKE_CODE, {"event": T.LedgerEvent.CONTROL_ACTIVATE.value, "product": fakes.FAKE_CODE,
                                    "actor": "human:ZzOwner", "approval": {"verb": "KICHHOAT", "by": "ZzOwner"}, **h,
                                    "detail": {"hashes": h, "commit": COMMIT}},
                  key=fakes.FAKE_SECRET_KEYS["ledger"], now=NOW - timedelta(days=1))
    return h


def _session(slot: T.RunSlot, now: datetime, **kw: Any):
    R = _R()
    base = dict(is_runner=True, host="FAKE-RUNNER", user="uacrunner", worktree=(True, COMMIT),
                bot_identities=[fakes.FAKE_BOT])
    base.update(kw)
    return R.open_session(fakes.FAKE_CODE, slot=slot, now=now, **base)


def _client() -> fakes.FakeGoogleAdsClient:
    return fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs(), clock=lambda: NOW)


def _events(sess) -> list[str]:
    return [str(x.get("event")) for x in sess.lines]


def _thread(sess) -> str:
    from uac_autopilot import approvals
    ts = sorted(approvals.thread_ids_from_lines(sess.lines))
    return ts[-1] if ts else ""


def _find(actions, cid: str, rule: T.RuleId):
    for a in actions:
        if str(a.proposal.campaign_id) == cid and a.proposal.rule_id is rule:
            return a
    return None


# ----------------------------------------------------------------------------- 1. SHADOW
def _t_shadow(h: Harness, tmp: Path) -> None:
    R = _R()
    with fakes.fake_root(tmp / "shadow", control_mode="SHADOW") as fr:
        _scenario(fr, AS_OF)
        client, box = _client(), fakes.FakeMailbox()
        sess = _session(T.RunSlot.MAIN, NOW)
        h.check("SHADOW: chưa kích hoạt → chế độ hiệu lực SHADOW", sess.mode is T.Mode.SHADOW, sess.mode.value)
        h.check("SHADOW: kích hoạt NOT_ACTIVATED", sess.activation.status is T.ActivationStatus.NOT_ACTIVATED,
                sess.activation.status.value)
        out = R.cycle(sess, client=client, mailbox=box)
        a = out.get("analysis")
        h.check("SHADOW: lượt MAIN chạy hết (có phân tích)", a is not None and a.plan is not None)
        h.check("SHADOW: KHÔNG một lời gọi Google nào (kể cả validate)", client.calls == [], str(client.kinds()))
        states = {x.state for x in (a.actions if a else [])}
        h.check("SHADOW: mọi action ở SHADOW_ONLY / MANUAL_OPEN / FORBIDDEN",
                states <= {T.ActionState.SHADOW_ONLY, T.ActionState.MANUAL_OPEN, T.ActionState.FORBIDDEN},
                str(states))
        h.check("SHADOW: có ít nhất một đề xuất ghi (để báo cáo)",
                any(x.proposal.field is not None for x in (a.actions if a else [])))
        ev = _events(sess)
        h.check("SHADOW: sổ có PROPOSED + CLASSIFIED + RUN_DONE",
                {"PROPOSED", "CLASSIFIED", "RUN_DONE"} <= set(ev), str(sorted(set(ev))))
        rep = (out.get("report") or {})
        h.check("SHADOW: báo cáo .md ghi ra cây báo cáo của ZZ",
                bool(rep.get("report")) and Path(rep["report"]).exists() and "/products/ZZ/" in
                Path(rep["report"]).as_posix(), str(rep))
        doc = json.loads(Path(rep["decisions"]).read_text(encoding="utf-8")) if rep.get("decisions") else {}
        h.check("SHADOW: JSON quyết định schema uac-decisions/1, chế độ chỉ đề xuất",
                doc.get("schema") == T.DECISIONS_SCHEMA and doc.get("report_only") is True,
                f"{doc.get('schema')} {doc.get('report_only')}")
        h.check("SHADOW: JSON quyết định không chứa email/mã", "@" not in json.dumps(doc, ensure_ascii=False))
        subj = [str(s["msg"]["Subject"]) for s in box.sent]
        daily = [x for x in subj if "UAC Autopilot" in x]
        # D5: chưa kích hoạt → máy giữ khoá TỰ gửi thư đề nghị KICHHOAT 1/2 + 2/2 (không cần khai khối activation)
        h.check("SHADOW: email ngày dựng + 'gửi' qua hộp thư GIẢ, không thư đề xuất (chỉ thêm thư KICHHOAT 1/2 + 2/2)",
                len(daily) == 1 and len(box.sent) == 3 and sum("thư 1/2" in x for x in subj) == 1
                and sum("thư 2/2" in x for x in subj) == 1, str(subj))
        dtext = next((s["msg"].get_body(preferencelist=("plain",)).get_content() for s in box.sent
                      if "UAC Autopilot" in str(s["msg"]["Subject"])), "")
        h.check("D6 thư ngày: dòng đầu ghi rõ trả lời DUNG vào hộp nào (địa chỉ thật của hộp)",
                dtext.startswith(f"Muốn dừng: trả lời DUNG {fakes.FAKE_CODE} vào hộp {fakes.FAKE_BOT}"), dtext[:200])
        sess_b = _session(T.RunSlot.MAIN, NOW + timedelta(minutes=20))
        again = R.cycle(sess_b, client=client, mailbox=box)
        h.check("SHADOW: chạy lại cùng slot trong ngày → bỏ qua nhờ RUN_DONE", again.get("skipped") is True)
        n_lines = len(sess_b.lines)
        # máy không phải runner: không sổ, không thư, không Google
        box2 = fakes.FakeMailbox()
        s_nr = _session(T.RunSlot.MAIN, NOW, is_runner=False, out_dir=tmp / "nr_out")
        h.check("máy không phải runner → dry_run, không khoá", s_nr.run.dry_run and not s_nr.keys)
        out_nr = R.cycle(s_nr, client=client, mailbox=box2)
        R.reload_ledger(sess_b)
        h.check("máy không phải runner: không thêm dòng sổ nào", len(sess_b.lines) == n_lines,
                f"{n_lines} → {len(sess_b.lines)}")
        h.check("máy không phải runner: không gửi thư, không gọi Google", not box2.sent and client.calls == [])
        h.check("máy không phải runner: báo cáo ghi vào --out", bool(out_nr.get("report"))
                and Path(out_nr["report"]["report"]).parent == tmp / "nr_out", str(out_nr.get("report")))
        # CLI plan --out (P0.5): không ghi sổ
        rc = R.main(["--product", fakes.FAKE_CODE, "plan", "--out", str(tmp / "cli_out"), "--as-of",
                     AS_OF.isoformat(), "--json"])
        files = sorted(p.name for p in (tmp / "cli_out").glob("*")) if (tmp / "cli_out").exists() else []
        h.check("CLI plan --out: mã thoát 0, có JSON + .md + email dựng",
                rc == 0 and any(f.endswith(".json") for f in files) and any(f.endswith(".md") for f in files)
                and "uac_daily.html" in files, f"rc={rc} {files}")
        R.reload_ledger(sess_b)
        h.check("CLI plan: không thêm dòng sổ", len(sess_b.lines) == n_lines)
        # kéo số: runner tiêm, mã lỗi = kéo hỏng (không chạy lệnh thật)
        calls: list[list[str]] = []

        class _P:
            def __init__(self, rc: int):
                self.returncode = rc

        def fake_runner(cmd, **kw):
            calls.append(list(cmd))
            return _P(1 if "geo_daily" in cmd else 0)

        s_pull = _session(T.RunSlot.MAIN, NOW)
        res = R.pull(s_pull, runner=fake_runner)
        n_acc = len(set(s_pull.ctx.accounts) | set(s_pull.control.accounts))
        h.check("pull: mỗi tài khoản một lượt cho 7 preset, đều --by-app", len(calls) >= 7 * n_acc and
                all("--by-app" in c for c in calls if "google_ads_pull.py" in " ".join(c)), str(len(calls)))
        h.check("pull: preset geo_daily trả mã lỗi → ghi là kéo hỏng + khoảng trống dữ liệu",
                any("geo_daily" in f for f in res["failed"]) and any(g.get("field") == "lượt kéo"
                                                                    for g in s_pull.data_gaps), str(res["failed"]))
        h.check("pull: không lệnh nào có cờ ghi Google", not any("--ap" + "ply" in c for c in calls))
        # install: chỉ in kế hoạch (không --yes); --yes mà máy khác đang giữ khoá → từ chối, không cài lịch
        s_inst = _session(T.RunSlot.ADHOC, NOW, is_runner=False)
        inst = R.install(s_inst, yes=False, register_loop=False)
        ps = "\n".join(inst["plan"]["powershell"])
        h.check("install: Task Scheduler cho NGƯỜI DÙNG HIỆN TẠI (Interactive, Limited) — không mật khẩu, không -User",
                "-LogonType Interactive" in ps and "-RunLevel Limited" in ps and "-Principal $p" in ps
                and "-Password" not in ps and "-User '" not in ps and "StartWhenAvailable" in ps
                and "-AllowStartIfOnBatteries" in ps and "-DontStopIfGoingOnBatteries" in ps, ps[:300])
        h.check("install: đủ 10 job (10:00 hằng ngày kể cả cuối tuần, poll 30', 12:00, 13:30, 18:00, chất lượng "
                "thứ Năm, asset + xuất sổ + thư tổng tuần + learning loop thứ Hai)",
                inst["plan"]["jobs"] == ["MAIN", "POLL", "AUTO_UP", "REFRESH", "PACING", "QUALITY", "ASSETS", "EXPORT",
                                         "DIGEST", "LOOP"]
                and "-At '10:00'" in ps and "-At '12:00'" in ps and "-At '13:30'" in ps and "-At '18:00'" in ps
                and "-At '17:30'" in ps and "-Daily" in ps and "-Weekly -DaysOfWeek Thursday -At '13:45'" in ps)
        h.check("install: tên task giữ như cũ (UAC Autopilot <MÃ> <JOB>)",
                inst["plan"]["tasks"][0] == f"UAC Autopilot {fakes.FAKE_CODE} MAIN", str(inst["plan"]["tasks"][:2]))
        h.check("install: có dòng crontab cho máy không phải Windows", len(inst["plan"]["crontab"]) > 5)
        h.check("install: chưa --yes thì không đăng ký", inst["registered"] is False)

        class _Deny:
            def __init__(self) -> None:
                self.calls: list[str] = []

            def status(self, *a: Any, **k: Any) -> Any:
                return type("S", (), {"ok": True, "claims": []})()

            def claim(self, net: str, code: str, **k: Any) -> Any:
                self.calls.append(f"claim {net} {code}")
                return type("C", (), {"ok": False, "action": "denied", "offline": False, "message":
                                      "TỪ CHỐI nhận khoá GG ZZ: đang ở máy KHAC/khac (ZzLead2)",
                                      "claim": {"status": "ACTIVE", "holder": {"host": "KHAC", "user": "khac"}}})()
        from autopilot_core import taskreg as _TR
        deny, fr_runner = _Deny(), _TR.FakeRunner()
        h.raises("install --yes khi máy khác đang giữ khoá → NotRunnerError, không cài lịch", T.NotRunnerError,
                 R.install, s_inst, yes=True, register_loop=False, claims_mod=deny, taskreg_runner=fr_runner,
                 platform="win32")
        h.check("install bị từ chối: đã hỏi sổ khoá, KHÔNG gọi PowerShell, không installed.json",
                deny.calls == ["claim GG ZZ"] and fr_runner.calls == []
                and not _TR.installed_path(fr.root).exists(), f"{deny.calls} {len(fr_runner.calls)}")


# ----------------------------------------------------------------------------- 2–3–5. kích hoạt, ghi, hoàn, dừng
def _t_activated(h: Harness, tmp: Path) -> None:
    R = _R()
    from uac_autopilot import approvals, guards
    with fakes.fake_root(tmp / "act", control_mode="APPROVE") as fr:
        _scenario(fr, AS_OF)
        _activate(fr, "APPROVE")
        client, box = _client(), fakes.FakeMailbox()
        sess = _session(T.RunSlot.MAIN, NOW)
        h.check("kích hoạt giả: ACTIVE, chế độ APPROVE", sess.activation.status is T.ActivationStatus.ACTIVE
                and sess.mode is T.Mode.APPROVE, f"{sess.activation.status.value} {sess.activation.mismatched} "
                                                 f"{sess.mode.value}")
        out = R.cycle(sess, client=client, mailbox=box)
        a = out["analysis"]
        h.check("kích hoạt: cổng toàn vẹn đạt (sản phẩm không GA4, `User Ads` khớp)",
                a.integrity is not None and a.integrity.passed,
                str([(c.check.value, c.detail) for c in (a.integrity.checks if a.integrity else []) if not c.ok]))
        act = _find(a.actions, "501", T.RuleId.R6_PULL_TO_CAP)
        h.check("MAIN: có đề xuất kéo tCPA 501 về trần AUTO (giảm)", act is not None
                and act.proposal.direction is T.Direction.DOWN, str([(x.proposal.campaign_id, x.proposal.rule_id.value)
                                                                     for x in a.actions]))
        if act is None:
            return
        h.check("MAIN: đề xuất giảm qua MỌI guard pha PLAN", all(g.passed for g in act.guards),
                str([(g.guard_id.value, g.reason) for g in act.guards if not g.passed]))
        h.check("MAIN: lớp T1 → chờ duyệt", act.state is T.ActionState.PENDING_APPROVAL, act.state.value)
        h.check("MAIN: chưa ghi Google (đang chờ duyệt)", client.real_writes() == [] and client.validations() == [])
        subj = [str(s["msg"]["Subject"]) for s in box.sent]
        h.check("MAIN: thư [UAC-DUYET] + email ngày đã dựng qua hộp thư giả",
                any(x.startswith("[UAC-DUYET]") for x in subj) and any("UAC Autopilot" in x for x in subj), str(subj))
        h.check("MAIN: dòng NOTIFIED lưu luồng thư", bool(_thread(sess)))
        tok = R.tokens_for(sess, [sess.ledger.actions[act.action_id]])[act.action_id]
        h.check("mã duyệt đúng dạng 10 ký tự base32", bool(T.TOKEN_RE.match(tok)))
        h.check("mã duyệt không nằm trong sổ", tok not in json.dumps(sess.lines, ensure_ascii=False))
        # thư DUYET → lượt POLL → executor (guard EXECUTE thật)
        box.add_reply(from_addr=LEAD1, text=f"DUYET {act.action_id} {tok}\n\n> trích dẫn cũ", thread_id=_thread(sess),
                      received_at=NOW + timedelta(minutes=10))
        sp = _session(T.RunSlot.POLL, NOW + timedelta(minutes=30))
        out2 = R.cycle(sp, client=client, mailbox=box)
        res = {r.action_id: r for r in out2.get("results") or []}
        r = res.get(act.action_id)
        h.check("POLL: DUYET hợp lệ → executor chạy → EXECUTED", r is not None and r.state is T.ActionState.EXECUTED,
                f"{r.state.value if r else None} {r.writer_outcome if r else ''} {r.message if r else ''}")
        h.check("POLL: đúng MỘT lệnh ghi thật, có validateOnly trước", len(client.real_writes()) == 1
                and len(client.validations()) >= 1, str(client.kinds()))
        h.check("POLL: giá trị live = giá trị đích", abs(client.value("501", "target_cpa") - float(act.proposal.after))
                < 0.01, str(client.value("501", "target_cpa")))
        ex = [x for x in sp.lines if x.get("action_id") == act.action_id and x.get("event") == "EXECUTED"]
        gl = (ex[0].get("guards") if ex else None) or []
        h.check("POLL: dòng EXECUTED mang đủ 26 guard pha EXECUTE, tất cả PASS",
                len(gl) == len(guards.EXECUTE_GUARDS) and all(g.get("outcome") == "PASS" for g in gl),
                str([(g.get("guard_id"), g.get("reason")) for g in gl if g.get("outcome") != "PASS"]))
        h.check("POLL: sổ có INTENT trước EXECUTED", _events(sp).index("INTENT") < _events(sp).index("EXECUTED")
                if "INTENT" in _events(sp) and "EXECUTED" in _events(sp) else False)
        h.check("POLL: biên nhận gửi qua hộp thư giả (có dòng HOAN)",
                any("biên nhận" in str(s["msg"]["Subject"]) for s in box.sent))
        from uac_autopilot import account_state
        cnt = account_state.counts_on([fakes.FAKE_ACCOUNT], AS_OF, tz=fakes.FAKE_TZ,
                                      key=fakes.FAKE_SECRET_KEYS["account"])
        h.check("POLL: bộ đếm cấp tài khoản +1", cnt.get(fakes.FAKE_ACCOUNT) == 1, str(cnt))
        sp2 = _session(T.RunSlot.POLL, NOW + timedelta(minutes=60))
        out3 = R.cycle(sp2, client=client, mailbox=box)
        h.check("POLL lần 2: idempotent, không ghi lần hai", len(client.real_writes()) == 1,
                str([(x.action_id, x.writer_outcome) for x in out3.get("results") or []]))

        # ---- ngày hôm sau: HOAN qua thư → action hoàn (con) → EXECUTED, cha ROLLED_BACK
        client.clock = lambda: NOW2
        _scenario(fr, AS_OF2)
        sd = _session(T.RunSlot.POLL, NOW2)
        parent = sd.ledger.actions[act.action_id]
        htok = R.tokens_for(sd, [parent], T.ApprovalVerb.HOAN).get(act.action_id, "")
        box.add_reply(from_addr=LEAD1, text=f"HOAN {act.action_id} {htok}", thread_id=_thread(sd),
                      received_at=NOW2 - timedelta(minutes=5))
        out4 = R.cycle(sd, client=client, mailbox=box)
        kids = [x for x in sd.ledger.actions.values() if x.proposal.parent_id == act.action_id]
        kid = kids[0] if kids else None
        h.check("HOAN: tạo action hoàn (con) trỏ về cha", kid is not None
                and kid.proposal.rule_id is T.RuleId.EMAIL_ROLLBACK, str([(x.action_id, x.state.value) for x in kids]))
        rk = {r.action_id: r for r in out4.get("results") or []}.get(kid.action_id if kid else "")
        h.check("HOAN: action hoàn qua guard EXECUTE → EXECUTED", rk is not None and rk.state is T.ActionState.EXECUTED,
                f"{rk.state.value if rk else None} {rk.message if rk else ''} kid={kid.state.value if kid else None}/"
                f"{kid.classification.action_class.value if kid else None} "
                f"{kid.classification.reasons if kid else ''} "
                f"res={[(x.action_id, x.writer_outcome, x.message) for x in out4.get('results') or []]} "
                f"{[(g.guard_id.value, g.reason) for g in (kid.guards if kid else []) if not g.passed]}")
        h.check("HOAN: live về lại giá trị trước", abs(client.value("501", "target_cpa")
                                                      - float(act.proposal.before)) < 0.01,
                str(client.value("501", "target_cpa")))
        R.reload_ledger(sd)
        h.check("HOAN: cha chuyển ROLLED_BACK", sd.ledger.actions[act.action_id].state is T.ActionState.ROLLED_BACK,
                sd.ledger.actions[act.action_id].state.value)
        h.check("HOAN: mã HOAN đã dùng được ghi (không dùng lại được)",
                T.sha256_hex(htok.upper()) in sd.ledger.used_tokens)

        # ---- DUNG qua thư → dừng sản phẩm
        n_writes = len(client.real_writes())
        box.add_reply(from_addr=LEAD2, text=f"DUNG {fakes.FAKE_CODE}", thread_id="thread-khac",
                      received_at=NOW2 + timedelta(minutes=10))
        ss = _session(T.RunSlot.POLL, NOW2 + timedelta(minutes=30))
        R.cycle(ss, client=client, mailbox=box)
        h.check("DUNG qua thư (kể cả ngoài luồng) → sổ có KILL, sản phẩm dừng", ss.kill.active
                and ss.kill.source == "email", f"{ss.kill}")
        h.check("DUNG → chế độ hiệu lực OFF", ss.mode is T.Mode.OFF, ss.mode.value)
        sm = _session(T.RunSlot.MAIN, NOW2 + timedelta(hours=1))
        R.cycle(sm, client=client, mailbox=box)
        h.check("sau DUNG: lượt MAIN không ghi Google", len(client.real_writes()) == n_writes)
        st = R.status_dict(sm)
        h.check("status: báo dừng + chế độ OFF", st["kill"]["active"] and st["mode_effective"] == "OFF")
        probs = R.preflight(sm)
        h.check("preflight: liệt kê lý do dừng", any("DỪNG" in p for p in probs), str(probs))


# ----------------------------------------------------------------------------- 4. đọc lại lệch
def _t_readback(h: Harness, tmp: Path) -> None:
    R = _R()
    with fakes.fake_root(tmp / "rb", control_mode="APPROVE") as fr:
        _scenario(fr, AS_OF)
        _activate(fr, "APPROVE")
        client, box = _client(), fakes.FakeMailbox()
        sess = _session(T.RunSlot.MAIN, NOW)
        a = R.cycle(sess, client=client, mailbox=box)["analysis"]
        act = _find(a.actions, "501", T.RuleId.R6_PULL_TO_CAP)
        if act is None:
            h.check("readback: có đề xuất để duyệt", False)
            return
        tok = R.tokens_for(sess, [sess.ledger.actions[act.action_id]])[act.action_id]
        box.add_reply(from_addr=LEAD1, text=f"DUYET {act.action_id} {tok}", thread_id=_thread(sess),
                      received_at=NOW + timedelta(minutes=10))
        client.drift = lambda c: c.__setitem__("tcpa", c["tcpa"] + 1_000_000)
        sp = _session(T.RunSlot.POLL, NOW + timedelta(minutes=30))
        out = R.cycle(sp, client=client, mailbox=box)
        r = {x.action_id: x for x in out.get("results") or []}.get(act.action_id)
        h.check("readback lệch → READBACK_MISMATCH", r is not None and r.state is T.ActionState.READBACK_MISMATCH,
                f"{r.state.value if r else None} {r.writer_outcome if r else ''}")
        h.check("readback lệch → KILL sản phẩm (sổ)", sp.kill.active and sp.ledger.kill.active, str(sp.kill))
        h.check("readback lệch → KHÔNG ghi sửa (đúng một lệnh ghi)", len(client.real_writes()) == 1,
                str(client.kinds()))
        h.check("readback lệch → cảnh báo P1 trong sổ", any(x.get("event") == "ALERT" for x in sp.lines))
        n = len(client.calls)
        sq = _session(T.RunSlot.POLL, NOW + timedelta(minutes=60))
        R.cycle(sq, client=client, mailbox=box)
        h.check("sau KILL: lượt sau không gọi Google", len(client.calls) == n, str(client.kinds()[n:]))


# ----------------------------------------------------------------------------- 9. hồi quy các lỗi review P0b
def _seed_applied_increase(sess, cid: str, before: float, after: float, aid: str) -> None:
    """Một lần tăng ngân sách của bot ĐÃ ÁP (PROPOSED → APPROVED → INTENT → EXECUTED) ghi vào sổ giả."""
    from uac_autopilot import ledger as L
    from uac_autopilot._selftests import selftest_approvals_exec as SA
    prop = SA._proposal(cid, T.Field.DAILY_BUDGET, before, after, rule=T.RuleId.R4_SCALE_BUDGET)
    act = SA._action(aid, prop, cls=T.ActionClass.AUTO, state=T.ActionState.PROPOSED)
    R = _R()
    ents = [L.action_entry(T.LedgerEvent.PROPOSED, act, sess.run, sess.hashes, actor="system"),
            L.action_entry(T.LedgerEvent.APPROVED, act, sess.run, sess.hashes, actor="system"),
            L.action_entry(T.LedgerEvent.INTENT, act, sess.run, sess.hashes, actor="system"),
            L.action_entry(T.LedgerEvent.EXECUTED, act, sess.run, sess.hashes, actor="system",
                           readback={"ok": True, "value": after})]
    R.append_lines(sess, ents)


def _t_fixes(h: Harness, tmp: Path) -> None:
    R = _R()
    from uac_autopilot import approvals
    # F02/F1 + nhịp TUẦN của chất lượng (LuongTD 07/11/2026): MAIN kéo Google; REFRESH không kéo; QUALITY 1 lần/tuần
    # kéo GA4 tuần cohort T2–CN vừa xong
    jobs = {j["name"]: j["args"] for j in R.SCHEDULE}
    h.check("lịch: MAIN có --pull, REFRESH không kéo, QUALITY có --pull",
            "--pull" in jobs["MAIN"] and "--pull" not in jobs["REFRESH"] and "--pull" in jobs["QUALITY"]
            and jobs["QUALITY"][:3] == ["execute", "--slot", "QUALITY"], str(jobs))
    with fakes.fake_root(tmp / "sched", control_mode="SHADOW") as fr:
        _scenario(fr, AS_OF)
        s0 = _session(T.RunSlot.REFRESH, NOW)
        plan_ = R.install_plan(fakes.FAKE_CODE, s0.policy)
        main_cmd = [x for x in plan_["powershell"] if f"{fakes.FAKE_CODE} MAIN'" in x]
        h.check("install: lệnh Task Scheduler của MAIN mang --pull", bool(main_cmd) and "--pull" in main_cmd[0],
                str(main_cmd)[:200])
        h.check("install: crontab mang --pull", any("--pull" in x for x in plan_["crontab"]))
        q_ps = [x for x in plan_["powershell"] if f"{fakes.FAKE_CODE} QUALITY'" in x]
        q_cron = [x for x in plan_["crontab"] if "QUALITY" in x]
        h.check("install: QUALITY hằng tuần thứ Năm 13:45/14:05/14:45 + crontab `45 13 * * 4`",
                len(q_ps) == 1 and "-Weekly -DaysOfWeek Thursday -At '13:45'" in q_ps[0] and "-At '14:45'" in q_ps[0]
                and "--pull" in q_ps[0] and len(q_cron) == 3 and q_cron[0].startswith("45 13 * * 4 "),
                f"{q_ps} {q_cron}")
        # W1: lượt QUALITY không chung phút với job nào khác (REFRESH 13:30/13:50/14:30, POLL mỗi 30')
        other_min = {t for j in plan_["schedule"] if j["name"] != "QUALITY" for t in j["times"]}  # POLL đã bung
        h.check("W1 lịch: POLL được bung thành từng phút (đối chiếu được)", "14:00" in other_min, str(other_min))
        q_times = [j for j in plan_["schedule"] if j["name"] == "QUALITY"][0]["times"]
        h.check("W1 lịch: phút của QUALITY không trùng REFRESH/POLL/job khác", not set(q_times) & other_min,
                f"{q_times} ∩ {sorted(set(q_times) & other_min)}")
        sched = {j["name"]: j for j in plan_["schedule"]}
        h.check("install: chỉ QUALITY + ASSETS + EXPORT + DIGEST + LOOP là hằng tuần",
                {k for k, v in sched.items() if v["weekday"] != "daily"}
                == {"QUALITY", "ASSETS", "EXPORT", "DIGEST", "LOOP"}, str(sched))
        loop_ps = [x for x in plan_["powershell"] if f"{fakes.FAKE_CODE} LOOP'" in x]
        h.check("S4 install: LOOP thứ Hai 11:20 gọi autopilot_core/loop_job.py --network GG (không phải run.py)",
                len(loop_ps) == 1 and "-DaysOfWeek Monday -At '11:20'" in loop_ps[0] and "loop_job.py" in loop_ps[0]
                and "--network GG" in loop_ps[0] and "uac_autopilot\\run.py" not in loop_ps[0].replace("/", "\\"),
                str(loop_ps)[:300])
        # U2/U3: ASSETS + DIGEST thứ Hai, phút riêng — không trùng job thứ Hai nào khác, cũng không trùng job hằng ngày
        mon = [(j["name"], t) for j in plan_["schedule"] if j["weekday"] in ("Monday", "daily") for t in j["times"]]
        mins = [t for _n, t in mon]
        h.check("lịch thứ Hai: ASSETS/EXPORT/DIGEST mỗi job một phút riêng, không trùng phút nào khác",
                all(mins.count(t) == 1 for n, t in mon if n in ("ASSETS", "EXPORT", "DIGEST"))
                and sched["ASSETS"]["times"] < sched["EXPORT"]["times"] < sched["DIGEST"]["times"]
                and max(sched["DIGEST"]["times"]) < min(sched["MAIN"]["times"]), str(mon))
        h.check("lịch: ASSETS = pull --assets, DIGEST = digest",
                jobs["ASSETS"] == ["pull", "--assets"] and jobs["DIGEST"] == ["digest"], str(jobs))
        pol_fri = dataclasses.replace(s0.policy, global_={**s0.policy.global_, "quality": {
            "cadence": "weekly", "weekly_run": {"dow": "FRI", "time": "09:00"}}})
        q_fri = [j for j in R.schedule(pol_fri) if j["name"] == "QUALITY"][0]
        h.check("lịch QUALITY đọc từ global.quality.weekly_run", q_fri["weekday"] == "Friday"
                and q_fri["times"] == ["09:00", "09:20", "10:00"], str(q_fri))
        # lệnh kéo theo slot: sản phẩm CÓ GA4 gắn camp
        s_q = _session(T.RunSlot.QUALITY, NOW)
        s_q.ctx = dataclasses.replace(s_q.ctx, ga4_dataset="fake-proj.analytics_0")
        ready = date(2026, 10, 19)                       # thứ Tư 04/11: tuần sẵn sàng = 19/10–25/10 (CN + 4 ≤ 04/11)
        cmds = [" ".join(c) for c in R.pull_commands(s_q, google=False, ga4=True)]
        prev = ready - timedelta(days=7)
        h.check("QUALITY: lệnh GA4 cho tuần vừa xong + tuần trước đó chưa có (bù tuần lỡ), không lệnh Google",
                len(cmds) == 2 and all("bq_extract.py --only uac_quality" in c for c in cmds)
                and f"--period {prev}:{prev + timedelta(days=6)}" in cmds[0]
                and f"--period {ready}:{ready + timedelta(days=6)}" in cmds[1], str(cmds))
        main_cmds = [" ".join(c) for c in R.pull_commands(s_q, google=True, ga4=False)]
        h.check("MAIN: không có lệnh GA4 nào", main_cmds and not any("uac_quality" in c for c in main_cmds))
        bf = [" ".join(c) for c in R.pull_commands(s_q, backfill=True, google=False, ga4=True)]
        want = [f"--period {ready - timedelta(days=7 * i)}:{ready - timedelta(days=7 * i - 6)}" for i in range(7, -1, -1)]
        h.check("backfill: 8 lệnh GA4, mỗi tuần T2–CN một lệnh, liên tiếp tới tuần sẵn sàng",
                len(bf) == 8 and all(w in c for w, c in zip(want, bf)), str(bf))
        fakes.write_quality_rows(fr, fakes.FAKE_CODE, fakes.default_campaign_specs(), ready,
                                 ready + timedelta(days=6))      # đủ 7 ngày, R3 có số → tuần sẵn sàng đã chín
        only_prev = [" ".join(c) for c in R.pull_commands(s_q, google=False, ga4=True)]
        h.check("W3 tuần sẵn sàng đã chín → chỉ còn bù tuần trước", len(only_prev) == 1
                and f"--period {prev}:{prev + timedelta(days=6)}" in only_prev[0], str(only_prev))
        fakes.write_quality_rows(fr, fakes.FAKE_CODE, fakes.default_campaign_specs(), prev,
                                 prev + timedelta(days=6))
        h.check("tuần đã kéo đủ + chín → không quét lại", R.pull_commands(s_q, google=False, ga4=True) == [])
        h.check("backfill bỏ tuần đã có, còn 6 lệnh",
                len(R.pull_commands(s_q, backfill=True, google=False, ga4=True)) == 6)
        # slot → nhóm kéo (cycle): MAIN chỉ Google, QUALITY chỉ GA4, REFRESH không kéo
        seen: dict[str, Any] = {}
        real_pull = R.pull

        def rec_pull(sess, **kw):
            seen[sess.run.slot.value] = (kw.get("google", True), kw.get("ga4", True))
            return {"ok": [], "failed": []}
        R.pull = rec_pull
        try:
            for slot in (T.RunSlot.MAIN, T.RunSlot.REFRESH, T.RunSlot.QUALITY):
                R.cycle(_session(slot, NOW), do_pull=True)
        finally:
            R.pull = real_pull
        h.check("cycle: MAIN kéo Google không GA4 · QUALITY kéo GA4 không Google · REFRESH không kéo",
                seen.get("MAIN") == (True, False) and seen.get("QUALITY") == (False, True) and "REFRESH" not in seen,
                str(seen))
        # ML-04: --as-of bị từ chối cho lệnh có thể ghi (không mở phiên nào)
        sink = io.StringIO()
        with contextlib.redirect_stderr(sink):
            rc = R.main(["--product", fakes.FAKE_CODE, "poll", "--as-of", AS_OF.isoformat()])
        h.check("--as-of với lệnh có thể ghi → mã 2, không chạy", rc == 2 and "--as-of" in sink.getvalue(),
                sink.getvalue()[:200])
        # F2: install không ghi file đã theo dõi khi bị từ chối / trên máy giữ khoá
        if str(_SCRIPTS / "loops") not in sys.path:
            sys.path.insert(0, str(_SCRIPTS / "loops"))
        import adapter_uac_autopilot as aua
        reg = aua.registry_path(fakes.FAKE_CODE)
        before = reg.read_bytes() if reg.exists() else None
        s_nr = _session(T.RunSlot.ADHOC, NOW, is_runner=False)
        h.raises("install --yes --takeover thiếu --reason → từ chối TRƯỚC khi ghi", T.ConfigError, R.install, s_nr,
                 yes=True, takeover=True)
        h.check("install bị từ chối: _registry.json không đổi", (reg.read_bytes() if reg.exists() else None) == before)
        s_r = _session(T.RunSlot.ADHOC, NOW)
        res = R.install(s_r, yes=False, write_loop=True)
        h.check("máy giữ khoá không ghi _registry.json (file đã theo dõi)",
                (reg.read_bytes() if reg.exists() else None) == before
                and "Máy giữ khoá sản phẩm không ghi" in str(res["loop"]), str(res["loop"]))

    # ML-03: DUNG HOAN thật sự hoàn lần tăng đã áp, KILL ghi SAU lệnh hoàn
    with fakes.fake_root(tmp / "stophoan", control_mode="APPROVE") as fr:
        _scenario(fr, AS_OF)
        _activate(fr, "APPROVE")
        client, box = _client(), fakes.FakeMailbox()
        s1 = _session(T.RunSlot.ADHOC, NOW - timedelta(hours=1))
        aid = f"GA-{fakes.FAKE_CODE}-{AS_OF:%Y%m%d}-90"
        _seed_applied_increase(s1, "501", 1500.0, 1650.0, aid)
        client.camps["501"]["budget"] = int(1650.0 * fakes.MICROS)
        R.append_lines(s1, [approvals.notified_line(fakes.FAKE_CODE, [s1.ledger.actions[aid]],
                                                    {"threadId": "thread-stop", "id": "m-1"})])
        box.add_reply(from_addr=LEAD2, text=f"DUNG HOAN {fakes.FAKE_CODE}", thread_id="thread-stop",
                      received_at=NOW - timedelta(minutes=10))
        sp = _session(T.RunSlot.POLL, NOW)
        out = R.cycle(sp, client=client, mailbox=box)
        kids = [x for x in sp.ledger.actions.values() if x.proposal.parent_id == aid]
        res = {r.action_id: r for r in out.get("results") or []}
        rk = res.get(kids[0].action_id) if kids else None
        h.check("DUNG HOAN: lệnh hoàn STOP_ROLLBACK → EXECUTED", rk is not None and rk.state is T.ActionState.EXECUTED,
                f"{[(x.action_id, x.state.value, x.proposal.rule_id.value) for x in kids]} "
                f"{[(r.action_id, r.writer_outcome, r.message) for r in out.get('results') or []]}")
        h.check("DUNG HOAN: ngân sách live về lại giá trị trước", abs(client.value("501", "daily_budget") - 1500.0)
                < 0.01, str(client.value("501", "daily_budget")))
        evs = _events(sp)
        kill_i = max((i for i, e in enumerate(evs) if e == "KILL"), default=-1)
        ex_i = max((i for i, x in enumerate(sp.lines) if x.get("event") == "EXECUTED"
                    and kids and x.get("action_id") == kids[0].action_id), default=-1)
        h.check("DUNG HOAN: KILL được ghi, SAU dòng EXECUTED của lệnh hoàn", 0 <= ex_i < kill_i, f"{ex_i} {kill_i}")
        h.check("DUNG HOAN: sản phẩm đang dừng", sp.kill.active and sp.mode is T.Mode.OFF, f"{sp.kill} {sp.mode}")
        # khôi phục: dòng lệnh hoàn STOP_ROLLBACK mang mã thư mà sổ không có KILL của thư đó → ghi KILL
        mid = "f" * 64
        R.append_lines(sp, [{"event": T.LedgerEvent.RESUME.value, "actor": "human:ZzLead2",
                             "detail": {"scope": fakes.FAKE_CODE, "by": "ZzLead2"}}])
        R.append_lines(sp, [{"event": T.LedgerEvent.PROPOSED.value, "rule_id": T.RuleId.STOP_ROLLBACK.value,
                             "actor": "human:ZzLead2", "approval": {"verb": "DUNG_HOAN", "by": "ZzLead2",
                                                                     "message_id_sha256": mid}}])
        h.check("sau RESUME: không dừng", not sp.kill.active, str(sp.kill))
        R.recover_stop_kills(sp)
        h.check("khôi phục DUNG HOAN dở dang → KILL được ghi lại", sp.kill.active, str(sp.kill))

    # F03: mCPI của bước tăng ngân sách gần nhất được gắn vào chỉ số camp (R4 nhiều bước / R8 / phong bì đọc được)
    with fakes.fake_root(tmp / "mcpi", control_mode="SHADOW") as fr:
        _scenario(fr, AS_OF)
        s8 = _session(T.RunSlot.ADHOC, NOW - timedelta(days=8))
        _seed_applied_increase(s8, "502", 250.0, 300.0, f"GA-{fakes.FAKE_CODE}-{(AS_OF - timedelta(days=8)):%Y%m%d}-01")
        sa = _session(T.RunSlot.ADHOC, NOW)
        an = R.analyze(sa)
        m502 = an.metrics.get("502")
        h.check("analyze: camp có bước tăng ngân sách 8 ngày trước → m.mcpi được tính",
                m502 is not None and m502.mcpi is not None,
                f"{m502.mcpi if m502 else None} notes={[n for n in sa.notes if 'mCPI' in n or 'CPR3' in n]}")
        h.check("analyze: không lỗi khi gắn mCPI/CPR3/thang ép",
                not any(("mCPI" in n or "CPR3" in n) and "Không tính" in n for n in sa.notes), str(sa.notes))

    # ML-07: hết cửa sổ phủ quyết nhưng CHƯA báo → không tự duyệt; đã báo → hạn tính từ lúc báo
    with fakes.fake_root(tmp / "veto", control_mode="AUTO") as fr:
        _scenario(fr, AS_OF)
        _activate(fr, "AUTO")
        sv = _session(T.RunSlot.ADHOC, NOW)
        from uac_autopilot import ledger as L
        from uac_autopilot._selftests import selftest_approvals_exec as SA
        vid = f"GA-{fakes.FAKE_CODE}-{AS_OF:%Y%m%d}-91"
        act = SA._action(vid, SA._proposal("502", T.Field.DAILY_BUDGET, 250.0, 300.0), cls=T.ActionClass.AUTO,
                         state=T.ActionState.PENDING_VETO)
        act.veto_deadline = (NOW + timedelta(minutes=120)).isoformat()
        act.created_at = NOW.isoformat()
        R.append_lines(sv, [L.action_entry(T.LedgerEvent.PROPOSED, act, sv.run, sv.hashes, actor="system",
                                           state=T.ActionState.PENDING_VETO.value)])
        later = _session(T.RunSlot.AUTO_UP, NOW + timedelta(hours=3))
        R.promote_vetoed(later)
        h.check("phủ quyết: chưa có thư báo → KHÔNG tự duyệt",
                later.ledger.actions[vid].state is T.ActionState.PENDING_VETO, later.ledger.actions[vid].state.value)
        R.append_lines(later, [approvals.notified_line(fakes.FAKE_CODE, [later.ledger.actions[vid]], {})])
        R.promote_vetoed(later)
        h.check("phủ quyết: vừa báo → chờ đủ cửa sổ tính từ lúc báo",
                later.ledger.actions[vid].state is T.ActionState.PENDING_VETO, later.ledger.actions[vid].state.value)
        much_later = _session(T.RunSlot.AUTO_UP, NOW + timedelta(hours=5, minutes=5))
        R.promote_vetoed(much_later)
        h.check("phủ quyết: đủ cửa sổ sau khi báo → APPROVED",
                much_later.ledger.actions[vid].state is T.ActionState.APPROVED,
                much_later.ledger.actions[vid].state.value)


# ----------------------------------------------------------------------------- 6. mượn số
def _t_borrowing(h: Harness, tmp: Path) -> None:
    import product
    R = _R()
    from uac_autopilot import report
    with fakes.fake_root(tmp / "nobase", control_mode="APPROVE") as fr:
        _scenario(fr, AS_OF, long_quality=False)
        _activate(fr, "APPROVE")
        sess = _session(T.RunSlot.MAIN, NOW)
        a = R.analyze(sess)
        cq = {k: v.state for k, v in a.quality.items() if k.startswith("cell:")}
        h.check("chỉ 30 ngày chất lượng → ô CHƯA CÓ NỀN", cq and all(s is T.QualityState.NO_BASELINE
                                                                   for s in cq.values()), str(cq))
        ups = [x for x in a.actions if x.proposal.field is not None and x.proposal.is_increase]
        live = {T.ActionState.PENDING_APPROVAL, T.ActionState.PENDING_VETO, T.ActionState.APPROVED}
        h.check("chưa có nền chất lượng → không lệnh tăng nào vào hàng duyệt/chạy (policy + G17)",
                not any(x.state in live for x in ups), str([(x.action_id, x.state.value) for x in ups]))
    with fakes.fake_root(tmp / "borrow", control_mode="SHADOW") as fr:
        _scenario(fr, AS_OF)
        other = fr.gads_dir(fakes.FAKE_CODE) / f"google_ads_campaign_daily_{fakes.FAKE_ACCOUNT}_" \
                                                f"{fakes.FAKE_OTHER_CODE}_2026-10-01_2026-11-03.csv"
        h.raises("assert_owner chặn file mang mã sản phẩm khác trong nhà ZZ", product.ProductError,
                 product.assert_owner, other, code=fakes.FAKE_CODE)
        other.write_text("x\n", encoding="utf-8")
        sess = _session(T.RunSlot.ADHOC, NOW, is_runner=False)
        a = R.analyze(sess)
        h.check("facts bỏ file mang mã sản phẩm khác (không đọc số của YY)", a.bundle is not None and not any(
            "_YY_" in s for src in a.bundle.sources.values() for s in src), str(a.bundle.sources if a.bundle else ""))
        h.check("camp app khác (601) bị lọc khỏi số của ZZ", "601" not in a.metrics, str(sorted(a.metrics)))
        h.raises("đường dẫn quyết định của sản phẩm khác → lỗi", T.ConfigError, report.decisions_path,
                 fakes.FAKE_OTHER_CODE, sess.run)
        h.raises("sản phẩm chưa bật autopilot → lỗi rõ, không lùi", T.ConfigError, R.open_session,
                 fakes.FAKE_OTHER_CODE, now=NOW, is_runner=False)


# ----------------------------------------------------------------------------- 7. quét chữ
def _t_grep(h: Harness, tmp: Path) -> None:
    pkg = Path(__file__).resolve().parents[1]
    real = fakes.REAL_ROOT
    codes: set[str] = set()
    try:
        codes = set((json.loads((real / "config" / "projects.json").read_text(encoding="utf-8"))
                     .get("projects") or {}).keys())
    except Exception:  # noqa: BLE001
        pass
    currencies: set[str] = {"VND", "USD", "JPY", "TWD", "IDR", "KRW", "THB", "EUR", "CNY", "PHP", "INR"}
    try:
        pol = json.loads((real / "config" / T.POLICY_FILE_NAME).read_text(encoding="utf-8"))
        currencies |= set(((pol.get("_default") or {}).get("rounding") or {}).keys())
    except Exception:  # noqa: BLE001
        pass
    files = [p for p in pkg.rglob("*.py") if "_selftests" not in p.parts and p.name != "fakes.py"
             and "__pycache__" not in p.parts]
    h.check("quét chữ: có file engine để quét", len(files) >= 15, str(len(files)))
    bad_code, bad_id, bad_cur = [], [], []
    rx_code = re.compile(r"""["']([A-Z0-9]{2,4})["']""")
    rx_id = re.compile(r"(?<![\w.])\d{10}(?![\w.])")
    for f in files:
        text = f.read_text(encoding="utf-8")
        for m in rx_code.finditer(text):
            tok = m.group(1)
            if tok in codes and tok not in {"ALL"}:
                bad_code.append(f"{f.name}:{tok}")
            if tok in currencies:
                bad_cur.append(f"{f.name}:{tok}")
        for m in rx_id.finditer(text):
            bad_id.append(f"{f.name}:{m.group(0)}")
    h.check("quét chữ: không mã sản phẩm thật trong chuỗi của engine", not bad_code, str(bad_code[:5]))
    h.check("quét chữ: không ID 10 số (tài khoản) trong engine", not bad_id, str(bad_id[:5]))
    h.check("quét chữ: không mã tiền tệ cố định trong engine", not bad_cur, str(bad_cur[:5]))
    h.check("quét chữ: đã nạp danh sách mã sản phẩm thật để đối chiếu", len(codes) >= 2, str(len(codes)))


# ----------------------------------------------------------------------------- lệnh tay mã 6 số + xuất sổ tuần
_EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def manual_code_from(box: fakes.FakeMailbox) -> tuple[str, str]:
    body = box.sent[-1]["msg"].get_body(preferencelist=("plain",)).get_content() if box.sent else ""
    m = re.search(r"Mã xác nhận[^:]*:\s*(\d{6})", body)
    return (m.group(1) if m else ""), body


def _t_manual_export(h: Harness, tmp: Path) -> None:
    """Phát mã ở đây; writer nhận mã (in-process, client giả) được thử trong selftest của chính writer (ca 62) —
    file test của gói không gọi writer trực tiếp (google_ads_write_guard)."""
    R = _R()
    from uac_autopilot import approvals as A
    from uac_autopilot import ledger as L
    with fakes.fake_root(tmp / "manual", control_mode="SHADOW"):
        sess = _session(T.RunSlot.ADHOC, NOW)
        box = fakes.FakeMailbox()
        res = R.manual_confirm(sess, campaign_id="502", field="daily_budget", after="270", expect_before="250",
                               by="ZzLead1", reason="tăng tay thử", mailbox=box)
        h.check("manual-confirm: đúng MỘT thư, chỉ tới email của chính người ra lệnh, không cc",
                len(box.sent) == 1 and str(box.sent[0]["msg"]["To"]) == LEAD1 and not box.sent[0]["msg"]["Cc"],
                str([(s["msg"]["To"], s["msg"]["Cc"]) for s in box.sent]))
        code6, body = manual_code_from(box)
        h.check("manual-confirm: thư mang mã 6 số + camp + trước → sau", bool(code6) and "502" in body, body[:300])
        R.reload_ledger(sess)
        mo = [x for x in sess.lines if x.get("event") == "MANUAL_ORDER"]
        dump = json.dumps(sess.lines, ensure_ascii=False) + json.dumps(res, ensure_ascii=False)
        h.check("manual-confirm: dòng MANUAL_ORDER (handle, camp, trường, trước → sau), không mã, không email",
                len(mo) == 1 and mo[0]["campaign_id"] == "502" and mo[0]["field"] == "daily_budget"
                and mo[0]["before"] == 250.0 and mo[0]["after"] == 270.0 and mo[0]["actor"] == "human:ZzLead1"
                and code6 not in dump and not _EMAIL_RE.search(dump), str(mo)[:300])
        h.check("manual-confirm: kết quả trả về không chứa mã", "code" not in " ".join(res) and code6 not in str(res))
        # bên kiểm dựng yêu cầu như writer (số thực từ dòng lệnh, tài khoản đã phân giải) → khớp mã
        key = fakes.FAKE_SECRET_KEYS["approval"]

        det = (mo[0].get("detail") if mo else None) or {}

        def verify(c6: str, at: datetime, handle: str = "ZzLead1") -> bool:
            req = A.manual_write_request(product=fakes.FAKE_CODE, customer_id=fakes.FAKE_ACCOUNT, campaign_id="502",
                                         field="daily_budget", after=270.0, expect_before=250.0, handle=handle)
            return A.verify_manual_confirm(c6, handle, req, key, now=at, issued_minute=det.get("issued_minute"),
                                           nonce=det.get("nonce"))

        h.check("manual-confirm: dòng phát mã mang phút phát + nonce (không mang mã)",
                isinstance(det.get("issued_minute"), int) and len(str(det.get("nonce") or "")) == 32
                and code6 not in json.dumps(det))

        h.check("lệnh tay: mã khớp yêu cầu dựng phía writer trong 30 phút", verify(code6, NOW + timedelta(minutes=5)))
        h.check("lệnh tay: sau 31 phút → hết hạn", not verify(code6, NOW + timedelta(minutes=31)))
        h.check("lệnh tay: người khác dùng mã → không khớp", not verify(code6, NOW + timedelta(minutes=5), "ZzLead2"))
        h.raises("manual-confirm: người ngoài danh bạ → từ chối", T.ConfigError, R.manual_confirm, sess,
                 campaign_id="502", field="daily_budget", after="270", expect_before="250", by="NguoiLa",
                 mailbox=box)
        s_nr = _session(T.RunSlot.ADHOC, NOW, is_runner=False)
        h.raises("manual-confirm: máy không phải runner → NotRunnerError", T.NotRunnerError, R.manual_confirm, s_nr,
                 campaign_id="502", field="daily_budget", after="270", expect_before="250", by="ZzLead1",
                 mailbox=box)
        h.raises("manual-confirm: camp ngoài danh sách camp được quản của control → từ chối", T.ConfigError,
                 R.manual_confirm, sess, campaign_id="509", field="daily_budget", after="270", expect_before="250",
                 by="ZzLead1", mailbox=box)
        # ghi dòng phát mã lỗi → không thư nào mang mã (dòng sổ ghi TRƯỚC thư)
        orig_append = R.append_lines

        def _broken_append(*a: Any, **k: Any) -> Any:
            raise T.LedgerError("giả lập sổ hỏng")

        R.append_lines = _broken_append
        try:
            h.raises("manual-confirm: ghi sổ lỗi → ném lỗi", T.LedgerError, R.manual_confirm, sess, campaign_id="502",
                     field="daily_budget", after="270", expect_before="250", by="ZzLead1", mailbox=box)
        finally:
            R.append_lines = orig_append
        h.check("manual-confirm: không gửi thêm thư khi bị từ chối / ghi sổ lỗi", len(box.sent) == 1)

        # ---- xuất sổ đã làm sạch (F5)
        a_line = {"event": T.LedgerEvent.APPROVED.value, "product": fakes.FAKE_CODE, "action_id": "GA-ZZ-20261104-01",
                  "campaign_id": "501", "field": "target_cpa", "before": 9.5, "after": 9.0, "state": "APPROVED",
                  "actor": "human:ZzLead1",
                  "approval": {"verb": "DUYET", "by": "ZzLead1", "header_sha256": "h" * 64,
                               "message_id_sha256": "m" * 64, "token_sha256": "t" * 64},
                  "detail": {"proposal": {"direction": "DOWN"}, "header_raw_path": "evidence/x.eml"}}
        L.append(fakes.FAKE_CODE, a_line, key=fakes.FAKE_SECRET_KEYS["ledger"], now=NOW)
        paths = R.export_ledger(sess, month=None)
        h.check("export: mặc định tháng trước + tháng này", [Path(p).stem[-7:] for p in paths] == ["2026-10", "2026-11"],
                str(paths))
        txt = "".join(Path(p).read_text(encoding="utf-8") for p in paths if Path(p).exists())
        h.check("export: có dòng action, KHÔNG email / mã / băm header / chi tiết nội bộ",
                "GA-ZZ-20261104-01" in txt and not _EMAIL_RE.search(txt) and "token" not in txt
                and "header_sha256" not in txt and "message_id" not in txt and "evidence" not in txt
                and (not code6 or code6 not in txt), txt[:300])
        h.raises("export: máy không giữ khoá → NotRunnerError", T.NotRunnerError, R.export_ledger, s_nr)
        sink = io.StringIO()
        with contextlib.redirect_stderr(sink):
            rc = R.main(["--product", fakes.FAKE_CODE, "export"])
        h.check("CLI export ở máy không giữ khoá (gốc giả không có machine.json) → mã 2, báo rõ, không ghi", rc == 2
                and "GIỮ KHOÁ" in sink.getvalue() and "machine.json" in sink.getvalue(), sink.getvalue()[:200])

        # ---- lịch: job xuất sổ thứ Hai, trước MAIN
        jobs = {j["name"]: j for j in R.SCHEDULE}
        exp = jobs.get("EXPORT") or {}
        h.check("lịch: EXPORT thứ Hai, trước MAIN, gọi `export`", exp.get("weekday") == "Monday"
                and exp.get("args") == ["export"] and min(exp.get("times") or ["99:99"]) < min(jobs["MAIN"]["times"]),
                str(exp))
        plan_ = R.install_plan(fakes.FAKE_CODE, sess.policy)
        ps = [x for x in plan_["powershell"] if f"{fakes.FAKE_CODE} EXPORT'" in x]
        cron = [x for x in plan_["crontab"] if x.endswith(" export")]
        h.check("install: Task Scheduler hằng tuần thứ Hai 09:30 + crontab `30 9 * * 1`",
                len(ps) == 1 and "-Weekly -DaysOfWeek Monday -At '09:30'" in ps[0] and len(cron) == 1
                and cron[0].startswith("30 9 * * 1 "), f"{ps} {cron}")


def _t_weekly(h: Harness, tmp: Path) -> None:
    """Hồi quy review nhịp tuần: W1 (mã action trùng giữa hai lượt cùng phút), W3 (lượt QUALITY kéo hỏng phải thử
    lại + bù tuần lỡ), W6 (R3 của cohort CN trống / = 0 → tuần chưa chín, kéo lại)."""
    R = _R()
    from uac_autopilot import ledger as L
    from uac_autopilot import quality as Q
    from uac_autopilot._selftests import selftest_approvals_exec as SA
    now_q = datetime(2026, 11, 12, 6, 45, tzinfo=timezone.utc)        # thứ Năm 12/11 13:45 giờ Etc/GMT-7
    specs = fakes.default_campaign_specs()

    class _RC:
        def __init__(self, rc: int):
            self.returncode = rc

    with fakes.fake_root(tmp / "w3", control_mode="SHADOW") as fr:
        _scenario(fr, now_q.date())

        def q_sess(now: datetime):
            s = _session(T.RunSlot.QUALITY, now)
            s.ctx = dataclasses.replace(s.ctx, ga4_dataset="fake-proj.analytics_0")
            return s
        calls: list[list[str]] = []

        def failing(c, **kw):
            calls.append(list(c))
            return _RC(1)
        o1 = R.cycle(q_sess(now_q), do_pull=True, pull_runner=failing)
        h.check("W3 kéo GA4 hỏng → KHÔNG ghi RUN_DONE, báo tuần còn thiếu",
                not R.already_done(q_sess(now_q)) and o1.get("quality_pending") == ["2026-10-26", "2026-11-02"],
                str(o1.get("quality_pending")))
        n = len(calls)
        o2 = R.cycle(q_sess(now_q + timedelta(minutes=20)), do_pull=True, pull_runner=failing)
        h.check("W3 lượt thử lại 14:05 không bị bỏ qua và kéo lại", not o2["skipped"] and len(calls) > n,
                f"{o2['skipped']} {len(calls) - n}")
        h.check("W3 thứ Năm sau: bù tuần 02/11 lỡ kéo + tuần 09/11",
                R.quality_weeks_to_pull(q_sess(now_q + timedelta(days=7))) == [date(2026, 11, 2), date(2026, 11, 9)])

        def ok_runner(c, **kw):
            a_, b_ = c[c.index("--period") + 1].split(":")
            fakes.write_quality_rows(fr, fakes.FAKE_CODE, specs, date.fromisoformat(a_), date.fromisoformat(b_))
            return _RC(0)
        o3 = R.cycle(q_sess(now_q + timedelta(minutes=60)), do_pull=True, pull_runner=ok_runner)
        h.check("W3 kéo được + tuần chín → RUN_DONE (lượt sau cùng ngày bỏ qua)",
                not o3.get("quality_pending") and R.already_done(q_sess(now_q + timedelta(minutes=61))),
                str(o3.get("quality_pending")))
        # W6: R3 của cohort CN trống (chạy sớm) hoặc = 0 ở ngày đông người (bảng CN + 3 về trễ) → tuần chưa chín
        wk = date(2026, 11, 2)
        sun = wk + timedelta(days=6)
        rows = Q.load_quality_rows(fakes.FAKE_CODE, wk, sun)
        h.check("W6 tuần đủ 7 ngày + R3 có số → chín", T.quality_week_mature(rows, wk))
        nul = [dataclasses.replace(r, r3_users=None) if r.cohort_date == sun else r for r in rows]
        zer = [dataclasses.replace(r, r3_users=0) if r.cohort_date == sun else r for r in rows]
        tiny = [dataclasses.replace(r, n=2, r3_users=0) if r.cohort_date == sun else r for r in rows]
        h.check("W6 R3 cohort CN trống → chưa chín", not T.quality_week_mature(nul, wk))
        h.check("W6 R3 cohort CN = 0 ở ngày đông người → chưa chín (bảng event thiếu)",
                not T.quality_week_mature(zer, wk))
        h.check("W6 R3 = 0 ở ngày rất ít người → vẫn chín (số thật được)", T.quality_week_mature(tiny, wk))
        h.check("W6 cổng: tuần sẵn sàng R3 CN trống → không chấm tuần đó (lùi về tuần bắt buộc)",
                T.quality_verdict_week(date(2026, 11, 12), nul)[0] == date(2026, 10, 26))

    # W1: hai lượt cùng ảnh chụp sổ (REFRESH ghi + thực thi trước; QUALITY ghi sau) → không trùng mã action
    with fakes.fake_root(tmp / "w1", control_mode="SHADOW") as fr:
        _scenario(fr, now_q.date())
        s_ref = _session(T.RunSlot.REFRESH, now_q)
        s_q = _session(T.RunSlot.QUALITY, now_q)
        aid = L.next_action_id(fakes.FAKE_CODE, now_q.date(), s_q.ledger)
        h.check("W1 hai lượt cùng ảnh chụp sổ cấp cùng một mã",
                aid == L.next_action_id(fakes.FAKE_CODE, now_q.date(), s_ref.ledger))
        _seed_applied_increase(s_ref, "501", 1500.0, 1200.0, aid)    # REFRESH: đề xuất + áp lệnh trên camp 501
        a_q = R.analyze(s_q)
        a_q.actions = [SA._action(aid, SA._proposal("502", T.Field.DAILY_BUDGET, 1000.0, 800.0,
                                                    rule=T.RuleId.R2_QUALITY_ROLLBACK),
                                  state=T.ActionState.PROPOSED)]
        R.record_plan(s_q, a_q)
        st = L.load_state(fakes.FAKE_CODE, key=fakes.FAKE_SECRET_KEYS["ledger"], now=now_q, policy=s_q.policy)
        first = st.actions.get(aid)
        mine = [x for x in st.actions.values() if str(x.proposal.campaign_id) == "502"
                and x.proposal.rule_id is T.RuleId.R2_QUALITY_ROLLBACK]
        h.check("W1 lệnh đã áp của REFRESH giữ nguyên mã + lịch sử (camp 501, đã chạy)",
                first is not None and str(first.proposal.campaign_id) == "501" and first.executed_at is not None,
                str(first.proposal.campaign_id if first else None))
        h.check("W1 đề xuất của QUALITY được cấp mã MỚI trên sổ đọc lại",
                len(mine) == 1 and mine[0].action_id != aid and a_q.actions[0].action_id == mine[0].action_id,
                str([x.action_id for x in mine]))
        props = [ln.get("action_id") for ln in L.read(fakes.FAKE_CODE)
                 if ln.get("event") == T.LedgerEvent.PROPOSED.value and ln.get("action_id")]
        h.check("W1 không có mã action nào có hai dòng PROPOSED", len(props) == len(set(props)), str(props))


# ----------------------------------------------------------------------------- 9. test key content đầu-cuối (gói Z)
TL_DAY0 = date(2026, 11, 2)            # thứ Hai — lệnh bật (chiều tăng) rơi vào T2–T5 10–17h (G19)
TL_ASSET = f"customers/{fakes.FAKE_ACCOUNT}/assets/"
_RMK = "re" + "move"                   # khoá operation xoá (ghép chuỗi — SPEC Luật chung)


def _tl_at(day: int, hh: int, mm: int = 0) -> datetime:
    d = TL_DAY0 + timedelta(days=day)
    return datetime(d.year, d.month, d.day, hh, mm, tzinfo=timezone.utc)


def _activate_raw(fr: fakes.FakeRoot, raw: dict) -> None:
    """Kích hoạt giả cho control `raw` đã ghi (cùng khuôn _activate: 4 mã băm + CONTROL_ACTIVATE kèm commit)."""
    from uac_autopilot import config, ledger
    ctx = config.product_ctx(fakes.FAKE_CODE)
    h = config.computed_hashes(config.load_control(fakes.FAKE_CODE, ctx), config.load_policy(fakes.FAKE_CODE),
                               config.load_approvers())
    raw["activation"].update(h)
    raw["activation"].update(requested_by="ZzOwner", requested_at=_tl_at(-1, 3).isoformat())
    fr.write_control(raw)
    ledger.append(fakes.FAKE_CODE, {"event": T.LedgerEvent.CONTROL_ACTIVATE.value, "product": fakes.FAKE_CODE,
                                    "actor": "human:ZzOwner", "approval": {"verb": "KICHHOAT", "by": "ZzOwner"}, **h,
                                    "detail": {"hashes": h, "commit": COMMIT}},
                  key=fakes.FAKE_SECRET_KEYS["ledger"], now=_tl_at(-1, 3))


def _sync_changes(fr: fakes.FakeRoot, client: fakes.FakeGoogleAdsClient) -> None:
    """change_event client giả sinh cho lệnh ghi của bot → bản kéo change_events mới nhất (như lượt kéo thật)."""
    files = sorted(fr.gads_dir(fakes.FAKE_CODE).glob("google_ads_change_events_*.csv"))
    if not files or not client.events:
        return
    with open(files[-1], encoding="utf-8-sig", newline="") as fh:
        rd = csv.DictReader(fh)
        header, rows = list(rd.fieldnames or []), list(rd)
    from zoneinfo import ZoneInfo
    tz = ZoneInfo(fakes.FAKE_TZ)

    def local(s: str) -> str:            # client giả ghi giờ UTC; bản kéo change_events ghi giờ tài khoản
        t = datetime.strptime(str(s)[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        return t.astimezone(tz).strftime("%Y-%m-%d %H:%M:%S.000000")
    rows += [{**e, "change_date_time": local(e["change_date_time"]), "app_id": fakes.FAKE_APP,
              "app_store": "GOOGLE_APP_STORE", "product": fakes.FAKE_CODE}
             for e in client.events if str(e.get("campaign.id")) != "601"]
    fakes._write_csv(files[-1], rows, header)


def _tl_day(fr: fakes.FakeRoot, client: fakes.FakeGoogleAdsClient, day: int) -> None:
    """Số + bản chụp cây (kèm cài đặt camp) + change_event của ngày `day` — như lượt kéo 10:00."""
    as_of = TL_DAY0 + timedelta(days=day)
    client.clock = lambda: _tl_at(day, 3, 40)
    _scenario(fr, as_of)
    fakes.write_tree_snapshot(fr, client, as_of)
    # camp máy tạo (không có trong bộ CSV giả theo spec) vào ảnh chụp cài đặt của ngày — tên / trạng thái / ngân sách /
    # hạn đọc từ client giả, cùng conversion action với camp nguồn (bản kéo thật có đủ camp của app)
    p = fakes.gads_file(fr, "campaign_settings", as_of.isoformat())
    with open(p, encoding="utf-8-sig", newline="") as fh:
        rd = csv.DictReader(fh)
        header, rows = list(rd.fieldnames or []), list(rd)
    have = {str(r.get("campaign.id")) for r in rows}
    for cid, c in sorted(client.camps.items()):
        if cid in have or c.get("app") != fakes.FAKE_APP:
            continue
        spec = fakes.CampaignSpec(cid, c["name"], status=c["status"], budget=c["budget"] / fakes.MICROS,
                                  tcpa=(c["tcpa"] / fakes.MICROS) if c.get("tcpa") else None)
        row = fakes.settings_row(spec, as_of)
        if c.get("end_date"):
            row["campaign.endDateTime"] = f"{c['end_date']} 23:59:59"
        rows.append(row)
    fakes._write_csv(p, rows, header)
    _sync_changes(fr, client)


def _tl_cycle(slot: T.RunSlot, at: datetime, client: fakes.FakeGoogleAdsClient, box: fakes.FakeMailbox):
    client.clock = lambda: at
    s = _session(slot, at)
    return s, _R().cycle(s, client=client, mailbox=box)


def _tl_no_remove(client: fakes.FakeGoogleAdsClient) -> bool:
    def walk(o: Any) -> bool:
        if isinstance(o, dict):
            return all(str(k).lower() != _RMK and walk(v) for k, v in o.items())
        if isinstance(o, list):
            return all(walk(x) for x in o)
        return str(o).upper() != _RMK.upper() + "D"
    return all(walk(c.get("body")) for c in client.calls)


def _t_test_lifecycle(h: Harness, tmp: Path) -> None:
    """SPEC v3 §H sóng 5 (gói Z): test key content UAC đầu-cuối qua run.cycle — đọc thư → testing_uac → classify →
    guards (thật, không vá) → executor → writer THẬT trong tiến trình → client Google giả. TEST → phiếu (thư, mã chỉ
    trong thư) → DUYET → T_OPEN (AUTO + VETO, có end_date) → nhân bản camp PAUSED → TEST_OPEN → STRUCT_ENABLE (Δ chi =
    ngân sách live, duyệt) → DUNG HOAN (tạm dừng test + KILL) → KILL mà người bật lại camp test → P1, không ghi gì.
    Phán quyết (WIN giữ camp / LOSE_VOLUME / CANNIBAL / kéo dài) chấm ở mức testing_uac (area `testing`, TU4–TU6)."""
    import copy
    from uac_autopilot import ledger
    from uac_autopilot import testing_uac as TU
    from uac_autopilot._selftests import selftest_structure as SS
    pol = copy.deepcopy(fakes.SAMPLE_POLICY)
    pol["_default"]["metrics"]["phi_floor"] = 6.0      # φ ô 6 → cỡ mẫu đủ lớn để test tách CAMP (≥ 50 × tCPA)
    with fakes.fake_root(tmp / "tl", control_mode="AUTO", policy=pol) as fr:
        raw = fakes.sample_control_v2(mode="AUTO")
        raw["cells"] = [c for c in raw["cells"] if c.get("role") != "thematic"]
        raw["cells"][0]["plan"][0]["monthly_budget"] = 200000.0
        raw["campaigns"][0]["ad_group_plan"] = []
        raw["copy_policy"] = copy.deepcopy(SS.COPY_POLICY)
        fr.write_control(raw)
        fr.write_core(fakes.sample_product_core_v2())
        client, box = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs(),
                                                           clock=lambda: _tl_at(0, 3)), fakes.FakeMailbox()
        client.add_ad_group("7011", "501", name="EN quiz")
        client.add_ad("90011", "501", list(SS.QH), list(SS.QD), ad_group="7011", images=[TL_ASSET + "5001"],
                      videos=[TL_ASSET + "5002"])
        _tl_day(fr, client, 0)
        _activate_raw(fr, raw)
        s0, _ = _tl_cycle(T.RunSlot.MAIN, _tl_at(0, 3, 30), client, box)
        th = _thread(s0)
        # ---- thư TEST → phiếu (POLL)
        box.add_reply(from_addr=LEAD1, text="TEST ZZ GG M1 quiz 21 ngày CAMP", thread_id=th,
                      received_at=_tl_at(0, 3, 40))
        s1, _ = _tl_cycle(T.RunSlot.POLL, _tl_at(0, 4), client, box)
        req = [x for x in s1.lines if x.get("event") == "TEST_REQUEST"]
        tid = str(((req[-1].get("detail") or {}).get("test_id")) if req else "")
        pl = [x for x in s1.lines if x.get("event") == "TEST_PLAN"]
        h.check("Z-TL thư TEST (trả lời thư bot) → TEST_REQUEST + TEST_PLAN, mã test đuôi 9001, phiếu tách CAMP",
                tid.endswith("-9001") and pl and ((pl[-1].get("detail") or {}).get("plan") or {}).get("split") == "CAMP",
                f"{tid} {[x.get('event') for x in s1.written]}")
        tick = [s for s in box.sent if str(s["msg"]["Subject"]).startswith("[UAC-TEST]")]
        body = tick[-1]["msg"].get_body(preferencelist=("plain",)).get_content() if tick else ""
        m = re.search(r"DUYET (GA-ZZ-\d{8}-9\d{3}) ([A-Z2-7]{10})", body)
        h.check("Z-TL thư phiếu [UAC-TEST] tới người yêu cầu, CC bậc T2, có mã DUYET (HMAC 'test')",
                bool(tick) and LEAD1 in str(tick[-1]["msg"]["To"]) and LEAD2 in str(tick[-1]["msg"]["Cc"] or "")
                and m is not None and m.group(1) == tid, f"{[str(s['msg']['Subject']) for s in box.sent]} {body[:200]}")
        tok = m.group(2) if m else ""
        tn = [x for x in s1.lines if x.get("event") == "NOTIFIED" and (x.get("detail") or {}).get("kind") == "TEST_TICKET"]
        h.check("Z-TL NOTIFIED TEST_TICKET không mang action_ids; mã xác nhận KHÔNG nằm trong sổ",
                len(tn) == 1 and "action_ids" not in (tn[0].get("detail") or {})
                and tok and tok not in json.dumps(s1.lines, ensure_ascii=False), str(tn)[:300])
        tth = str((tn[-1].get("detail") or {}).get("thread_id")) if tn else th
        # ---- xác nhận: mã sai → không mở; mã đúng của người yêu cầu → TEST_CONFIRM
        box.add_reply(from_addr=LEAD1, text=f"DUYET {tid} AAAAAAAAAA", thread_id=tth, received_at=_tl_at(0, 4, 10))
        s2, _ = _tl_cycle(T.RunSlot.POLL, _tl_at(0, 4, 30), client, box)
        h.check("Z-TL DUYET mã sai → không xác nhận", TU.state_of(s2.ledger, tid, s2.run.now) == "PLANNED",
                TU.state_of(s2.ledger, tid, s2.run.now))
        box.add_reply(from_addr=LEAD1, text=f"DUYET {tid} {tok}", thread_id=tth, received_at=_tl_at(0, 4, 40))
        s3, _ = _tl_cycle(T.RunSlot.POLL, _tl_at(0, 5), client, box)
        h.check("Z-TL DUYET <mã test> <mã> của người yêu cầu → TEST_CONFIRM",
                TU.state_of(s3.ledger, tid, s3.run.now) == "CONFIRMED", TU.state_of(s3.ledger, tid, s3.run.now))
        n_real = len(client.real_writes())
        # ---- ngày 1: T_OPEN (AUTO + VETO) → hết VETO → executor → writer thật → camp test PAUSED có end_date
        _tl_day(fr, client, 1)
        s4, o4 = _tl_cycle(T.RunSlot.MAIN, _tl_at(1, 3, 40), client, box)
        op = [x for x in s4.ledger.actions.values() if x.proposal.rule_id is T.RuleId.T_OPEN]
        spec = ((op[0].proposal.after or {}).get("spec") or {}) if op else {}
        h.check("Z-TL T_OPEN: nhân bản camp cha, AUTO + cửa sổ VETO, spec purpose test + [TEST] + end_date",
                len(op) == 1 and op[0].proposal.field is T.Field.CAMPAIGN_CLONE
                and op[0].state is T.ActionState.PENDING_VETO and spec.get("purpose") == "test"
                and str(spec.get("name") or "").startswith("[TEST] ") and bool(spec.get("end_date")),
                f"{[(x.action_id, x.state.value) for x in op]} {spec}")
        h.check("Z-TL chưa ghi Google khi còn trong cửa sổ VETO", len(client.real_writes()) == n_real)
        s5, o5 = _tl_cycle(T.RunSlot.POLL, _tl_at(1, 5, 45), client, box)
        res = {r.action_id: r for r in o5.get("results") or []}
        r_op = res.get(op[0].action_id) if op else None
        h.check("Z-TL hết VETO → G01–G29 pha EXECUTE + writer thật → EXECUTED (đúng một lần ghi thật)",
                r_op is not None and r_op.state is T.ActionState.EXECUTED and len(client.real_writes()) == n_real + 1,
                f"{r_op and (r_op.state.value, r_op.writer_outcome, r_op.message)}")
        sc = [x for x in ledger.read(fakes.FAKE_CODE) if x.get("event") == "STRUCT_CREATED"]
        rec = (sc[-1].get("detail") or {}) if sc else {}
        new = str(rec.get("campaign_id") or "")
        camp = client.camps.get(new) or {}
        h.check("Z-TL client giả: camp test mới PAUSED, tên [TEST], có ngày kết thúc phía nền tảng; STRUCT_CREATED "
                "purpose test + test_id + end_date",
                bool(new) and camp.get("status") == "PAUSED" and str(camp.get("name", "")).startswith("[TEST] ")
                and bool(camp.get("end_date")) and rec.get("purpose") == "test" and rec.get("test_id") == tid
                and bool(rec.get("end_date")), f"{new} {camp.get('status')} {camp.get('end_date')} {rec}")
        # ---- ngày 2: TEST_OPEN (đối soát khớp nhờ change_event của lệnh tạo)
        _tl_day(fr, client, 2)
        s6, _ = _tl_cycle(T.RunSlot.MAIN, _tl_at(2, 3, 40), client, box)
        h.check("Z-TL ngày sau: TEST_OPEN, đối soát khớp (không KILL)",
                any(x.get("event") == "TEST_OPEN" for x in s6.lines) and not s6.kill.active,
                f"{[x.get('event') for x in s6.written]} {s6.kill}")
        # ---- cùng lượt TEST_OPEN (testing F5): STRUCT_ENABLE — Δ chi/ngày = ngân sách live (I3, không bao giờ coi là 0);
        # phần giữ chỗ đã cộng vào dự phóng ô ghi riêng (money F3: phép phong bì không đếm hai lần) → duyệt → bật
        en = [x for x in s6.ledger.actions.values() if x.proposal.rule_id is T.RuleId.STRUCT_ENABLE
              and str(x.proposal.campaign_id) == new]
        ev = (en[0].proposal.evidence or {}) if en else {}
        live_b, counted = float(rec.get("daily_budget") or -2), float(ev.get("reserved_daily_counted") or 0)
        h.check("Z-TL STRUCT_ENABLE camp test ngay lượt TEST_OPEN: Δ chi/ngày = ngân sách live (không bao giờ coi là 0), "
                "phần giữ chỗ đã tính ghi riêng (không đếm hai lần ở phong bì), chờ duyệt",
                len(en) == 1 and live_b > 0 and abs(float(ev.get("delta_spend_day") or -1) - live_b) < 0.01
                and 0 < counted <= live_b + 1e-9
                and en[0].state in (T.ActionState.PENDING_APPROVAL, T.ActionState.PENDING_VETO),
                f"{[(x.action_id, x.state.value, x.classification.action_class.value) for x in en]} {ev}")
        if en and en[0].state is T.ActionState.PENDING_APPROVAL:
            etok = _R().tokens_for(s6, [en[0]])[en[0].action_id]
            box.add_reply(from_addr=LEAD1, text=f"DUYET {en[0].action_id} {etok}", thread_id=_thread(s6),
                          received_at=_tl_at(2, 4))
        s8, o8 = _tl_cycle(T.RunSlot.POLL, _tl_at(2, 5, 50), client, box)
        r_en = {r.action_id: r for r in o8.get("results") or []}.get(en[0].action_id if en else "")
        h.check("Z-TL bật camp test qua executor + writer → ENABLED trên client giả",
                r_en is not None and r_en.state is T.ActionState.EXECUTED and client.camps[new]["status"] == "ENABLED",
                f"{r_en and (r_en.state.value, r_en.writer_outcome, r_en.message)} {client.camps.get(new, {}).get('status')}")
        # ---- ngày 3: lượt chính — thư ngày có mục thử nghiệm
        _tl_day(fr, client, 3)
        s7, _ = _tl_cycle(T.RunSlot.MAIN, _tl_at(3, 3, 40), client, box)
        daily = [s for s in box.sent if "UAC Autopilot" in str(s["msg"]["Subject"])]
        dtext = daily[-1]["msg"].get_body(preferencelist=("plain",)).get_content() if daily else ""
        hm = re.search(rf"HOAN {re.escape(tid)} ([A-Z2-7]{{10}})", dtext)
        h.check("Z-TL thư ngày có mục 'Thử nghiệm nội dung' + dòng HOAN <mã test> <mã> (mã không vào sổ)",
                "Thử nghiệm nội dung" in dtext and hm is not None
                and hm.group(1) not in json.dumps(s7.lines, ensure_ascii=False), dtext[-600:])
        # ---- DUNG HOAN: tạm dừng test (stop_all) + hoàn lệnh tăng → KILL
        n_real = len(client.real_writes())
        box.add_reply(from_addr=LEAD2, text=f"DUNG HOAN {fakes.FAKE_CODE}", thread_id=_thread(s8),
                      received_at=_tl_at(3, 6))
        s9, o9 = _tl_cycle(T.RunSlot.POLL, _tl_at(3, 6, 20), client, box)
        h.check("Z-TL DUNG HOAN → camp test tạm dừng (không xoá), test ABORTED, sản phẩm KILL",
                client.camps[new]["status"] == "PAUSED" and s9.kill.active
                and TU.state_of(s9.ledger, tid, s9.run.now) in ("ABORTED", "CLOSED"),
                f"{client.camps[new]['status']} {s9.kill.active} {TU.state_of(s9.ledger, tid, s9.run.now)} "
                f"{[(r.action_id, r.state.value, r.writer_outcome) for r in o9.get('results') or []]}")
        # ---- KILL giữa chừng: người bật lại camp test trên giao diện → P1 mỗi lượt, máy không ghi gì
        client.camps[new]["status"] = "ENABLED"
        _tl_day(fr, client, 3)
        n_real = len(client.real_writes())
        s10, _ = _tl_cycle(T.RunSlot.POLL, _tl_at(3, 7), client, box)
        al = [x for x in s10.alerts if x.get("code") == "KILL_MACHINE_ENTITIES"]
        h.check("Z-TL đang KILL mà camp test máy tạo ENABLED → P1 (liệt kê camp + ngày tự dừng), không lệnh ghi nào",
                len(al) == 1 and al[0].get("p") == "P1" and new in al[0].get("text", "")
                and len(client.real_writes()) == n_real, f"{s10.alerts} {len(client.real_writes())}/{n_real}")
        h.check("Z-TL client giả không bao giờ nhận khoá xoá / trạng thái xoá", _tl_no_remove(client))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("e2e")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    sink = io.StringIO()
    with fakes.no_network(), contextlib.redirect_stdout(sink):
        for name, fn in (("shadow", _t_shadow), ("activated", _t_activated), ("readback", _t_readback),
                         ("borrowing", _t_borrowing), ("grep", _t_grep), ("fixes", _t_fixes),
                         ("manual_export", _t_manual_export), ("weekly", _t_weekly),
                         ("test_lifecycle", _t_test_lifecycle)):
            h.guarded(f"khối {name}", lambda fn=fn, name=name: fn(h, tmp / name))
    return h.result()


if __name__ == "__main__":
    import tempfile
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    r = run(Path(tempfile.mkdtemp(prefix="uac_e2e_")))
    for f in r.failures:
        print("  ✗", f)
    print(f"e2e {r.passed}/{r.total}")
    sys.exit(0 if r.passed == r.total else 1)
