"""selftest nhóm stress — hồi quy cho stress test ASA Autopilot 10/11/2026 (báo cáo
products/MA/Reports/UA/asa-autopilot-stress-test_20261110.md). Sản phẩm giả ZZ, client ASA giả, gốc repo giả — offline.

Mỗi ca khoá MỘT hành vi đã chứng minh bằng chạy thật (kịch bản ở stress_cases.py, khung ở stress_lab.py):
  Q1  tăng ngân sách ngày: bước policy, phong bì tháng (AUTO ≤ 120% / chờ duyệt / CẤM > trần bước), khung giờ.
  Q2  CPI tháng > KPI mà camp không tiêu hết ngân sách: KHÔNG cắt ngân sách vô nghĩa; hạ bid (ngưỡng siết 1,0 × KPI ô);
      camp UNKNOWN không bị cắt nhịp chi.
  Q3  CPI ≈ 10% bid CPT (install gồm tải lại/view-through): không tăng bid vì "CPI còn dư".
  Q4  R1 tụt 30%: chỉ hoàn khi quy được cho traffic ASA (tỉ trọng ASA, Android cùng thị trường, thị trường khác).
  Q5  chu trình học: ghi sổ → phán quyết sau thay đổi (tự hoàn) → bộ nhớ → xuất sổ tuần → adapter learning loop.
  Q6  camp mới: tạo PAUSED → ad group → bật, chạy TRỌN nhóm hoặc không chạy (không để camp rỗng).
  Q7  camp chưa phân loại (UNKNOWN, chủ sở hữu 11/11): không phanh / không hạ CPA goal / S5 không mở camp ở thị trường đó;
      cảnh báo + việc người thay cho lệnh.
  E1  Apple 400 lệnh phanh → cảnh báo mất phanh.   E2  lệnh thư sai cú pháp → báo lại, không im lặng.
  E3  phanh CPA goal không bị chính làm tròn chặn.   E4  thiếu ngân sách tháng sau → cảnh báo trước + khi nổ.
  E5  đối soát không DỪNG oan khi Apple ghi "tạo PAUSED" và "bật" cùng giây (thứ tự dòng đảo)."""
from __future__ import annotations

import sys
import traceback
import uuid
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402
from asa_autopilot._selftests import stress_lab as SL  # noqa: E402

UTC = timezone.utc
NOW = SL.NOW
CODE = SL.CODE
R = M.RuleId
APPLIED = M.APPLIED_STATES


def _by(run, rule, **kw):
    out = [a for a in run.actions if a.rule_id == rule]
    for k, v in kw.items():
        out = [a for a in out if (a.entity.campaign_id if k == "cid" else getattr(a, k)) == v]
    return out


def _mail(text: str, frm: str = f"lead@{fakes.FAKE_DOMAIN}"):
    from asa_autopilot.core import commands as C
    return C.InboundMail(from_addr=frm, subject="Re: [ASA] ZZ", text=text, headers={},
                         message_id=f"<{uuid.uuid4().hex}@t>", auth_results="mx.test; dkim=pass header.d=example.test")


def _scale_budget(fd, x: float) -> None:
    fd.CAMPAIGNS = [(c[0], c[1], c[2], c[3], round(c[4] * x, 2), c[5]) for c in fd.CAMPAIGNS]


