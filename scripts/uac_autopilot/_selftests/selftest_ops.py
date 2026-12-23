"""Selftest nhóm ops — năm khoảng vận hành (U1–U5) của UAC Autopilot trên sản phẩm giả ZZ, offline, client giả.

U1 conversion_action hằng ngày: preset trong lượt MAIN; băm bỏ ô rỗng; ngày đổi gần nhất suy từ RUN_DONE; cổng
   CONV_ACTION_HASH theo pha (đổi hôm nay trượt · 14 ngày chặn tăng/ép · tới hết 28 ngày tăng/ép cần T2 · sau đó bình
   thường); classify nâng T2 ở pha dựng lại nền, lệnh giảm không bị đụng.
U2 asset tuần: lệnh kéo lượt ASSETS (chỉ nhóm asset, 7 ngày); facts.load_assets (số, từ chối, ad strength,
   recommendation, định dạng thiếu, số cũ bị bỏ); qua analyze → D12 bật → brief R9_ASSET có mã asset + trần thay.
U3 thư tổng tuần: weekly_digest gửi mỗi người duyệt một thư qua hộp thư giả, lịch thử lại không gửi lần hai, máy
   không phải runner không gửi.
U4 sức khoẻ chìa: đầu dò client (OK / invalid_grant / 401 / lỗi khác), đầu dò tiến trình (mã thoát 0/3/4); lượt MAIN
   chìa hỏng → P1 + SHADOW + dòng ALERT một lần/ngày + thư cảnh báo, không lời gọi ghi/validate nào; preflight liệt kê.
U5 phát lại: parse tiền + dòng "Thay đổi" tiếng Việt; fixture tổng hợp "20/10 công cụ nhân đôi tCPA, 21/10 người sửa
   ngược" → ảnh chụp dựng ngược đúng từng ngày, cổng SETTINGS_TODAY + CHANGE_EVENTS_TODAY đạt, bước người tiêm vào
   phân lớp CẤM và trần cứng writer từ chối; phát lại hai lần ra cùng kết quả.
"""
from __future__ import annotations

import dataclasses
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

AS_OF = date(2026, 11, 4)                                   # thứ Tư
NOW = datetime(2026, 11, 4, 3, 30, tzinfo=timezone.utc)     # 10:30 giờ Etc/GMT-7
LEAD1 = f"lead1@{fakes.FAKE_DOMAIN}"


def _E():
    from uac_autopilot._selftests import selftest_e2e as E
    return E


def _R():
    from uac_autopilot import run as R
    return R


def _cfg():
    from uac_autopilot import config
    ctx = config.product_ctx(fakes.FAKE_CODE)
    pol = config.load_policy(fakes.FAKE_CODE)
    ctl = config.load_control(fakes.FAKE_CODE, ctx)
    return ctx, ctl, pol


def _check(res: T.IntegrityResult, cid: T.IntegrityCheckId) -> T.CheckResult:
    return next(c for c in res.checks if c.check is cid)