# ----------------------------------------------------------------------------------------------- Q1
def _t_q1(h: Harness) -> None:
    with SL.world(budget=4000.0):
        r = SL.lap()["run"]
        b = _by(r, R.R5_SCALE, cid="1002", field=M.Field.DAILY_BUDGET)
        h.check("Q1 dự phóng thấp: tăng ngân sách ngày camp chạm trần +20% (bước policy), AUTO, đã áp",
                b and b[0].cls == M.ActionClass.AUTO and b[0].state in APPLIED and abs(b[0].after / b[0].before - 1.2) < 0.01,
                str([(a.before, a.after, a.cls.value, a.state.value) for a in b]))
    with SL.world():
        r = SL.lap()["run"]
        b = _by(r, R.R5_SCALE, cid="1002", field=M.Field.DAILY_BUDGET)
        h.check("Q1 lệnh tăng đẩy dự phóng qua 120% → chờ duyệt (bậc LEADER), không ghi",
                b and b[0].state == M.ActionState.PENDING_APPROVAL and b[0].tier == M.ApprovalTier.LEADER
                and (r.proposal or {}).get("projection_pct_after", 0) > 1.2, str([(a.state.value, a.tier.value) for a in b]))
    with SL.world(budget=4000.0):
        r = SL.lap(datetime(2026, 11, 7, 8, 0, tzinfo=UTC))["run"]
        b = _by(r, R.R5_SCALE, cid="1002", field=M.Field.DAILY_BUDGET)
        h.check("Q1 08:00 (ngoài khung giờ tăng) → HOÃN, không ghi", b and b[0].state == M.ActionState.DEFERRED)
    with SL.world(budget=4000.0, policy_edit=lambda p: p["_default"]["rules"]["R5_scale"].__setitem__("budget_step", 0.60)):
        r = SL.lap()["run"]
        b = _by(r, R.R5_SCALE, cid="1002", field=M.Field.DAILY_BUDGET)
        # đổi theo SPEC v3 §B.4 (gói A4): bước ngân sách v3 là +10% / +20% của thang (budget_step chỉ còn siết qua
        # min với budget_step_strong) → policy 0,60 không còn sinh lệnh +60%; trần cứng 50% vẫn là hằng số writer
        h.check("Q1 policy đòi +60% → máy không sinh lệnh tăng ngân sách > +20% (bước v3), không lệnh nào bị ghi quá 50%",
                all(a.before and float(a.after) / float(a.before) - 1 <= 0.20 + 1e-6 for a in b),
                str([(a.before, a.after, a.state.value) for a in b]))


# ----------------------------------------------------------------------------------------------- Q2
def _t_q2(h: Harness) -> None:
    with SL.world(kpi=1.5, data_edit=lambda fd: _scale_budget(fd, 2.0)):
        r = SL.lap()["run"]
        r7 = _by(r, R.R7_PACING)
        h.check("Q2 camp không tiêu hết ngân sách → KHÔNG cắt ngân sách (cắt không giảm đồng nào)", not r7,
                str([(a.entity.campaign_id, a.before, a.after) for a in r7]))
        h.check("Q2 có dòng 'cân nhắc nhưng không làm' giải thích vì sao không cắt ngân sách",
                any(s["rule_id"] == "R7_PACING" and "không giảm chi" in s["reason_vi"] for s in r.skipped))
        r3 = [a for a in _by(r, R.R3_REPAIR) if a.state in APPLIED]
        h.check("Q2 đòn bẩy là bid: ≥ 10 lệnh hạ bid R3 đã áp", len(r3) >= 10, str(len(r3)))
        h.check("Q2 CPI tháng > KPI → ngưỡng sửa siết về 1,0 × KPI ô (có lệnh ở dải 1,0–1,2)",
                any(1.0 < float(a.evidence.get("ratio") or 0) <= 1.2 and "siết" in a.reason_vi for a in r3))
        h.check("Q2 lý do R3 có tách CPI = CPT ÷ install/tap", any("tách CPI" in a.reason_vi for a in r3))
    with SL.world(kpi=2.4):
        r = SL.plan_only()
        h.check("Q2 camp chưa phân loại (UNKNOWN) không bị cắt nhịp chi", not any(
            a.entity.campaign_id == "2003" for a in _by(r, R.R7_PACING)))


# ----------------------------------------------------------------------------------------------- Q3
def _t_q3(h: Harness) -> None:
    def edit(fd):
        SL.set_row(fd.KEYWORDS, "300013", 5, 2.0)      # zzapp M2: bid 2,0; CPT ≈ 0,45; CPI 0,2 (install > tap)
        SL.set_row(fd.KEYWORDS, "300013", 7, 0.2)
        SL.set_row(fd.KEYWORDS, "300015", 7, 0.12)     # learn xx M2: share 30%, CPI 0,12 = 10% bid 1,2
    with SL.world(data_edit=edit):
        r = SL.lap()["run"]
        up = [a for a in r.actions if a.entity.keyword_id in ("300013", "300015") and a.direction == M.Direction.UP]
        h.check("Q3 CPI = 10% bid (install gồm tải lại/view-through) → KHÔNG tăng bid", not up,
                str([(a.entity.keyword_id, a.before, a.after) for a in up]))
        h.check("Q3 ghi lý do: install/tap > 1, CPI không phản ánh tải mới", any(
            s["rule_id"] == "R5_SCALE" and "install/tap" in s["reason_vi"] and "300015" in s["entity_key"]
            for s in r.skipped))
        r4 = [a for a in _by(r, R.R4_HEADROOM) if a.entity.keyword_id == "300013"]
        h.check("Q3 bid xa trên CPT + share cao → hạ bid theo headroom, sàn 1,3 × CPT (không hạ về CPI)",
                r4 and r4[0].after >= 1.3 * float(r4[0].evidence["cpt28"]) - 0.01 and r4[0].after < r4[0].before,
                str([(a.before, a.after, a.evidence.get("cpt28")) for a in r4]))


# ----------------------------------------------------------------------------------------------- Q4
def _r1_drop(fr, sc, markets, platforms, *, nu=None):
    for p in sorted((fr.root / "products" / CODE).rglob("*productPerf_daily_*.csv")):
        def f(r, as_of=sc["as_of"]):
            d = date.fromisoformat(r["Date"])
            if nu is not None and r["Market"] == "M1" and r["Platform"] == "iOS":
                r["New User1"] = str(nu)
            if r["Market"] in markets and r["Platform"] in platforms and (as_of - d).days < 14:
                r["R1 Rate1"] = str(round(float(r["R1 Rate1"]) * 0.70, 5))
            return r
        SL.edit_csv(p, f)


def _quality(now):
    from asa_autopilot import run as RUN
    return RUN.quality_weekly(CODE, now=now, runner=True, keys=dict(fakes.FAKE_SECRET_KEYS), pull=False, force=True)


def _t_q4(h: Harness) -> None:
    cases = (("chỉ iOS M1 sụt, ASA 17% user mới", {"M1"}, {"iOS"}, None, "NGOAI_ASA", False),
             ("toàn app sụt (Android + mọi thị trường)", {"M1", "M2"}, {"iOS", "Android"}, None, "NGOAI_ASA", False),
             ("chỉ iOS M1 sụt, ASA 37% user mới", {"M1"}, {"iOS"}, 70, "ASA", True))
    for label, mk, pf, nu, verdict, revert in cases:
        with SL.world(budget=4000.0) as (fr, sc, rec):
            c = SL.lap()["client"]
            _r1_drop(fr, sc, mk, pf, nu=nu)
            q = _quality(NOW + timedelta(hours=3))
            m1 = (q["record"] or {}).get("markets", {}).get("M1", {})
            att = (m1.get("detail") or {}).get("attribution") or {}
            h.check(f"Q4 {label}: M1 ĐỎ, quy nguyên nhân = {verdict}",
                    m1.get("state") == "RED" and att.get("verdict") == verdict, f"{m1.get('state')} {att.get('verdict')}")
            r = SL.lap(NOW + timedelta(hours=4), client=c, slot=M.Slot.AFTERNOON)["run"]
            qr = [a for a in _by(r, R.Q_REVERT) if a.cell and a.cell.startswith("M1")]
            h.check(f"Q4 {label}: " + ("hoàn lần tăng 7 ngày ở M1" if revert else "KHÔNG hoàn (chỉ chặn tăng chi)"),
                    (bool(qr) and all(a.state in APPLIED for a in qr)) if revert else not qr,
                    str([(a.entity.key(), a.state.value) for a in qr]))
            if not revert:
                h.check(f"Q4 {label}: cảnh báo nói rõ không do traffic ASA, báo Product kiểm",
                        any(x["kind"] == "CHAT_LUONG" and "KHÔNG quy được cho traffic ASA" in x["text"]
                            for x in r.alerts))
            if "toàn app" in label:
                chk = {c_["check"]: c_ for c_ in att.get("checks") or []}
                h.check("Q4 toàn app sụt: phép thử Android cùng thị trường + thị trường iOS khác đều chỉ ra ngoài ASA",
                        chk.get("android_same_market", {}).get("external") and chk.get("other_ios_markets", {}).get(
                            "external"), str(chk.keys()))