# ----------------------------------------------------------------------------- U1
def _t_conv_action(h: Harness, tmp: Path) -> None:
    from uac_autopilot import classify, facts
    R = _R()
    h.check("U1 lượt MAIN kéo conversion_action (không cửa sổ ngày)",
            ("conversion_action", False, ()) in R.PULL_PRESETS)
    run_done = lambda day, hh: {"event": "RUN_DONE", "detail": {"day": day, "conv_action_hash": hh}}  # noqa: E731
    lines = [run_done("2026-10-01", "a"), {"event": "PROPOSED"}, run_done("2026-10-02", "a"),
             run_done("2026-10-05", "b"), run_done("2026-10-06", "b"), {"event": "RUN_DONE", "detail": {}}]
    h.check("U1 ngày đổi băm gần nhất suy từ RUN_DONE", facts.conv_change_since(lines) == date(2026, 10, 5),
            str(facts.conv_change_since(lines)))
    h.check("U1 chưa đổi lần nào → None", facts.conv_change_since(lines[:3]) is None)
    with fakes.fake_root(tmp / "u1", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        ca = fakes.gads_file(fr, "conversion_action", AS_OF.isoformat())
        fakes._write_csv(ca, [{"conversionAction.id": "7001", "conversionAction.category": "DOWNLOAD",
                               "conversionAction.countingType": "ONE_PER_CLICK",
                               "conversionAction.includeInConversionsMetric": "True",
                               "conversionAction.primaryForGoal": "True", "conversionAction.appId": fakes.FAKE_APP}])
        ctx, ctl, pol = _cfg()
        b = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        h0 = facts.conv_action_hash(b)
        cfg = [dict(x, **{"conversionAction.viewThroughLookbackWindowDays": ""}) for x in b._conv_action_config]
        b2 = dataclasses.replace(b)
        b2._conv_action_config = cfg
        h.check("U1 băm bỏ ô rỗng (API lược trường false/rỗng)", facts.conv_action_hash(b2) == h0)
        b2._conv_action_config = [dict(x, **{"conversionAction.includeInConversionsMetric": "False"}) for x in cfg]
        h.check("U1 đổi include_in_conversions_metric → băm đổi", facts.conv_action_hash(b2) != h0)

        def gate(**kw):
            return facts.integrity_gate(ctx, ctl, pol, b, as_of=AS_OF, user_ads={c: 1.0 for c in ctl.cells}, **kw)
        r0 = gate(prev_conv_action_hash="khac")
        c0 = _check(r0, T.IntegrityCheckId.CONV_ACTION_HASH)
        h.check("U1 đổi hôm nay: phép trượt + chặn tăng/ép", not c0.ok and r0.conv_action_changed
                and r0.conv_action_changed_on == AS_OF and not r0.conv_action_rebuild)
        r5 = gate(prev_conv_action_hash=h0, conv_changed_on=AS_OF - timedelta(days=5))
        c5 = _check(r5, T.IntegrityCheckId.CONV_ACTION_HASH)
        h.check("U1 ngày 5 sau đổi: phép đạt nhưng VẪN chặn tăng/ép (14 ngày)", c5.ok and r5.conv_action_changed
                and not r5.conv_action_rebuild and c5.numbers.get("phase") == "BLOCK", c5.detail)
        r20 = gate(prev_conv_action_hash=h0, conv_changed_on=AS_OF - timedelta(days=20))
        c20 = _check(r20, T.IntegrityCheckId.CONV_ACTION_HASH)
        h.check("U1 ngày 20: hết chặn, pha dựng lại nền (T2)", not r20.conv_action_changed and r20.conv_action_rebuild
                and c20.numbers.get("phase") == "REBUILD" and "T2" in c20.detail, c20.detail)
        r40 = gate(prev_conv_action_hash=h0, conv_changed_on=AS_OF - timedelta(days=40))
        h.check("U1 ngày 40: bình thường", not r40.conv_action_changed and not r40.conv_action_rebuild)
        # classify: pha dựng lại nền → tăng / ép giá tối thiểu T2; giảm ngân sách không bị đụng
        sess = R.open_session(fakes.FAKE_CODE, slot=T.RunSlot.ADHOC, now=NOW, report_only=True, is_runner=False)
        a = R.analyze(sess)

        def prop(field_, before, after, rule):
            d = T.direction_of(field_, before, after)
            return T.Proposal(product=fakes.FAKE_CODE, customer_id=fakes.FAKE_ACCOUNT, campaign_id="502",
                              app_id=fakes.FAKE_APP, cell=fakes.CELL_M1, rule_id=rule, field=T.Field(field_),
                              before=before, after=after, step_pct=T.step_pct(field_, before, after), direction=d,
                              currency=fakes.FAKE_CURRENCY, evidence={"spend_avg7": 250.0}, expectation=None,
                              rollback_condition=None, review_date=None, is_increase=d is T.Direction.UP)
        up = prop("daily_budget", 250.0, 290.0, T.RuleId.R4_SCALE_BUDGET)
        down = prop("daily_budget", 250.0, 230.0, T.RuleId.R3_REPAIR_BUDGET)
        kw = dict(ctx=ctx, control=ctl, policy=pol, cells=a.cells, quality=a.quality, ledger=sess.ledger, as_of=AS_OF)
        c_up = classify.classify(up, integrity=r20, **kw)
        c_up0 = classify.classify(up, integrity=r40, **kw)
        c_dn = classify.classify(down, integrity=r20, **kw)
        c_dn0 = classify.classify(down, integrity=r40, **kw)
        h.check("U1 classify: tăng trong pha dựng lại nền → ≥ T2, có lý do conversion_action",
                T.max_class(c_up.action_class, T.ActionClass.T2) is c_up.action_class
                and any("conversion_action" in r for r in c_up.reasons), f"{c_up.action_class} {c_up.reasons}")
        h.check("U1 classify: ngoài pha thì không có lý do đó",
                not any("conversion_action" in r for r in c_up0.reasons), str(c_up0.reasons))
        h.check("U1 classify: lệnh giảm không bị nâng lớp", c_dn.action_class is c_dn0.action_class
                and not any("conversion_action" in r for r in c_dn.reasons), f"{c_dn.reasons}")


# ----------------------------------------------------------------------------- U2
def _asset_files(fr, as_of: date, *, end_offset: int = 1) -> None:
    end = as_of - timedelta(days=end_offset)
    start = end - timedelta(days=6)
    rows = []
    for i in range(7):
        d = (start + timedelta(days=i)).isoformat()
        for aid, ft, impr, conv in (("8001", "HEADLINE", 9000, 30.0), ("8002", "HEADLINE", 9000, 2.0),
                                    ("8003", "HEADLINE", 9000, 28.0), ("8004", "DESCRIPTION", 5000, 10.0),
                                    ("8005", "MARKETING_IMAGE", 3000, 5.0)):
            rows.append({"campaign.resourceName": f"customers/{fakes.FAKE_ACCOUNT}/campaigns/501",
                         "campaign.name": "x", "campaign.id": "501", "metrics.impressions": impr,
                         "metrics.conversions": conv, "metrics.costMicros": impr / 100.0, "segments.date": d,
                         "asset.id": aid, "asset.type": "TEXT", "adGroupAdAssetView.fieldType": ft,
                         "adGroupAdAssetView.performanceLabel": "LOW" if aid == "8002" else "GOOD",
                         "app_id": fakes.FAKE_APP})
    fakes._write_csv(fakes.gads_file(fr, "asset_performance", f"{start}_{end}"), rows)
    snap = (as_of - timedelta(days=2)).isoformat()
    fakes._write_csv(fakes.gads_file(fr, "asset_content", snap), [
        {"asset.id": "8002", "campaign.id": "501", "field_type": "HEADLINE", "approval_status": "DISAPPROVED",
         "app_id": fakes.FAKE_APP},
        {"asset.id": "8001", "campaign.id": "501", "field_type": "HEADLINE", "approval_status": "APPROVED",
         "app_id": fakes.FAKE_APP},
        {"asset.id": "9001", "campaign.id": "601", "field_type": "HEADLINE", "approval_status": "DISAPPROVED",
         "app_id": fakes.FAKE_OTHER_APP}])
    fakes._write_csv(fakes.gads_file(fr, "ad_strength", snap), [
        {"campaign.id": "501", "adGroupAd.status": "ENABLED", "adGroupAd.adStrength": "POOR", "app_id": fakes.FAKE_APP},
        {"campaign.id": "501", "adGroupAd.status": "ENABLED", "adGroupAd.adStrength": "AVERAGE",
         "app_id": fakes.FAKE_APP},
        {"campaign.id": "501", "adGroupAd.status": "PAUSED", "adGroupAd.adStrength": "GOOD", "app_id": fakes.FAKE_APP}])
    fakes._write_csv(fakes.gads_file(fr, "recommendation", snap), [
        {"recommendation.type": "TARGET_CPA_OPT_IN", "campaign.id": "501", "recommendation.dismissed": "",
         "app_id": fakes.FAKE_APP},
        {"recommendation.type": "CAMPAIGN_BUDGET", "campaign.id": "501", "recommendation.dismissed": "True",
         "app_id": fakes.FAKE_APP}])


def _t_assets(h: Harness, tmp: Path) -> None:
    from uac_autopilot import facts
    R = _R()
    with fakes.fake_root(tmp / "u2", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        _asset_files(fr, AS_OF)
        ctx, ctl, pol = _cfg()
        got = facts.load_assets(ctx, ctl, as_of=AS_OF)
        g = got.get("501") or {}
        h.check("U2 load_assets: 5 asset của 501, cộng 7 ngày", len(g.get("assets") or []) == 5
                and next(a for a in g["assets"] if a["asset_id"] == "8002")["impressions"] == 63000, str(g)[:300])
        h.check("U2 asset bị từ chối của sản phẩm (không mượn camp app khác)",
                g.get("assets_disapproved") == ["8002"] and "601" not in got, str(got.keys()))
        h.check("U2 ad strength chỉ quảng cáo đang bật", g.get("ad_strength") == {"POOR": 1, "AVERAGE": 1},
                str(g.get("ad_strength")))
        h.check("U2 recommendation chỉ đọc, bỏ cái đã dismiss", g.get("recommendations") == ["TARGET_CPA_OPT_IN"])
        h.check("U2 định dạng thiếu: video (có ảnh)", g.get("asset_formats_missing") == ["video"],
                str(g.get("asset_formats_missing")))
        h.check("U2 cửa sổ asset = ngày thật có số", g.get("asset_window") == [
            (AS_OF - timedelta(days=7)).isoformat(), (AS_OF - timedelta(days=1)).isoformat()], str(g.get("asset_window")))
        h.check("U2 trần thay R9: 2/5 chữ, 30% ảnh/video", facts.asset_replace_cap("HEADLINE", 5) == 2
                and facts.asset_replace_cap("MARKETING_IMAGE", 10) == 3 and facts.asset_replace_cap("HEADLINE", 2) == 0)
        stale = facts.load_assets(ctx, ctl, as_of=AS_OF + timedelta(days=30))
        h.check("U2 số asset cũ hơn 14 ngày → không dùng (không đoán)", not (stale.get("501") or {}).get("assets"))
        sess = R.open_session(fakes.FAKE_CODE, slot=T.RunSlot.ADHOC, now=NOW, report_only=True, is_runner=False)
        a = R.analyze(sess)
        m = a.metrics.get("501")
        h.check("U2 analyze gắn asset vào m.extra", m is not None and len(m.extra.get("assets") or []) == 5)
        d12 = [f for f in a.flags if f.campaign_id == "501" and f.code is T.DiagCode.D12]
        h.check("U2 diagnose D12 bật cho 501 (asset 8002 IPM < 50% trung vị)",
                bool(d12) and any(w.get("asset_id") == "8002" for w in d12[0].detail.get("weak") or []),
                str([(f.code.value, f.campaign_id) for f in a.flags])[:400])
        r9 = [x for x in a.actions if x.proposal.rule_id is T.RuleId.R9_ASSET and x.proposal.campaign_id == "501"]
        txt = r9[0].proposal.manual_text if r9 else ""
        h.check("U2 brief R9_ASSET dùng số asset: mã asset yếu + trần thay + từ chối + ad strength",
                "8002" in txt and "HEADLINE thay 1/3" in txt and "bị từ chối" in txt and "POOR ×1" in txt, txt)
        h.check("U2 R9_ASSET là MANUAL (không trường ghi)", r9 and r9[0].proposal.field is None
                and r9[0].classification.action_class is T.ActionClass.MANUAL)
        cmds = R.pull_commands(sess, assets=True)
        presets = [c[c.index("--preset") + 1] for c in cmds]
        perf = next((c for c in cmds if "asset_performance" in c), [])
        h.check("U2 lượt ASSETS chỉ kéo nhóm asset, --by-app, 7 ngày",
                presets == ["asset_performance", "asset_content", "ad_strength", "recommendation"]
                and all("--by-app" in c for c in cmds) and perf
                and perf[perf.index("--start") + 1] == (AS_OF - timedelta(days=7)).isoformat()
                and perf[perf.index("--end") + 1] == (AS_OF - timedelta(days=1)).isoformat(), str(presets))
        main = [c[c.index("--preset") + 1] for c in R.pull_commands(sess)]
        h.check("U2 lượt MAIN không kéo nhóm asset; có conversion_action",
                not {"asset_performance", "asset_content", "ad_strength"} & set(main) and "conversion_action" in main)


# ----------------------------------------------------------------------------- U3
def _t_digest(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "u3", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        client, box = E._client(), fakes.FakeMailbox()
        sess = E._session(T.RunSlot.MAIN, NOW)
        out = R.cycle(sess, client=client, mailbox=box)
        act = E._find(out["analysis"].actions, "501", T.RuleId.R6_PULL_TO_CAP)
        if not h.check("U3 dựng: có đề xuất chờ duyệt", act is not None):
            return
        tok = R.tokens_for(sess, [sess.ledger.actions[act.action_id]])[act.action_id]
        box.add_reply(from_addr=LEAD1, text=f"DUYET {act.action_id} {tok}", thread_id=E._thread(sess),
                      received_at=NOW + timedelta(minutes=10))
        R.cycle(E._session(T.RunSlot.POLL, NOW + timedelta(minutes=30)), client=client, mailbox=box)
        n0 = len(box.sent)
        later = NOW + timedelta(days=5)
        sd = E._session(T.RunSlot.ADHOC, later)
        res = R.weekly_digest(sd, box)
        new = box.sent[n0:]
        body = ""
        for part in (new[0]["msg"].walk() if new else []):
            if part.get_content_type() == "text/plain":
                body += part.get_content()
        h.check("U3 thư tổng tuần: một thư cho người đã duyệt (ZzLead1), liệt kê lệnh đã duyệt",
                res["sent"] == ["ZzLead1"] and len(new) == 1 and LEAD1 in str(new[0]["msg"]["To"])
                and act.action_id in body, f"{res} {body[:200]}")
        h.check("U3 dòng NOTIFIED kind=WEEKLY_DIGEST (handle, không địa chỉ)",
                any((x.get("detail") or {}).get("kind") == "WEEKLY_DIGEST" and (x.get("detail") or {}).get("handle")
                    == "ZzLead1" and LEAD1 not in json.dumps(x, ensure_ascii=False) for x in sd.lines))
        res2 = R.weekly_digest(E._session(T.RunSlot.ADHOC, later + timedelta(minutes=20)), box)
        h.check("U3 lịch thử lại cùng tuần: không gửi lần hai", res2["sent"] == [] and res2["skipped"] == ["ZzLead1"]
                and len(box.sent) == n0 + 1, str(res2))
        res3 = R.weekly_digest(E._session(T.RunSlot.ADHOC, later, is_runner=False), box)
        h.check("U3 máy không phải runner: không gửi", res3["sent"] == [] and len(box.sent) == n0 + 1)
        h.check("U3 lịch: DIGEST thứ Hai gọi lệnh digest", any(j["name"] == "DIGEST" and j["args"] == ["digest"]
                                                                and j["weekday"] == "Monday" for j in R.SCHEDULE))


# ----------------------------------------------------------------------------- U4
def _t_token(h: Harness, tmp: Path) -> None:
    from uac_autopilot import token_health as TH
    E, R = _E(), _R()
    c = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs())
    pr = TH.client_probe(c)
    r = pr(fakes.FAKE_ACCOUNT)
    h.check("U4 đầu dò client: OK + đọc tiền tệ", r["status"] == TH.OK and r["currency"] == fakes.FAKE_CURRENCY, str(r))
    c.script["oauth"] = ["invalid_grant"]
    r = pr(fakes.FAKE_ACCOUNT)
    h.check("U4 invalid_grant → AUTH", r["status"] == TH.AUTH, str(r))
    c.script["search"] = ["401"]
    r = pr(fakes.FAKE_ACCOUNT)
    h.check("U4 401 → AUTH", r["status"] == TH.AUTH, str(r))
    c.script["search"] = ["500", "500", "500", "500"]
    r = pr(fakes.FAKE_ACCOUNT)
    h.check("U4 lỗi máy chủ → ERROR (không phải AUTH)", r["status"] == TH.ERROR, str(r))
    h.check("U4 đầu dò client không gọi ghi/validate", not c.real_writes() and not c.validations())

    def runner_of(rc, out="", err=""):
        return lambda cmd, **kw: SimpleNamespace(returncode=rc, stdout=out, stderr=err, cmd=cmd)
    sp = TH.subprocess_probe(fakes.FAKE_CODE, runner_of(0, 'TOKEN_CHECK {"account": "1", "status": "OK", '
                                                           '"currency": "XYZ", "why": ""}\n'))
    h.check("U4 đầu dò tiến trình: dòng TOKEN_CHECK OK", sp("1")["status"] == TH.OK)
    sp = TH.subprocess_probe(fakes.FAKE_CODE, runner_of(3, "", "BLOCKED"))
    h.check("U4 đầu dò tiến trình: mã thoát 3 → AUTH", sp("1")["status"] == TH.AUTH)
    sp = TH.subprocess_probe(fakes.FAKE_CODE, runner_of(0, ""))
    h.check("U4 đầu dò tiến trình: không có dòng kết quả → ERROR (đọc lỗi = từ chối)", sp("1")["status"] == TH.ERROR)
    seen = {}
    sp = TH.subprocess_probe(fakes.FAKE_CODE, lambda cmd, **kw: seen.setdefault("cmd", cmd) and
                             SimpleNamespace(returncode=4, stdout="", stderr=""))
    sp("1")
    h.check("U4 đầu dò tiến trình gọi google_ads_pull --token-check (chỉ đọc)",
            "--token-check" in (seen.get("cmd") or []) and "google_ads_pull.py" in " ".join(seen.get("cmd") or [])
            and "--preset" not in (seen.get("cmd") or []), str(seen))
    p, txt = TH.alert_text([{"account": "1", "status": TH.AUTH}], fakes.FAKE_CODE)
    h.check("U4 lời cảnh báo cho người không rành máy (P1, nói rõ máy chỉ báo cáo)",
            p == "P1" and "CHỈ báo cáo" in txt and "đăng nhập lại" in txt, txt)

    bad = lambda a: {"account": a, "status": TH.AUTH, "currency": "", "why": "invalid_grant"}  # noqa: E731
    good = lambda a: {"account": a, "status": TH.OK, "currency": fakes.FAKE_CURRENCY, "why": ""}  # noqa: E731
    with fakes.fake_root(tmp / "u4", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        client, box = E._client(), fakes.FakeMailbox()
        sess = E._session(T.RunSlot.MAIN, NOW)
        h.check("U4 dựng: kích hoạt APPROVE", sess.mode is T.Mode.APPROVE, sess.mode.value)
        out = R.cycle(sess, client=client, mailbox=box, token_probes=[bad])
        a = out["analysis"]
        h.check("U4 chìa hỏng ở MAIN → lượt SHADOW", sess.mode is T.Mode.SHADOW, sess.mode.value)
        h.check("U4 chìa hỏng → cảnh báo P1 TOKEN", any(x.get("p") == "P1" and x.get("code") == "TOKEN"
                                                       for x in sess.alerts), str(sess.alerts))
        h.check("U4 chìa hỏng → không một lời gọi ghi/validate Google",
                not client.real_writes() and not client.validations(), str(client.kinds()))
        h.check("U4 chìa hỏng → không đề xuất nào chờ duyệt/chạy (SHADOW)",
                all(x.state not in (T.ActionState.PENDING_APPROVAL, T.ActionState.APPROVED, T.ActionState.EXECUTED)
                    for x in a.actions), str([(x.action_id, x.state.value) for x in a.actions]))
        alerts = [x for x in sess.lines if x.get("event") == "ALERT" and (x.get("detail") or {}).get("code") == "TOKEN"]
        h.check("U4 dòng ALERT TOKEN trên sổ + thư [UAC-CANH-BAO]", len(alerts) == 1
                and any(str(s["msg"]["Subject"]).startswith("[UAC-CANH-BAO]") for s in box.sent),
                str([s["msg"]["Subject"] for s in box.sent]))
        s2 = E._session(T.RunSlot.ADHOC, NOW + timedelta(minutes=20))
        R.token_stage(s2, [bad], mailbox=box)
        h.check("U4 cảnh báo chìa một lần/ngày (lượt thử lại không ghi thêm)",
                len([x for x in s2.lines if x.get("event") == "ALERT"
                     and (x.get("detail") or {}).get("code") == "TOKEN"]) == 1)
        h.check("U4 email ngày ghi khoảng trống kết nối", any(g.get("field") == "kết nối Google Ads"
                                                             for g in sess.data_gaps))
        probs = R.preflight(E._session(T.RunSlot.ADHOC, NOW), token_probes=[bad])
        h.check("U4 preflight liệt kê chìa hỏng", any("hết hạn" in p for p in probs), str(probs))
        probs_ok = R.preflight(E._session(T.RunSlot.ADHOC, NOW), token_probes=[good])
        h.check("U4 preflight không kêu khi chìa khoẻ", not any("Google Ads" in p and "hết hạn" in p for p in probs_ok))
    with fakes.fake_root(tmp / "u4b", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        client, box = E._client(), fakes.FakeMailbox()
        sess = E._session(T.RunSlot.MAIN, NOW)
        out = R.cycle(sess, client=client, mailbox=box, token_probes=[good, TH.client_probe(client)])
        act = E._find(out["analysis"].actions, "501", T.RuleId.R6_PULL_TO_CAP)
        h.check("U4 chìa khoẻ → lượt MAIN chạy bình thường (APPROVE, đề xuất chờ duyệt)",
                sess.mode is T.Mode.APPROVE and act is not None and act.state is T.ActionState.PENDING_APPROVAL,
                f"{sess.mode.value} {act.state.value if act else None}")
        h.check("U4 lịch execute MAIN truyền đầu dò thật (subprocess + client)",
                len(R.default_token_probes(sess, client)) == 2 and len(R.default_token_probes(sess)) == 1)


# ----------------------------------------------------------------------------- U5
UI_HEADER = ["Ngày & giờ", "Người dùng", "Chiến dịch", "Nhóm quảng cáo", "Thay đổi", "event_ts", "gads_account",
             "product", "map_basis", "src_file", "src_row"]


def _ui_row(ts: str, user: str, camp: str, adgroup: str, text: str) -> dict[str, Any]:
    return {"Ngày & giờ": "", "Người dùng": user, "Chiến dịch": camp, "Nhóm quảng cáo": adgroup, "Thay đổi": text,
            "event_ts": ts, "gads_account": fakes.FAKE_ACCOUNT, "product": fakes.FAKE_CODE, "map_basis": "raw_app_id",
            "src_file": "fake.csv", "src_row": "1"}


def _t_replay(h: Harness, tmp: Path) -> None:
    from uac_autopilot import facts
    R = _R()
    pm = facts.parse_ui_money
    h.check("U5 tiền giao diện: 1.600 ₫ / 2.200.000 ₫ / 9,5 / 1,234.50",
            pm("1.600 ₫") == 1600.0 and pm("2.200.000 ₫") == 2200000.0 and pm("9,5") == 9.5
            and pm("$1,234.50") == 1234.5 and pm("không số") is None)
    ch = facts.parse_ui_change("CPA Mục tiêu đã tăng từ 1.600 ₫ lên 2.400 ₫\nTrạng thái đã thay đổi từ hoạt động "
                               "thành tạm dừng", campaign_col="C1", adgroup_col="")
    h.check("U5 dòng Thay đổi: tCPA + trạng thái cấp camp",
            [(x["field"], x["before"], x["after"]) for x in ch] == [("target_cpa", 1600.0, 2400.0),
                                                                   ("status", "ENABLED", "PAUSED")], str(ch))
    ch = facts.parse_ui_change("Trạng thái đã thay đổi từ đã bật thành tạm dừng", campaign_col="C1", adgroup_col="AG")
    h.check("U5 trạng thái của nhóm quảng cáo không tính là camp", ch == [])
    ch = facts.parse_ui_change("C9 (x): Đã thay đổi Số tiền ngân sách từ 2.200.000 ₫ thành 2.500.000 ₫",
                               campaign_col="", adgroup_col="")
    h.check("U5 ngân sách cấp tài khoản nêu tên camp ở đầu dòng",
            ch == [{"field": "daily_budget", "before": 2200000.0, "after": 2500000.0, "campaign_name": "C9 (x)"}], str(ch))
    d20, d21 = date(2026, 10, 20), date(2026, 10, 21)
    with fakes.fake_root(tmp / "u5", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=fakes.FAKE_AS_OF, days=60, with_ga4=False)
        name501 = next(s.name for s in fakes.default_campaign_specs() if s.campaign_id == "501")
        # fixture tổng hợp vụ 20/10: công cụ (qua chính tài khoản người) NHÂN ĐÔI tCPA, 21/10 người sửa ngược
        rows = [_ui_row("2026-10-20 10:15:00", f"tool@{fakes.FAKE_DOMAIN}", name501, "",
                        "CPA Mục tiêu đã tăng từ 9,5 lên 19"),
                _ui_row("2026-10-21 09:00:00", fakes.FAKE_HUMAN, name501, "", "CPA Mục tiêu đã giảm từ 19 còn 9,5"),
                _ui_row("2026-10-21 09:05:00", fakes.FAKE_HUMAN, name501, "AG1",
                        "Trạng thái đã thay đổi từ đã bật thành tạm dừng")]
        fakes._write_csv(fakes.gads_file(fr, "ui_change_history", "2026-09-01_2026-11-05"), rows, UI_HEADER)
        res = R.replay(fakes.FAKE_CODE, d20, d21, out_dir=tmp / "u5_out")
        day = {d["day"]: d for d in res["days"]}
        s20 = (day.get(d20.isoformat()) or {}).get("human_steps") or []
        st = s20[0] if s20 else {}
        h.check("U5 bước 20/10 (tCPA ×2) được tiêm vào phát lại", len(s20) == 1 and st.get("field") == "target_cpa"
                and st.get("before") == 9.5 and st.get("after") == 19.0, str(s20))
        h.check("U5 bước nhân đôi tCPA → CẤM (vượt trần cứng)", st.get("class") == T.ActionClass.FORBIDDEN.value
                and any("trần cứng" in r for r in st.get("reasons") or []), str(st.get("reasons")))
        h.check("U5 writer từ chối bằng trần cứng (STEP_CAP / TCPA_OVER_KPI_CAP)",
                st.get("writer_refusal") in ("STEP_CAP", "TCPA_OVER_KPI_CAP"), str(st.get("writer_refusal")))
        fails20 = (day.get(d20.isoformat()) or {}).get("integrity_failed") or []
        h.check("U5 phát lại: SETTINGS_TODAY + CHANGE_EVENTS_TODAY đạt nhờ lịch sử dựng ngược",
                "SETTINGS_TODAY" not in fails20 and "CHANGE_EVENTS_TODAY" not in fails20, str(fails20))
        tot = R.replay_totals(res)
        h.check("U5 tổng phát lại đếm bước người theo lớp + writer từ chối",
                tot["human_steps_by_class"].get("FORBIDDEN", 0) >= 1 and sum(tot["writer_refusals"].values()) >= 1,
                str(tot))
        # ảnh chụp dựng ngược: 00:00 ngày 20 = 9,5 (trước khi nhân đôi); 00:00 ngày 21 = 19 (chưa sửa ngược)
        ctx, ctl, pol = _cfg()
        b20 = facts.load_facts(ctx, ctl, pol, as_of=d20, replay=True)
        b21 = facts.load_facts(ctx, ctl, pol, as_of=d21, replay=True)
        v20 = facts._fo((b20.settings_latest.get("501") or {}).get("campaign.targetCpa.targetCpaMicros"))
        v21 = facts._fo((b21.settings_latest.get("501") or {}).get("campaign.targetCpa.targetCpaMicros"))
        h.check("U5 ảnh chụp dựng ngược đúng từng ngày (20/10 = 9,5; 21/10 = 19)", v20 == 9.5 and v21 == 19.0,
                f"{v20} {v21}")
        h.check("U5 không nhìn trước tương lai: dòng thời gian ngày 20 chưa có bước 20/10",
                not any(sc.campaign_id == "501" and sc.field == "target_cpa" and sc.ts.date() >= d20
                        for sc in b20.timeline))
        h.check("U5 bước người trước 00:00 vào dòng thời gian (G12 thấy người sửa)",
                any(sc.campaign_id == "501" and sc.actor_kind == "human" and sc.after == 19.0 for sc in b21.timeline))
        res2 = R.replay(fakes.FAKE_CODE, d20, d21)
        h.check("U5 phát lại tất định (hai lần cùng kết quả)",
                T.canonical_json(T.to_jsonable(res2)) == T.canonical_json(T.to_jsonable(res)))
        h.check("U5 lượt thường (không phát lại) không dựng ảnh chụp giả",
                facts.load_facts(ctx, ctl, pol, as_of=d20).settings_snapshot_date != d20)


# ----------------------------------------------------------------------------- vá khoảng hở (rà soát 09/11)
def _t_conv_fresh(h: Harness, tmp: Path) -> None:
    """U-1 (bản chụp conversion_action cũ/thiếu → CONV_ACTION_HASH trượt, không ghi băm cũ làm mốc) + U-7 (không
    nhìn trước tương lai: bản chụp > as_of không dùng; mốc băm phát lại chỉ từ sổ trước ngày)."""
    from uac_autopilot import facts
    R = _R()
    gid = T.IntegrityCheckId.CONV_ACTION_HASH
    with fakes.fake_root(tmp / "g1", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        ctx, ctl, pol = _cfg()
        today = fakes.gads_file(fr, "conversion_action", AS_OF.isoformat())
        b = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        h0 = facts.conv_action_hash(b)
        gate = lambda bb, **kw: facts.integrity_gate(ctx, ctl, pol, bb, as_of=AS_OF,  # noqa: E731
                                                     user_ads={c: 1.0 for c in ctl.cells}, **kw)
        c_ok = _check(gate(b, prev_conv_action_hash=h0), gid)
        h.check("U-1 bản chụp hôm nay → phép đạt, fresh", c_ok.ok and c_ok.numbers.get("fresh") is True, c_ok.detail)
        # lượt kéo hôm nay hỏng: chỉ còn bản 10 ngày trước, NỘI DUNG Y HỆT (băm không đổi) → vẫn phải trượt
        old = fakes.gads_file(fr, "conversion_action", (AS_OF - timedelta(days=10)).isoformat())
        old.write_bytes(today.read_bytes())
        today.unlink()
        bs = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        rs = gate(bs, prev_conv_action_hash=facts.conv_action_hash(bs))
        cs = _check(rs, gid)
        h.check("U-1 bản chụp cũ (kéo hỏng) dù băm khớp mốc → CONV_ACTION_HASH trượt, chặn tăng",
                facts.conv_action_hash(bs) == h0 and not cs.ok and cs.numbers.get("fresh") is False
                and str(AS_OF - timedelta(days=10)) in cs.detail and not rs.passed
                and T.Direction.UP not in rs.allowed_directions, cs.detail)
        h.check("U-1 bản cũ: không coi là 'đổi cấu hình' (không mở 14 ngày chặn)", not rs.conv_action_changed, cs.detail)
        sess = R.open_session(fakes.FAKE_CODE, slot=T.RunSlot.ADHOC, now=NOW, report_only=True, is_runner=False)
        a = R.analyze(sess)
        h.check("U-1 analyze: không giữ băm cũ làm mốc RUN_DONE + ghi khoảng trống",
                a.conv_hash is None and any(g.get("field") == "cấu hình conversion_action" for g in sess.data_gaps),
                str(sess.data_gaps)[:300])
        old.unlink()
        bn = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        cn = _check(gate(bn, prev_conv_action_hash=facts.conv_action_hash(bn)), gid)
        h.check("U-1 không có bản chụp nào (từ lượt đầu) → trượt, nêu tài khoản",
                not cn.ok and fakes.FAKE_ACCOUNT in cn.detail and not bn.sources["conversion_action"], cn.detail)
        # U-7: bản chụp của TƯƠNG LAI không được dùng cho ngày as_of
        fut = fakes.gads_file(fr, "conversion_action", (AS_OF + timedelta(days=3)).isoformat())
        fakes._write_csv(fut, fakes.conversion_action_rows(), fakes.CONV_CONFIG_HEADER)
        bf = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        cf = _check(gate(bf), gid)
        h.check("U-7 bản chụp sau as_of không dùng (không nhìn trước tương lai)",
                not bf.sources["conversion_action"] and not cf.ok, str(bf.sources["conversion_action"]))
        fakes._write_csv(today, fakes.conversion_action_rows(), fakes.CONV_CONFIG_HEADER)
        # bản "snapshot" không ngày (kéo không --by-app) không được tính là bản của hôm nay
        fut.unlink()
        today.unlink()
        fakes._write_csv(fakes.gads_file(fr, "conversion_action", "snapshot"), fakes.conversion_action_rows(),
                         fakes.CONV_CONFIG_HEADER)
        h.check("U-1 bản 'snapshot' không ngày không thay được bản hôm nay",
                not _check(gate(facts.load_facts(ctx, ctl, pol, as_of=AS_OF)), gid).ok)
        # AGN-INT-2: bản chụp hôm nay HỎNG BYTE (không giải mã được) → không sập lượt; bỏ file + cảnh báo, cổng trượt
        today.write_bytes(b"\x24\x1a\x9c\x92" + bytes(range(128, 256)) * 40)
        try:
            bx = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
            rx = gate(bx, prev_conv_action_hash=h0)
            cx = _check(rx, gid)
            okx = (not cx.ok and T.Direction.UP not in rx.allowed_directions
                   and any("hỏng" in w for w in bx.warnings) and not bx.sources["conversion_action"])
            why = cx.detail
        except Exception as exc:  # noqa: BLE001
            okx, why = False, f"{type(exc).__name__}: {exc}"
        h.check("AGN-INT-2 conversion_action hỏng byte → không ngoại lệ, cảnh báo, CONV_ACTION_HASH trượt (chỉ giảm)",
                okx, why)
        try:
            facts._read_csv(today)
            raised = None
        except Exception as exc:  # noqa: BLE001
            raised = exc
        h.check("AGN-INT-2 _read_csv file hỏng → T.DataError (lỗi dữ liệu có tên file), không UnicodeDecodeError",
                isinstance(raised, T.DataError), repr(raised))
        today.unlink()
    rd = lambda day, hh: {"event": "RUN_DONE", "detail": {"day": day, "conv_action_hash": hh}}  # noqa: E731
    lines = [rd("2026-10-01", "v2:a"), rd("2026-10-05", "v2:b"), rd("2026-10-20", "v2:c")]
    h.check("U-7 phát lại: mốc băm chỉ từ sổ TRƯỚC ngày phát lại",
            facts.prev_conv_hash(lines, before=date(2026, 10, 6)) == "v2:b"
            and facts.prev_conv_hash(lines) == "v2:c" and facts.prev_conv_hash(lines, before=date(2026, 10, 1)) is None)
    h.check("U-7 phát lại: ngày đổi chỉ từ sổ TRƯỚC ngày phát lại",
            facts.conv_change_since(lines, before=date(2026, 10, 6)) == date(2026, 10, 5)
            and facts.conv_change_since(lines) == date(2026, 10, 20))


def _t_conv_scope(h: Harness, tmp: Path) -> None:
    """U-3/F1: băm chỉ phần có thể vào CPI (DOWNLOAD hoặc được camp ĐƯỢC QUẢN chọn) + bộ chọn của camp được quản;
    đổi cách băm có phiên bản — không tính là 'cấu hình đổi'."""
    from uac_autopilot import facts
    with fakes.fake_root(tmp / "g3", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        ctx, ctl, pol = _cfg()
        b = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        h0 = facts.conv_action_hash(b)
        h.check("U-3 băm mang phiên bản", h0.startswith(f"{facts.CONV_HASH_VERSION}:"), h0)

        def with_(cfg=None, settings=None):
            b2 = dataclasses.replace(b, settings_latest=settings if settings is not None else b.settings_latest)
            b2._conv_action_config = cfg if cfg is not None else b._conv_action_config
            b2._managed_ids = b._managed_ids
            return facts.conv_action_hash(b2)
        base = list(b._conv_action_config)
        hidden = dict(fakes.conversion_action_row("customers/1110000001/conversionActions/7099", category="PAGE_VIEW",
                                                  status="HIDDEN", include="False", primary="False"),
                      _account=fakes.FAKE_ACCOUNT)
        h.check("U-3 thêm sự kiện HIDDEN PAGE_VIEW tự nhập (không được chọn) → băm KHÔNG đổi",
                with_(cfg=base + [hidden]) == h0)
        inapp = [dict(r, **{"conversionAction.includeInConversionsMetric": "False"})
                 if r.get("conversionAction.resourceName") == fakes.INAPP_ACTION else r for r in base]
        h.check("U-3 đổi action in-app KHÔNG được chọn → băm KHÔNG đổi", with_(cfg=inapp) == h0)
        clone = dict(next(iter(b.settings_latest.values())), **{"campaign.id": "777"})
        h.check("U-3 nhân bản camp KHÔNG quản (cùng action) → băm KHÔNG đổi",
                with_(settings={**b.settings_latest, "777": clone}) == h0)
        sel = {cid: (dict(r, **{"campaign.selectiveOptimization.conversionActions":
                                f"{fakes.INSTALL_ACTION}|{fakes.INAPP_ACTION}"}) if cid == "501" else r)
               for cid, r in b.settings_latest.items()}
        h1 = with_(settings=sel)
        h.check("U-3 camp được quản chọn thêm action → băm đổi", h1 != h0)
        h.check("U-3 action được camp quản chọn: đổi include → băm đổi",
                with_(cfg=inapp, settings=sel) != h1)
        dl = [dict(r, **{"conversionAction.type": "FIREBASE_ANDROID_FIRST_OPEN"})
              if r.get("conversionAction.category") == "DOWNLOAD" else r for r in base]
        h.check("U-3 action install đổi loại (GOOGLE_PLAY_DOWNLOAD → FIREBASE first_open) → băm đổi",
                with_(cfg=dl) != h0)
        st = [dict(r, **{"conversionAction.status": "REMOVED"}) if r.get("conversionAction.category") == "DOWNLOAD"
              else r for r in base]
        h.check("U-3 action install bị gỡ → băm đổi", with_(cfg=st) != h0)
    rd = lambda day, hh: {"event": "RUN_DONE", "detail": {"day": day, "conv_action_hash": hh}}  # noqa: E731
    v1a, v1b = "a" * 64, "b" * 64
    lines = [rd("2026-10-01", v1a), rd("2026-10-03", v1b), rd("2026-10-10", "v2:x"), rd("2026-10-11", "v2:x")]
    h.check("U-3 đổi cách băm (v1 → v2) không phải ngày đổi cấu hình; đổi thật trước đó vẫn giữ",
            facts.conv_change_since(lines) == date(2026, 10, 3), str(facts.conv_change_since(lines)))
    h.check("U-3 mốc băm khác phiên bản → không so (lấy lượt này làm mốc)",
            facts.prev_conv_hash(lines[:2]) is None and facts.prev_conv_hash(lines) == "v2:x")


def _t_direct_probe(h: Harness, tmp: Path) -> None:
    """U-4: đầu dò chìa ghi KHÔNG gửi header MCC cho tài khoản đăng nhập trực tiếp (gửi = 403 giả → báo nhầm P1)."""
    from uac_autopilot import token_health as TH
    c = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs())
    c.direct_accounts = {fakes.FAKE_ACCOUNT}
    bad = TH.client_probe(c, direct_accounts=set())(fakes.FAKE_ACCOUNT)
    h.check("U-4 (đối chứng) header MCC trên tài khoản trực tiếp → 403 → AUTH", bad["status"] == TH.AUTH, str(bad))
    with fakes.fake_root(tmp / "g4", control_mode="SHADOW") as fr:
        p = fr.root / "config" / "projects.json"
        reg = json.loads(p.read_text(encoding="utf-8"))
        reg["projects"][fakes.FAKE_CODE]["google_ads_direct_access"] = True
        p.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        fakes._clear_scope_caches()
        c.calls.clear()
        r = TH.client_probe(c)(fakes.FAKE_ACCOUNT)
        sent = [x["headers"] for x in c.calls if x["kind"] == "search"]
        h.check("U-4 tài khoản khai google_ads_direct_access → đầu dò đọc registry, OK, không header MCC",
                r["status"] == TH.OK and sent and all("login-customer-id" not in x for x in sent), f"{r} {sent}")
    c2 = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs())
    r2 = TH.client_probe(c2, direct_accounts=set())(fakes.FAKE_ACCOUNT)
    h.check("U-4 tài khoản qua MCC vẫn gửi header MCC",
            r2["status"] == TH.OK and any("login-customer-id" in x["headers"] for x in c2.calls), str(r2))


_DL_HEADLINES = ["Alpha one", "Beta two", "Gamma three", "Delta four", "Eps five"]
_DL_DESCS = ["Desc one", "Desc two", "Desc three", "Desc four", "Desc five"]


def _dl_google(direct: bool) -> fakes.FakeGoogleAdsClient:
    """Google giả: `direct` = tài khoản không dưới MCC (lời gọi mang header login-customer-id → 403)."""
    g = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs(), clock=lambda: NOW)
    g.direct_accounts = {fakes.FAKE_ACCOUNT} if direct else set()
    g.add_ad("801", "501", _DL_HEADLINES, _DL_DESCS)
    g.human_edit("501", "target_cpa", 9.0, at=NOW - timedelta(hours=2))
    g.calls.clear()
    return g


def _dl_live(g: fakes.FakeGoogleAdsClient) -> Any:
    """Client THẬT của executor; chỉ tầng HTTP là Google giả (_api / headers / writer là mã thật)."""
    from uac_autopilot import executor
    lc = executor._LiveClient(dict(fakes.FAKE_CREDS), fakes.FAKE_BOT)
    lc._transport = g.transport
    lc.sleep = g.sleep
    return lc


def _dl_set_direct(fr: fakes.FakeRoot, on: bool) -> None:
    """Bật/tắt cờ `google_ads_direct_access` (theo tài khoản: bỏ ở mọi sản phẩm rồi mới bật cho ZZ). Phân loại của ZZ
    đặt bằng giá trị đầu của mỗi chiều bắt buộc trong taxonomy.json (google_ads_pull kiểm phân loại lúc import)."""
    p = fr.root / "config" / "projects.json"
    reg = json.loads(p.read_text(encoding="utf-8"))
    dims = json.loads((fr.root / "config" / "taxonomy.json").read_text(encoding="utf-8")).get("dimensions") or {}
    reg["projects"][fakes.FAKE_CODE]["taxonomy"] = {k: next(iter(v.get("values") or {}), "") for k, v in dims.items()
                                                    if isinstance(v, dict) and v.get("required")}
    for meta in reg["projects"].values():
        if isinstance(meta, dict):
            meta.pop("google_ads_direct_access", None)
    if on:
        reg["projects"][fakes.FAKE_CODE]["google_ads_direct_access"] = True
    p.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    fakes._clear_scope_caches()


def _dl_mcc(g: fakes.FakeGoogleAdsClient) -> list[bool]:
    return ["login-customer-id" in x["headers"] for x in g.calls]


def _t_direct_live(h: Harness, tmp: Path) -> None:
    """U-4b: client THẬT của executor (`_LiveClient`, chỉ thay tầng HTTP bằng Google giả) — đọc camp trước khi ghi,
    chữ ad, nhãn, change_event — và lệnh writer do executor dựng đều theo cờ `google_ads_direct_access` của registry:
    tài khoản không dưới MCC mà nhận header login-customer-id là 403 USER_PERMISSION_DENIED (Google giả làm đúng vậy).
    read_change_events nạp google_ads_pull (chốt sản phẩm lúc import, như runner chạy `run.py --product <MÃ>`) → gốc
    giả đặt PROJECT_CODE; module nạp trong gốc giả không được ở lại cho nhóm sau."""
    loaded = "google_ads_pull" in sys.modules
    try:
        with fakes.fake_root(tmp / "g4b", control_mode="SHADOW", project_env=fakes.FAKE_CODE) as fr:
            _direct_live_checks(h, fr)
    finally:
        if not loaded:
            sys.modules.pop("google_ads_pull", None)


def _direct_live_checks(h: Harness, fr: fakes.FakeRoot) -> None:
    import google_ads_update as gau
    from uac_autopilot import executor
    acct, name = fakes.FAKE_ACCOUNT, f"{fakes.FAKE_CODE}_M1_and_501"
    req = T.WriteRequest(product=fakes.FAKE_CODE, customer_id=acct, campaign_id="501", field=T.Field.DAILY_BUDGET,
                         after=1600.0, expect_before=1500.0, currency=fakes.FAKE_CURRENCY, kpi=None,
                         reason="R6_PULL_TO_CAP GA-ZZ-20261104-01", action_id="GA-ZZ-20261104-01", actor="bot:test")
    _dl_set_direct(fr, True)
    g = _dl_google(direct=True)
    lc = _dl_live(g)
    cur = lc.read_campaign(acct, "501")
    ad = lc.read_ad(acct, "801")
    labels = lc.read_campaign_labels(acct, "501")
    ce = lc.read_change_events(acct, "501", NOW - timedelta(days=14))
    h.check("U-4b khai direct_access: _LiveClient đọc camp / chữ ad / nhãn / change_event đều được",
            cur.get("name") == name and ad.get("headlines") == _DL_HEADLINES and labels == []
            and any(str(x.get("campaign.id")) == "501" for x in ce),
            f"{cur.get('name')} {ad.get('headlines')} {labels} {len(ce)}")
    h.check("U-4b khai direct_access: 4 lời đọc LIVE không mang header MCC",
            len(g.calls) == 4 and not any(_dl_mcc(g)), str(_dl_mcc(g)))
    g = _dl_google(direct=True)
    code, rec = executor._run_writer(req, _dl_live(g), real=False, now=NOW)
    h.check("U-4b khai direct_access: lệnh writer executor dựng (chạy thử) → DRY_RUN_OK, không header MCC",
            code == 0 and rec.get("outcome") == "DRY_RUN_OK" and g.kinds() == ["search", "validate"]
            and not any(_dl_mcc(g)), f"{code} {rec.get('outcome')} {rec.get('error')} {g.kinds()}")
    # đối chứng: cùng tài khoản trực tiếp ở Google nhưng registry KHÔNG khai cờ → header MCC → 403
    _dl_set_direct(fr, False)
    g = _dl_google(direct=True)
    h.raises("U-4b (đối chứng) bỏ cờ direct_access → đọc camp nhận 403, không nuốt lỗi", gau.ApiError,
             _dl_live(g).read_campaign, acct, "501")
    h.check("U-4b (đối chứng) lời đọc mang header MCC", bool(g.calls) and all(_dl_mcc(g)), str(g.calls[:1]))
    g = _dl_google(direct=True)
    code, rec = executor._run_writer(req, _dl_live(g), real=False, now=NOW)
    h.check("U-4b (đối chứng) bỏ cờ → writer dừng ở bước đọc (403), không validate/ghi",
            rec.get("outcome") != "DRY_RUN_OK" and g.kinds() == ["search"] and "403" in str(rec.get("error")),
            f"{rec.get('outcome')} {rec.get('error')} {g.kinds()}")
    # tài khoản qua MCC (không khai cờ, Google không đòi trực tiếp) → vẫn gửi header MCC, đọc được
    g = _dl_google(direct=False)
    cur = _dl_live(g).read_campaign(acct, "501")
    h.check("U-4b tài khoản qua MCC: _LiveClient vẫn gửi header MCC, đọc được",
            cur.get("name") == name and bool(g.calls) and all(_dl_mcc(g)), str(_dl_mcc(g)))


def _t_preflight_write_key(h: Harness, tmp: Path) -> None:
    """F6: preflight trên runner kiểm cả chìa GHI của bot (không chỉ chìa đọc)."""
    from uac_autopilot import token_health as TH
    E, R = _E(), _R()
    ok_read = lambda a: {"account": a, "status": TH.OK, "currency": fakes.FAKE_CURRENCY, "why": ""}  # noqa: E731
    with fakes.fake_root(tmp / "g6", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        sess = E._session(T.RunSlot.ADHOC, NOW)
        bot = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs())
        bot.script["oauth"] = ["invalid_grant"] * 5
        pr = R.preflight_token_probes(sess, opener=lambda pol: bot, runner=lambda *a, **k: None)
        h.check("F6 runner: preflight có 2 đầu dò (đọc + ghi)", len(pr) == 2, str(len(pr)))
        probs = R.preflight(sess, token_probes=[ok_read, pr[1]])
        h.check("F6 chìa ghi của bot bị thu hồi → preflight liệt kê (dù chìa đọc khoẻ)",
                any("hết hạn" in x for x in probs), str(probs))
        h.check("F6 đầu dò chìa ghi không gọi ghi/validate", not bot.real_writes() and not bot.validations())

        def boom(pol):
            raise T.ConfigError("thiếu bot_identity")
        pr2 = R.preflight_token_probes(sess, opener=boom, runner=lambda *a, **k: None)
        probs2 = R.preflight(sess, token_probes=[ok_read, pr2[1]])
        h.check("F6 không mở được client ghi → preflight liệt kê, không ném",
                any("chìa ghi" in x for x in probs2), str(probs2))
        s_off = E._session(T.RunSlot.ADHOC, NOW, is_runner=False)
        h.check("F6 máy không phải runner: chỉ đầu dò đọc",
                len(R.preflight_token_probes(s_off, opener=lambda pol: bot, runner=lambda *a, **k: None)) == 1)


def _t_rebuild_rollback(h: Harness, tmp: Path) -> None:
    """U-8: pha dựng lại nền CPI — lệnh HOÀN làm tăng chi cũng cần T2 (không chỉ lệnh tăng thường)."""
    from uac_autopilot import classify, facts
    R = _R()
    with fakes.fake_root(tmp / "g8", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        ctx, ctl, pol = _cfg()
        b = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        h0 = facts.conv_action_hash(b)
        g = lambda days: facts.integrity_gate(ctx, ctl, pol, b, as_of=AS_OF, prev_conv_action_hash=h0,  # noqa: E731
                                              user_ads={c: 1.0 for c in ctl.cells},
                                              conv_changed_on=AS_OF - timedelta(days=days))
        r20, r40 = g(20), g(40)
        sess = R.open_session(fakes.FAKE_CODE, slot=T.RunSlot.ADHOC, now=NOW, report_only=True, is_runner=False)
        a = R.analyze(sess)
        d = T.direction_of("daily_budget", 200.0, 260.0)
        rb = T.Proposal(product=fakes.FAKE_CODE, customer_id=fakes.FAKE_ACCOUNT, campaign_id="502",
                        app_id=fakes.FAKE_APP, cell=fakes.CELL_M1, rule_id=T.RuleId.WATCH_ROLLBACK,
                        field=T.Field.DAILY_BUDGET, before=200.0, after=260.0,
                        step_pct=T.step_pct("daily_budget", 200.0, 260.0), direction=d, currency=fakes.FAKE_CURRENCY,
                        evidence={"spend_avg7": 250.0}, expectation=None, rollback_condition=None, review_date=None,
                        is_increase=True)
        kw = dict(ctx=ctx, control=ctl, policy=pol, cells=a.cells, quality=a.quality, ledger=sess.ledger, as_of=AS_OF)
        c20 = classify.classify(rb, integrity=r20, **kw)
        c40 = classify.classify(rb, integrity=r40, **kw)
        h.check("U-8 hoàn làm tăng chi trong pha dựng lại nền → ≥ T2",
                r20.conv_action_rebuild and T.max_class(c20.action_class, T.ActionClass.T2) is c20.action_class
                and any("conversion_action" in x for x in c20.reasons), f"{c20.action_class} {c20.reasons}")
        h.check("U-8 ngoài pha: hoàn không mang lý do conversion_action",
                not any("conversion_action" in x for x in c40.reasons), str(c40.reasons))


def _t_assets_stale(h: Harness, tmp: Path) -> None:
    """U-9: asset_content / ad_strength / recommendation cũ hơn cửa sổ asset → không dùng như hiện trạng."""
    from uac_autopilot import facts
    with fakes.fake_root(tmp / "g9", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        _asset_files(fr, AS_OF)
        ctx, ctl, pol = _cfg()
        fresh = facts.load_assets(ctx, ctl, as_of=AS_OF).get("501") or {}
        stale = facts.load_assets(ctx, ctl, as_of=AS_OF + timedelta(days=30)).get("501") or {}
        h.check("U-9 bản chụp mới: có từ chối / ad strength / recommendation",
                fresh.get("assets_disapproved") and fresh.get("ad_strength") and fresh.get("recommendations"))
        h.check("U-9 bản chụp cũ hơn 14 ngày: không từ chối / ad strength / recommendation cũ",
                not stale.get("assets_disapproved") and not stale.get("ad_strength")
                and not stale.get("recommendations"), str(stale)[:300])


def _t_replay_cover(h: Harness, tmp: Path) -> None:
    """U-6: phát lại — lịch sử thay đổi phải PHỦ ngày phát lại (không chỉ 'tới đâu')."""
    from uac_autopilot import facts
    d = date
    h.check("U-6 khoảng hợp nhất chứa ngày → (cuối, đầu)",
            facts._span_covering([(d(2026, 9, 1), d(2026, 9, 30)), (d(2026, 10, 1), d(2026, 11, 5))],
                                 d(2026, 10, 3)) == (d(2026, 11, 5), d(2026, 9, 1)))
    h.check("U-6 ngày trước mọi khoảng → không phủ",
            facts._span_covering([(d(2026, 10, 9), d(2026, 11, 7))], d(2026, 10, 1)) == (None, d(2026, 10, 9)))
    h.check("U-6 khoảng thủng giữa → ngày rơi vào lỗ không phủ",
            facts._span_covering([(d(2025, 1, 1), d(2025, 8, 12)), (d(2026, 10, 9), d(2026, 11, 7))],
                                 d(2026, 1, 5))[0] is None)
    with fakes.fake_root(tmp / "g6r", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        ctx, ctl, pol = _cfg()
        b = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        b._replay = {"cover": {fakes.FAKE_ACCOUNT: None}, "cover_from": {fakes.FAKE_ACCOUNT: AS_OF + timedelta(days=3)}}
        c = _check(facts.integrity_gate(ctx, ctl, pol, b, as_of=AS_OF, user_ads={x: 1.0 for x in ctl.cells}),
                   T.IntegrityCheckId.CHANGE_EVENTS_TODAY)
        h.check("U-6 lịch sử bắt đầu SAU ngày phát lại → CHANGE_EVENTS_TODAY trượt, nói rõ",
                not c.ok and "chỉ bắt đầu từ" in c.detail, c.detail)


def _t_replay_lookahead(h: Harness, tmp: Path) -> None:
    """U-10: phát lại không mang cột Google tự tính / giá trị không dựng ngược được / sổ máy của tương lai sang."""
    from uac_autopilot import facts
    tz = timezone(timedelta(hours=7))
    at = datetime(2026, 10, 1, tzinfo=tz)
    until = datetime(2026, 10, 3, tzinfo=tz)
    fut = [{"campaign.id": "1", "campaign.status": "PAUSED", "campaign.primaryStatus": "PAUSED",
            "campaign.biddingStrategySystemStatus": "PAUSED", "campaign.primaryStatusReasons": "CAMPAIGN_PAUSED",
            "campaign.targetCpa.targetCpaMicros": "12"},
           {"campaign.id": "2", "campaign.status": "ENABLED", "campaign.primaryStatus": "LEARNING",
            "campaign.targetCpa.targetCpaMicros": "12"}]

    def st(h_, cid, f, b, a):
        return {"ts": at + timedelta(hours=h_), "campaign_id": cid, "field": f, "before": b, "after": a}
    steps = [st(2, "1", "status", "ENABLED", "PAUSED"), st(3, "1", "target_cpa", None, 10.0),
             st(5, "1", "target_cpa", 10.0, 12.0), st(2, "2", "status", "PAUSED", "ENABLED"),
             st(3, "2", "target_cpa", 8.0, 10.0), st(5, "2", "target_cpa", None, 12.0)]
    unk: list = []
    rows = {r["campaign.id"]: r for r in facts.reconstruct_snapshot(fut, steps, at=at, until=until,
                                                                   day=at.date(), unknown=unk)}
    r1, r2 = rows["1"], rows["2"]
    h.check("U-10 camp bật lại lúc 00:00 → primaryStatus / bidding status / reasons để trống (không lấy của ngày sau)",
            r1["campaign.status"] == "ENABLED" and r1["campaign.primaryStatus"] is None
            and r1["campaign.biddingStrategySystemStatus"] is None and r1["campaign.primaryStatusReasons"] is None,
            str(r1))
    h.check("U-10 camp đang tạm dừng lúc 00:00 → primaryStatus suy từ trạng thái dựng ngược (PAUSED)",
            r2["campaign.status"] == "PAUSED" and r2["campaign.primaryStatus"] == "PAUSED", str(r2))
    h.check("U-10 bước đổi SỚM NHẤT thiếu giá trị trước → trường để trống + ghi vào unknown",
            r1["campaign.targetCpa.targetCpaMicros"] is None and unk == [("1", "target_cpa")], f"{r1} {unk}")
    h.check("U-10 bước sau thiếu giá trị trước không che giá trị của bước sớm nhất",
            r2["campaign.targetCpa.targetCpaMicros"] == 8.0, str(r2))
    cut = datetime(2026, 10, 1, tzinfo=tz)
    lines = [{"ts": "2026-09-30T16:59:00+00:00", "event": "APPLIED"}, {"ts": "2026-09-30T17:00:00+00:00"},
             {"ts": "2026-10-02T03:00:00+00:00"}, {"ts": "hỏng"}]
    h.check("U-10 sổ máy trong phát lại: chỉ dòng trước 00:00 ngày phát lại",
            [x["ts"] for x in facts._ledger_before(lines, cut) or []] == ["2026-09-30T16:59:00+00:00"])
    d19, d20 = date(2026, 10, 19), date(2026, 10, 20)
    with fakes.fake_root(tmp / "u10", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=fakes.FAKE_AS_OF, days=60, with_ga4=False)
        name501 = next(s.name for s in fakes.default_campaign_specs() if s.campaign_id == "501")
        fakes._write_csv(fakes.gads_file(fr, "ui_change_history", "2026-09-01_2026-11-05"),
                         [_ui_row("2026-10-20 10:15:00", fakes.FAKE_HUMAN, name501, "",
                                  "CPA Mục tiêu đã tăng từ 9,5 lên 10")], UI_HEADER)
        ctx, ctl, pol = _cfg()
        b = facts.load_facts(ctx, ctl, pol, as_of=d20, replay=True)
        rp = getattr(b, "_replay", {}) or {}
        managed = [c for c in b.settings_latest if c in ctl.campaigns]
        h.check("U-10 ảnh chụp dựng ngược: camp được quản không mang primaryStatus/bidding status của ngày sau",
                bool(managed) and all(not (b.settings_latest[c].get("campaign.biddingStrategySystemStatus"))
                                      for c in managed)
                and all(b.settings_latest[c].get("campaign.primaryStatus") in (None, "PAUSED", "REMOVED")
                        for c in managed), str({c: b.settings_latest[c].get("campaign.primaryStatus")
                                                for c in managed}))
        h.check("U-10 bước trong ngày trên camp không dựng được điều kiện (G11) → ngày một phần, nói rõ",
                rp.get("partial") is True and "501" in (rp.get("eligibility_unknown") or [])
                and any("G11" in w and "501" in w for w in rp.get("partial_why") or []), str(rp.get("partial_why")))
        rp19 = getattr(facts.load_facts(ctx, ctl, pol, as_of=d19, replay=True), "_replay", {}) or {}
        h.check("U-10 ngày không có bước nào cần chấm điều kiện → không gắn một phần vì G11 (vẫn liệt kê camp)",
                not any("G11" in w for w in rp19.get("partial_why") or []) and rp19.get("eligibility_unknown"),
                str(rp19.get("partial_why")))
        b2 = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        acct = fakes.FAKE_ACCOUNT
        ug = {x: 1.0 for x in ctl.cells}
        b2._replay = {"cover": {acct: AS_OF + timedelta(days=1)}, "cover_from": {acct: AS_OF - timedelta(days=30)},
                      "snapshot_from": {acct: AS_OF + timedelta(days=5)}}
        c = _check(facts.integrity_gate(ctx, ctl, pol, b2, as_of=AS_OF, user_ads=ug),
                   T.IntegrityCheckId.CHANGE_EVENTS_TODAY)
        h.check("U-10 lịch sử dừng giữa ngày phát lại và ảnh chụp thật → CHANGE_EVENTS_TODAY trượt",
                not c.ok and "cần tới" in c.detail, c.detail)
        b2._replay["cover"] = {acct: AS_OF + timedelta(days=4)}
        c = _check(facts.integrity_gate(ctx, ctl, pol, b2, as_of=AS_OF, user_ads=ug),
                   T.IntegrityCheckId.CHANGE_EVENTS_TODAY)
        h.check("U-10b lịch sử chỉ tới ngày TRƯỚC ảnh chụp thật → trượt (bước của chính ngày chụp không thấy)",
                not c.ok and "cần tới" in c.detail, c.detail)
        b2._replay["cover"] = {acct: AS_OF + timedelta(days=5)}
        c = _check(facts.integrity_gate(ctx, ctl, pol, b2, as_of=AS_OF, user_ads=ug),
                   T.IntegrityCheckId.CHANGE_EVENTS_TODAY)
        h.check("U-10 lịch sử phủ hết ngày chụp ảnh thật → CHANGE_EVENTS_TODAY đạt", c.ok, c.detail)
        # tài khoản thứ hai: camp được quản tạm dừng (không chi 7 ngày) nằm trong ảnh chụp dựng ngược, không lịch sử
        acct_b = "9" * len(str(acct))
        moved = sorted({d.campaign_id for d in b2.days})[-1]
        b3 = facts.load_facts(ctx, ctl, pol, as_of=AS_OF)
        b3.days = [dataclasses.replace(d, customer_id=acct_b, cost=0.0) if d.campaign_id == moved else d
                   for d in b3.days]
        sf = AS_OF + timedelta(days=5)
        b3._replay = {"cover": {acct: sf, acct_b: None}, "cover_from": {acct: AS_OF - timedelta(days=30),
                                                                      acct_b: None},
                      "snapshot_from": {acct: sf, acct_b: sf}}
        c = _check(facts.integrity_gate(ctx, ctl, pol, b3, as_of=AS_OF, user_ads=ug),
                   T.IntegrityCheckId.CHANGE_EVENTS_TODAY)
        h.check("U-10b tài khoản có camp trong ảnh chụp dựng ngược nhưng không chi 7 ngày, không lịch sử → trượt",
                not c.ok and acct_b in c.detail, c.detail)

    # U-10b: bước đổi trong CHÍNH ngày chụp ảnh thật (giờ kéo không ghi) — vẫn dựng ngược đúng / không khớp → để trống
    sd = datetime(2026, 11, 7, tzinfo=tz)
    at5 = datetime(2026, 11, 5, tzinfo=tz)
    fut = [{"campaign.id": "1", "campaign.status": "ENABLED", "campaign.targetCpa.targetCpaMicros": "12"},
           {"campaign.id": "2", "campaign.status": "ENABLED", "campaign.targetCpa.targetCpaMicros": "15"},
           {"campaign.id": "3", "campaign.status": "ENABLED", "campaign.targetCpa.targetCpaMicros": "10"}]
    steps = [{"ts": sd + timedelta(hours=8), "campaign_id": "1", "field": "target_cpa", "before": 10.0, "after": 12.0},
             {"ts": sd + timedelta(hours=8), "campaign_id": "2", "field": "target_cpa", "before": 10.0, "after": 12.0},
             {"ts": sd + timedelta(hours=20), "campaign_id": "3", "field": "target_cpa", "before": 10.0, "after": 11.0},
             {"ts": sd + timedelta(hours=8), "campaign_id": "3", "field": "status", "before": "PAUSED",
              "after": "ENABLED"}]
    pu: list = []
    rows = {r["campaign.id"]: r for r in facts.reconstruct_snapshot(fut, steps, at=at5, until=sd, day=at5.date(),
                                                                   unknown=[], pull_unknown=pu)}
    h.check("U-10b bước trong ngày chụp, ảnh chụp kéo SAU bước → dựng ngược ra giá trị trước (10, không 12)",
            facts._fo(rows["1"]["campaign.targetCpa.targetCpaMicros"]) == 10.0, str(rows["1"]))
    h.check("U-10b bước trong ngày chụp, ảnh chụp kéo TRƯỚC bước → vẫn 10; trạng thái lùi về PAUSED",
            facts._fo(rows["3"]["campaign.targetCpa.targetCpaMicros"]) == 10.0
            and rows["3"]["campaign.status"] == "PAUSED", str(rows["3"]))
    h.check("U-10b ảnh chụp không khớp chuỗi bước của ngày chụp → trường để trống + ghi pull_unknown",
            rows["2"]["campaign.targetCpa.targetCpaMicros"] is None and pu == [("2", "target_cpa")], f"{rows['2']} {pu}")
    # U-10b: ngày phát lại CHƯA có ảnh chụp nào sau nó → ảnh chụp thật của chính ngày đó KHÔNG dùng thẳng
    with fakes.fake_root(tmp / "u10b", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=fakes.FAKE_AS_OF, days=60, with_ga4=False)
        last = fakes.FAKE_AS_OF
        name501 = next(s.name for s in fakes.default_campaign_specs() if s.campaign_id == "501")
        fakes._write_csv(fakes.gads_file(fr, "ui_change_history", "2026-09-01_2026-11-06"),
                         [_ui_row(f"{last.isoformat()} 01:15:00", fakes.FAKE_HUMAN, name501, "",
                                  "CPA Mục tiêu đã tăng từ 7 lên 9,5")], UI_HEADER)
        ctx, ctl, pol = _cfg()
        bl = facts.load_facts(ctx, ctl, pol, as_of=last, replay=True)
        rpl = getattr(bl, "_replay", {}) or {}
        r501 = bl.settings_latest.get("501") or {}
        h.check("U-10b ngày cuối (không ảnh chụp sau): ảnh chụp cùng ngày được DỰNG NGƯỢC, không dùng thẳng",
                bl.settings_snapshot_date == last and r501.get("snapshot_source") == "replay_ui_history"
                and not r501.get("campaign.biddingStrategySystemStatus")
                and r501.get("campaign.primaryStatus") in (None, "PAUSED", "REMOVED"), str(r501)[:300])
        h.check("U-10b ngày cuối: bước 01:15 trong ngày được lùi (tCPA 00:00 = 7)",
                facts._fo(r501.get("campaign.targetCpa.targetCpaMicros")) == 7.0
                and rpl.get("snapshot_from", {}).get(fakes.FAKE_ACCOUNT) == last, f"{r501.get('campaign.targetCpa.targetCpaMicros')} {rpl.get('snapshot_from')}")
        ba = facts.load_facts(ctx, ctl, pol, as_of=last + timedelta(days=1), replay=True)
        h.check("U-10b ngày không có ảnh chụp nào từ ngày đó trở đi → không ảnh chụp ngày đó (SETTINGS_TODAY trượt)",
                ba.settings_snapshot_date != last + timedelta(days=1), str(ba.settings_snapshot_date))


def _t_engine_files(h: Harness, tmp: Path) -> None:
    """U-11: engine_sha tính cả bộ lọc dòng lệnh duyệt (send_email.is_approval_line) — đổi ngữ pháp = về SHADOW."""
    from uac_autopilot import config
    names = {p.resolve().relative_to(_SCRIPTS).as_posix() for p in config.engine_files()}
    h.check("U-11 engine_files có scripts/send_email.py", "send_email.py" in names, str(sorted(names)[:6]))


def _t_precedent_history(h: Harness, tmp: Path) -> None:
    """BUD-1: load_facts dựng chuỗi DÀI cho cổng tiền lệ CPI biên — chi / install từ campaign_daily trước cửa sổ facts,
    ngân sách ngày từ bản xuất lịch sử giao diện (người tăng 501 ngày −90: 1.500 → 1.800)."""
    from uac_autopilot import facts
    with fakes.fake_root(tmp / "bud1", control_mode="SHADOW") as fr:
        sc = fakes.make_scenario(fr, as_of=fakes.FAKE_AS_OF, days=120, with_ga4=False)
        name501 = next(s.name for s in fakes.default_campaign_specs() if s.campaign_id == "501")
        b501 = next(s.budget for s in fakes.default_campaign_specs() if s.campaign_id == "501")
        d_up = fakes.FAKE_AS_OF - timedelta(days=90)
        lo = b501 * 0.8
        rows = [_ui_row(f"{d_up.isoformat()} 10:00:00", fakes.FAKE_HUMAN, name501, "",
                        f"Đã thay đổi Số tiền ngân sách từ {lo:g} thành {b501:g}")]
        fakes._write_csv(fakes.gads_file(fr, "ui_change_history", f"{sc.start.isoformat()}_{sc.end.isoformat()}"),
                         rows, UI_HEADER)
        ctx, ctl, pol = _cfg()
        b = facts.load_facts(ctx, ctl, pol, as_of=fakes.FAKE_AS_OF)
        hist = [d for d in getattr(b, "_history", []) if d.campaign_id == "501"]
        before = [d.budget for d in hist if d.date < d_up]
        after = [d.budget for d in hist if d.date >= d_up]
        h.check("BUD-1 facts: chuỗi dài phủ trước cửa sổ facts (120 ngày dữ liệu > 60 ngày facts)",
                bool(hist) and min(d.date for d in hist) == sc.start and min(d.date for d in b.days) > sc.start,
                str((hist and min(d.date for d in hist), sc.start)))
        h.check("BUD-1 facts: ngân sách ngày từ lịch sử giao diện — trước ngày −90 là mức cũ, từ đó là mức mới",
                before and after and all(abs(x - lo) < 1e-6 for x in before) and all(abs(x - b501) < 1e-6 for x in after),
                str((before[:2], after[:2])))
        h.check("BUD-1 facts: chỉ camp được quản, không đổi bảng sự kiện 60 ngày",
                {d.campaign_id for d in b._history} <= set(ctl.campaigns)
                and min(d.date for d in b.days) >= fakes.FAKE_AS_OF - timedelta(days=60))


def _t_corrupt_optional(h: Harness, tmp: Path) -> None:
    """AGN-INT-2 (vòng chốt): file PHỤ hỏng byte (campaign_daily chỉ trong chuỗi dài, ảnh chụp cài đặt, change_events,
    network, productPerf, conv_action_daily) → analyze vẫn có bundle, không ngoại lệ, giữ đúng lệnh phanh của lượt gốc
    (ZZ giả: 1 lệnh phanh); cổng liên quan trượt (chỉ chiều giảm). conv_action_daily hỏng = như KHÔNG có file (cùng đề
    xuất, cổng INSTALL_ACTION trượt). campaign_daily TRONG cửa sổ vẫn là lỗi dừng lượt có báo (NO_DATA)."""
    from uac_autopilot import run as RN
    garbage = b"\x24\x1a\x9c\x92" + bytes(range(128, 256)) * 40

    def analyze() -> tuple[Any, list, Any]:
        sess = RN.open_session(fakes.FAKE_CODE, slot=T.RunSlot.ADHOC, now=NOW, report_only=True, is_runner=False)
        a = RN.analyze(sess)
        props = [(p.rule_id.value, p.campaign_id, p.after) for p in (a.plan.proposals if a.plan is not None else [])]
        return a, props, sess

    base_props: Any = None
    conv_props: Any = None
    for case in ("baseline", "history_daily", "settings_today", "change_events", "network_daily", "productperf",
                 "conv_daily", "conv_absent"):
        with fakes.fake_root(tmp / f"agn2_{case}", control_mode="SHADOW") as fr:
            sc = fakes.make_scenario(fr, as_of=AS_OF, days=60, with_ga4=(case == "productperf"))
            gate = None
            if case == "history_daily":
                fakes.gads_file(fr, "campaign_daily", f"{(AS_OF - timedelta(days=300)).isoformat()}_"
                                f"{(AS_OF - timedelta(days=100)).isoformat()}").write_bytes(garbage)
            elif case == "settings_today":
                today = [p for p in sc.files["campaign_settings"] if AS_OF.isoformat() in p.name]
                (today or sc.files["campaign_settings"][-1:])[0].write_bytes(garbage)
                gate = T.IntegrityCheckId.SETTINGS_TODAY
            elif case == "change_events":
                sc.files["change_events"][0].write_bytes(garbage)
                gate = T.IntegrityCheckId.CHANGE_EVENTS_TODAY
            elif case == "network_daily":
                sc.files["campaign_network_daily"][0].write_bytes(garbage)
                gate = T.IntegrityCheckId.DAILY_COVERAGE
            elif case == "productperf":
                sc.files["productPerf"][0].write_bytes(garbage)
            elif case == "conv_daily":
                sc.files["campaign_conv_action_daily"][0].write_bytes(garbage)
                gate = T.IntegrityCheckId.INSTALL_ACTION
            elif case == "conv_absent":
                sc.files["campaign_conv_action_daily"][0].unlink()
            try:
                a, props, sess = analyze()
                err = None
            except Exception as exc:  # noqa: BLE001
                a, props, sess, err = None, None, None, f"{type(exc).__name__}: {exc}"
            if case == "baseline":
                base_props = props
                h.check("AGN-INT-2 lượt gốc (ZZ giả) có đúng 1 lệnh phanh", err is None and props is not None
                        and len(props) == 1, str((err, props)))
                continue
            if case == "conv_absent":
                h.check("AGN-INT-2 conv_action_daily hỏng = như không có file (cùng đề xuất)", err is None
                        and props == conv_props, str((err, props, conv_props)))
                continue
            ok = err is None and a is not None and a.bundle is not None
            if case == "conv_daily":
                conv_props = props
            else:
                ok = ok and props == base_props
            if gate is not None and ok:
                chk = next((c for c in (a.integrity.checks if getattr(a, "integrity", None) else [])
                            if c.check is gate), None)
                ok = chk is not None and not chk.ok
            h.check(f"AGN-INT-2 {case} hỏng byte → analyze có bundle, không ngoại lệ"
                    + (", giữ lệnh phanh" if case != "conv_daily" else "")
                    + (f", cổng {gate.value} trượt" if gate is not None else ""), ok,
                    str((err, props, base_props)))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("ops")
    with fakes.no_network():
        for name, fn in (("U1", _t_conv_action), ("U2", _t_assets), ("U3", _t_digest), ("U4", _t_token),
                         ("U5", _t_replay), ("U-1/U-7", _t_conv_fresh), ("U-3", _t_conv_scope),
                         ("U-4", _t_direct_probe), ("U-4b", _t_direct_live), ("F6", _t_preflight_write_key),
                         ("U-8", _t_rebuild_rollback),
                         ("U-9", _t_assets_stale), ("U-6", _t_replay_cover), ("U-10", _t_replay_lookahead),
                         ("U-11", _t_engine_files), ("BUD-1", _t_precedent_history),
                         ("AGN-INT-2", _t_corrupt_optional)):
            h.guarded(f"{name} chạy hết", lambda fn=fn: fn(h, tmp))
    return h.result()


if __name__ == "__main__":
    import tempfile
    r = run(Path(tempfile.mkdtemp(prefix="uac_ops_")))
    for f in r.failures:
        print("✗", f)
    print(f"{r.passed}/{r.total}")
    sys.exit(0 if r.passed == r.total else 1)