# ----------------------------------------------------------------------------------------------- Q5
def _t_q5(h: Harness) -> None:
    from asa_autopilot import run as RUN
    from asa_autopilot.core import ledger as L
    with SL.world(budget=4000.0) as (fr, sc, rec):
        c = SL.lap()["client"]

        def ed(s):            # learn xx M2 vừa tăng bid: chi ×3, install giữ ⇒ CPI biên xấu ⇒ phải HOÀN
            def f(r):
                if r["campaignId"] == "2002" and r["keyword"] == "learn xx" and r["date"] > "2026-11-07":
                    r["spend"] = str(round(float(r["spend"]) * 3, 4))
                return r
            SL.edit_csv(Path(s["files"]["keyword"]), f)
        SL.advance(fr, c, date(2026, 11, 13), edit=ed)
        _quality(datetime(2026, 11, 12, 13, 35, tzinfo=UTC))
        r8 = SL.lap(datetime(2026, 11, 15, 10, 30, tzinfo=UTC), client=c)["run"]
        w = [x for x in r8.watch if x.verdict == M.Verdict.REVERT]
        rb = [a for a in r8.actions if a.rule_id == R.W_REVERT]
        h.check("Q5 phán quyết sau thay đổi: lệnh tăng bid CPI biên xấu → HOÀN", bool(w), str([(x.action_id, x.verdict)
                                                                                             for x in r8.watch]))
        h.check("Q5 lệnh hoàn tự sinh và đã ghi (bid về mức trước)", rb and rb[0].state in APPLIED
                and abs(float(c.state(rb[0].entity.key()).bid) - float(rb[0].after)) < 0.005)
        h.check("Q5 đối soát sổ ↔ nhật ký Apple khớp sau nhiều ngày", bool((r8.reconcile or {}).get("ok")),
                str({k: v for k, v in (r8.reconcile or {}).items() if isinstance(v, list) and v}))
        lines = SL.ledger()
        ev = {x.get("event") for x in lines}
        h.check("Q5 sổ có PROPOSED/INTENT/EXECUTED/WATCH_RESULT/ROLLED_BACK/MEMORY_UPDATE",
                {"PROPOSED", "INTENT", "EXECUTED", "WATCH_RESULT", "ROLLED_BACK", "MEMORY_UPDATE"} <= ev, str(ev))
        ok, _b, why = L.verify(lines, fakes.FAKE_SECRET_KEYS["ledger"])
        h.check("Q5 chuỗi băm HMAC hợp lệ", ok, why)
        st = (r8.memory.rule_stats or {}).get("R5_SCALE", {})
        h.check("Q5 bộ nhớ học: tỉ lệ HOÀN của R5 được cập nhật", st.get("revert", 0) >= 1, str(st))
        tot = 0
        for wk_now in (datetime(2026, 11, 9, 9, 15, tzinfo=UTC), datetime(2026, 11, 16, 9, 15, tzinfo=UTC)):
            tot += RUN.export_week(CODE, now=wk_now, keys=dict(fakes.FAKE_SECRET_KEYS), runner=True)["lines"]
        h.check("Q5 xuất sổ tuần đã làm sạch cho learning loop", tot > 10, str(tot))
        lp = str(_SCRIPTS / "loops")
        if lp not in sys.path:
            sys.path.insert(0, lp)
        import adapter_asa_autopilot as AAA
        h.check("Q5 adapter learning loop đọc được bản xuất (có hành động đã áp)",
                len(AAA.load_lines(CODE)) > 0 and len(AAA.applied_actions(AAA.load_lines(CODE))) >= 3)


# ----------------------------------------------------------------------------------------------- Q6
def _ctl_struct(budget: float) -> dict:
    """Control giả có khối structure (SPEC v3 §C.3 / §C.5: không khai → không dựng khuôn): M2 opt-in dựng khuôn, khuôn
    chỉ đòi DISCOVERY (ca thiếu Discovery ở M2 của stress)."""
    return SL.struct_control(kpi=2.4, budget=budget)


def _classify_misc(fd) -> None:
    """Camp 2003 (UNKNOWN trong dữ liệu giả) → Category/GENERIC: từ 11/11 S5 không mở camp mới ở thị trường còn camp
    chưa phân loại (Q7), nên ca Q6 (đường tạo camp) dựng M2 đã phân loại đủ."""
    SL.set_row(fd.CAMPAIGNS, "2003", 3, "Category")
    SL.set_row(fd.CAMPAIGNS, "2003", 5, "GENERIC")


def _t_q6(h: Harness) -> None:
    # đổi theo SPEC v3 §C.4.2 mục 1 / §C.5 (gói A3): S5 chỉ dựng khuôn ở thị trường opt-in của control.structure; gộp
    # với bản vá 11/11 (theirs): camp 2003 đã phân loại để S5 không bị chặn vì thị trường còn camp UNKNOWN
    with SL.world(budget=20000.0, control=_ctl_struct(20000.0), data_edit=_classify_misc):
        out = SL.lap()
        r, c = out["run"], out["client"]
        s5 = _by(r, R.S5_NEW_CAMPAIGN)
        h.check("Q6 thị trường thiếu loại camp (M2 Discovery) → nhóm tạo camp chạy TRỌN: tạo → ad group → bật",
                len(s5) >= 4 and all(a.state in APPLIED for a in s5), str([(a.entity.kind.value, a.state.value) for a in s5]))
        cr = [x for x in c.write_calls() if x[0] == "CREATE" and x[1] in ("CAMPAIGN", "ADGROUP")]
        h.check("Q6 camp/ad group mới tạo ở trạng thái PAUSED (bật bằng lệnh riêng sau khi đọc lại)",
                cr and all(str((x[3] or {}).get("status")).upper() == "PAUSED" for x in cr), str(cr))
        camp = [a for a in s5 if a.op == M.Op.CREATE and a.entity.kind == M.EntityKind.CAMPAIGN]
        h.check("Q6 ngân sách ngày khởi điểm vừa quỹ thử nghiệm cho 14 ngày",
                camp and float(camp[0].create_payload["dailyBudgetAmount"]) * 14 <= 0.10 * 20000 + 1e-6)
    with SL.world(control=_ctl_struct(1960.0), data_edit=_classify_misc):
        out = SL.lap()
        r, c = out["run"], out["client"]
        h.check("Q6 quỹ thử nghiệm mỏng (196 USD ⇒ < 10 × KPI ô/ngày) → không mở camp, ghi lý do, không tạo camp rỗng",
                not _by(r, R.S5_NEW_CAMPAIGN) and not any(x[0] == "CREATE" and x[1] == "CAMPAIGN" for x in c.write_calls())
                and any(s_["rule_id"] == "S5_NEW_CAMPAIGN" and "quá mỏng" in s_["reason_vi"] for s_ in r.skipped))
    from asa_autopilot import run as RUN

    def act(i, st, gid, seq):
        a = M.Action(action_id=f"AS-ZZ-20261107-{i:02d}", product=CODE, rule_id=R.S5_NEW_CAMPAIGN,
                     entity=M.EntityRef(M.EntityKind.CAMPAIGN, "new:x"), field=M.Field.STATUS, op=M.Op.SET,
                     before="PAUSED", after="ENABLED", direction=M.Direction.UP, cell="M2|DISCOVERY",
                     group_id=gid, group_seq=seq)
        a.state = st
        return a
    P, B, W = M.ActionState.PROPOSED, M.ActionState.BLOCKED, M.ActionState.PENDING_APPROVAL
    g1 = [act(1, P, "S5-A", 0), act(2, P, "S5-A", 1), act(3, B, "S5-A", 2)]
    g2 = [act(4, P, "S5-B", 0), act(5, W, "S5-B", 1)]
    g3 = [act(6, P, "SCALE-20261107", 0), act(7, B, "SCALE-20261107", 0)]
    RUN._atomic_groups(g1 + g2 + g3)
    h.check("Q6 nhóm nguyên tử: một bước bị chặn ở pha PLAN → CẢ nhóm BLOCKED (bước tạo camp không chạy một mình)",
            all(a.state == B for a in g1), str([a.state.value for a in g1]))
    h.check("Q6 nhóm nguyên tử có bước chờ duyệt → cả nhóm chờ duyệt", all(a.state == W for a in g2))
    h.check("Q6 nhóm đề xuất scale (SCALE-…) không bị gộp số phận", g3[0].state == P)


# ----------------------------------------------------------------------------------------------- Q7
def _t_q7(h: Harness) -> None:
    """Camp chưa phân loại (2003, M2): máy không đụng ở LIVE — trước vá R1 cắt ngân sách 40 → 20 lọt đủ 31 guard."""
    from asa_autopilot import policy as P

    def burn(fd):
        SL.set_row(fd.CAMPAIGNS, "2003", 4, 40.0)      # ngân sách ngày 40
        SL.set_row(fd.KEYWORDS, "300021", 6, 12.0)     # chi 12/ngày, 15 tap, 0 install
        SL.set_row(fd.KEYWORDS, "300021", 7, None)
        SL.set_row(fd.KEYWORDS, "300021", 8, 15)
    with SL.world(kpi=1.5, data_edit=burn):
        r = SL.plan_only()
        hit = [a for a in r.actions if a.entity.campaign_id == "2003"]
        h.check("Q7 camp chưa phân loại chi mà 0 install, LIVE → KHÔNG lệnh nào trên camp (không phanh ngân sách)",
                r.bundle.mode == M.Mode.LIVE and r.facts.integrity_ok and not hit,
                f"{r.bundle.mode.value} {[(a.rule_id.value, a.field.value, a.before, a.after) for a in hit]}")
        al = [x for x in P.unclassified_alerts(r.skipped) if x.get("subject") == "unclassified|C:2003"]
        h.check("Q7 → cảnh báo KHẨN camp chưa phân loại + việc người thay cho lệnh phanh",
                len(al) == 1 and al[0]["urgent"] is True and "M2_ZZ_misc" in al[0]["text"], str(al))

    def hot(fd):
        SL.set_row(fd.KEYWORDS, "300021", 6, 12.0)     # chi 12/ngày, CPI 2,0 (= 1,33 × KPI 1,5)
        SL.set_row(fd.KEYWORDS, "300021", 8, 15)

    def cpa(fr, sc):
        def f(row):
            if row.get("level") == "adgroup" and row.get("adgroup_id") == "20031":
                row["cpa_goal"] = "2.5"
            return row
        SL.edit_csv(Path(sc["files"]["snapshot"]), f)
    with SL.world(kpi=1.5, data_edit=hot, post=cpa):
        r = SL.plan_only()
        hit = [a for a in r.actions if a.entity.campaign_id == "2003"]
        h.check("Q7 camp chưa phân loại CPI 1,33 × KPI, ad group có CPA goal → không R3 hạ CPA goal / bid",
                not hit, str([(a.rule_id.value, a.entity.key(), a.state.value) for a in hit]))
        h.check("Q7 ad group của camp chưa phân loại: lý do 'máy không đụng' (không còn 'thiếu KPI ô')",
                any(s.get("entity_key") == "C:2003/A:20031" and "máy không đụng" in s.get("reason_vi", "")
                    for s in r.skipped))
    # v3: S5 chỉ dựng khuôn ở thị trường opt-in (control.structure) — M2 opt-in để chốt "camp chưa phân loại" là lý do
    with SL.world(budget=20000.0, control=_ctl_struct(20000.0)):
        r = SL.plan_only()
        h.check("Q7 S5: M2 còn camp chưa phân loại → không mở camp mới ở M2 (kể cả đủ quỹ)",
                not [a for a in _by(r, R.S5_NEW_CAMPAIGN) if str(a.cell).startswith("M2|")]
                and any(s.get("rule_id") == "S5_NEW_CAMPAIGN" and "chưa phân loại" in s.get("reason_vi", "")
                        for s in r.skipped), str([(a.cell, a.op.value) for a in _by(r, R.S5_NEW_CAMPAIGN)]))


# ----------------------------------------------------------------------------------------------- E1–E4
def _t_errors(h: Harness) -> None:
    with SL.world(budget=4000.0):
        r = SL.lap(client=SL.fresh_client(fail_4xx=True))["run"]
        h.check("E1 Apple 400 cho lệnh phanh → cảnh báo khẩn mất phanh (không im lặng)",
                any(x["kind"] == "MAT_PHANH" and x.get("urgent") and "HTTP_400" in x["text"] for x in r.alerts))
    with SL.world(budget=4000.0):
        c = SL.lap()["client"]
        out = SL.lap(NOW + timedelta(minutes=40), client=c, slot=M.Slot.POLL, mails=[_mail("Dừng ZZ vì CPI cao nhé")])
        h.check("E2 'Dừng ZZ vì CPI cao nhé' (DUNG + chữ thừa, mã có trong sổ) → DỪNG thật, không chỉ cảnh báo",
                any(x["verb"] == "DUNG" and x["ok"] for x in out["commands"])
                and not any(x["verb"] == "LENH_SAI" for x in out["commands"]), str(out["commands"]))
    with SL.world(budget=4000.0) as (fr, sc, rec):
        c = SL.lap()["client"]
        n0 = len(rec.calls)
        out = SL.lap(NOW + timedelta(minutes=40), client=c, slot=M.Slot.POLL,
                     mails=[_mail("DUNG HOAN ZZ vì CPI cao")])
        res = out["commands"]
        # DESIGN v5 N-d (trả lời tự nhiên BẬT mặc định): ý DỪNG luôn áp (chiều an toàn); phần HOÀN (ghi lên Apple) vẫn
        # giữ ngữ pháp chặt → không hoàn, báo LỆNH SAI nói rõ "đã dừng nhưng chưa hoàn"
        h.check("E2 'DUNG HOAN ZZ vì CPI cao' (DUNG HOAN giữ ngữ pháp chặt) → DỪNG (ý dừng), KHÔNG hoàn, báo LỆNH SAI "
                "'đã dừng nhưng chưa hoàn'",
                any(x["verb"] == "LENH_SAI" and x["stop"] and "CHƯA HOÀN" in x["detail"] for x in res)
                and any(x["verb"] == "DUNG" and x["ok"] for x in res)
                and not any(x["verb"] == "DUNG HOAN" for x in res), str(res))
        h.check("E2 thư cảnh báo khẩn đi ngay (lệnh thư sai cú pháp)",
                any("CANH-BAO" in s and "sai cú pháp" in s for _c, s, _t in rec.calls[n0:]), str(rec.calls[n0:]))
        out = SL.lap(NOW + timedelta(minutes=70), client=c, slot=M.Slot.POLL,
                     mails=[_mail("DUNG ZZ\nDUNG HOAN ZZ vì CPI cao")])
        h.check("E2 cùng thư đã có DUNG hợp lệ → dừng, không báo 'chưa dừng'",
                not any(x["verb"] == "LENH_SAI" for x in out["commands"])
                and any(x["verb"] == "DUNG" and x["ok"] for x in out["commands"]), str(out["commands"]))

    def post(fr, sc):
        SL.edit_csv(Path(sc["files"]["snapshot"]), lambda r: {**r, "cpa_goal": "3.5"}
                    if r["level"] == "adgroup" and r["adgroup_id"] == "10031" else r)
    with SL.world(kpi=1.2, budget=4000.0, post=post):
        r = SL.lap()["run"]
        cpa = [a for a in _by(r, R.R3_REPAIR) if a.field == M.Field.CPA_GOAL]
        h.check("E3 phanh CPA goal −15% không bị làm tròn đẩy vượt trần bước (3,50 → 2,98) và đã áp",
                cpa and abs(cpa[0].after - 2.98) < 0.001 and cpa[0].state in APPLIED,
                str([(a.after, a.state.value, [g.detail for g in a.guards if g.outcome != M.GuardOutcome.PASS])
                     for a in cpa]))
    from asa_autopilot import run as RUN
    ctl = fakes.sample_control(kpi=2.4, budget=4000.0)
    ctl["budget_month"] = {"2026-11": 4000.0}
    with SL.world(control=ctl):
        msg = RUN.next_month_gap(CODE, now=datetime(2026, 11, 25, 9, tzinfo=UTC))
        h.check("E4 ngày 25: ngân sách tháng 12 chưa khai → preflight cảnh báo trước", bool(msg) and "2026-12" in msg,
                str(msg))
        h.check("E4 ngày 10: chưa tới mốc cảnh báo", RUN.next_month_gap(CODE, now=datetime(2026, 11, 10, 9, tzinfo=UTC))
                is None)
        sent = []
        err = RUN.declaration_alert(CODE, M.ConfigError("budget_month cho 2026-12 phải là số > 0"),
                                    now=datetime(2026, 12, 1, 10, tzinfo=UTC),
                                    sender=lambda code, m: sent.append(str(m.get("Subject", ""))))
        h.check("E4 lượt theo lịch nổ vì lỗi khai báo → thư [ASA-CANH-BAO] đi ngay", err is None and sent
                and "CANH-BAO" in sent[0] and "khai báo" in sent[0], str(sent))


def _t_reconcile_order(h: Harness) -> None:
    """E5 — Apple ghi "tạo camp PAUSED" và "bật camp" cùng giây; dòng bật đứng TRƯỚC dòng tạo (sắp không ổn định) ⇒
    trước 10/11 lệnh tạo "nuốt" dòng bật ⇒ lệnh bật thành "sổ có mà Apple không có" ⇒ máy DỪNG oan (thấy ở S05 ngày 22)."""
    import pandas as pd
    from types import SimpleNamespace
    from asa_autopilot import reconcile as RC
    ts = datetime(2026, 11, 7, 10, 30, tzinfo=UTC)
    ent = {"kind": "CAMPAIGN", "campaign_id": "new:M2_ZZ_Discovery_auto"}
    acts = {"AS-ZZ-20261107-09": {"action_id": "AS-ZZ-20261107-09", "state": "EXECUTED", "op": "CREATE",
                                  "field": "existence", "after": {"name": "x", "status": "PAUSED"}, "entity": ent,
                                  "executed_at": ts.isoformat(), "write": {"created_id": "700004"}},
            "AS-ZZ-20261107-12": {"action_id": "AS-ZZ-20261107-12", "state": "EXECUTED", "op": "SET", "field": "status",
                                  "before": "PAUSED", "after": "ENABLED",
                                  "entity": {"kind": "CAMPAIGN", "campaign_id": "700004"}, "executed_at": ts.isoformat()}}
    rows = [{"ts": ts, "date": ts.date(), "entity_type": "Campaign", "entity_key": "C:700004", "campaign_id": "700004",
             "adgroup_id": "", "entity_id": "700004", "field": "status", "old_value": "PAUSED", "new_value": "ENABLED",
             "user_type": "CUSTOMER", "modified_by": "777001", "is_bot": True},
            {"ts": ts, "date": ts.date(), "entity_type": "Campaign", "entity_key": "C:700004", "campaign_id": "700004",
             "adgroup_id": "", "entity_id": "700004", "field": "status", "old_value": "", "new_value": "PAUSED",
             "user_type": "CUSTOMER", "modified_by": "777001", "is_bot": True}]
    facts = SimpleNamespace(changes=pd.DataFrame(rows), as_of=ts.date())
    res = RC.reconcile(facts, SimpleNamespace(actions=acts), SimpleNamespace(timezone="UTC"))
    h.check("E5 đối soát: dòng 'bật' đứng trước dòng 'tạo' cùng giây vẫn khớp đúng lệnh (không DỪNG oan)",
            res.get("ok") and not res.get("ledger_without_apple") and not res.get("bot_without_ledger"),
            str({k: v for k, v in res.items() if isinstance(v, list) and v}))


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("stress")
    for fn in (_t_q1, _t_q2, _t_q3, _t_q4, _t_q5, _t_q6, _t_q7, _t_errors, _t_reconcile_order):
        try:
            fn(h)
        except Exception:  # noqa: BLE001
            h.check(f"{fn.__name__} không ném lỗi", False, traceback.format_exc()[-1500:])
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    p, t, f = run(Path("."))
    print(f"stress: {p}/{t}")
    sys.exit(0 if p == t else 1)
