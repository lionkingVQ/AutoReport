"""selftest nhóm e2e — trọn vòng ASA Autopilot trên sản phẩm giả ZZ (app anh em YY cùng org giả).

Offline tuyệt đối: gốc repo giả (fakes.fake_root), CSV giả (fake_data.make_scenario), client ASA GIẢ
(fake_client.FakeAsaClient), không ngủ, không gửi thư (hàm gửi bị thay bằng bộ ghi). Kịch bản:
  A  SHADOW (chưa kích hoạt, máy không giữ khoá) ⇒ kế hoạch + báo cáo qua report_lint, 0 lời gọi client, không sổ.
  B  Kích hoạt giả: máy GIỮ khoá (ASA, ZZ) trong sổ khoá GIẢ + dòng ACTIVATE với 4 mã băm hiện hành ⇒ LIVE.
  C  LIVE: tự kiểm writer (A6) trước, lệnh AUTO chạy, đọc lại khớp, sổ hợp lệ; harvest cặp nguyên tử; vượt mức tự
     vượt ⇒ NEEDS_APPROVAL + thư đề xuất (dựng, không gửi thật).
  D  DUYET: sai domain / sai mã / mã trong phần trích dẫn ⇒ từ chối; đúng ⇒ lượt poll chạy việc đã duyệt; dùng lại ⇒ từ chối.
  F  DUNG HOAN ⇒ hoàn các lần tăng + dừng; TIEPTUC ⇒ chạy tiếp; KICHHOAT bậc thấp ⇒ từ chối; DUNG ⇒ dừng, không ghi.
  E  Đọc lại lệch ⇒ KILL, lượt sau không ghi.
  G  Watch HOÀN ⇒ lệnh hoàn tự sinh và chạy.
  H  "Mượn số": file mang mã khác bị product.assert_owner chặn; dòng app YY không lọt facts ZZ.
  I  Quét chữ engine: không mã sản phẩm / adamId / orgId / thị trường thật.
  J  Mô phỏng 30 ngày: không duyệt thì dự phóng sau lệnh ≤ mức tự vượt, không bao giờ > trần cứng.
  K  (SPEC v3, gói Z) thư TEST → phiếu trả lời có mã → DUYET <mã test> <mã> → TEST_CONFIRM (mã sai → không)."""
from __future__ import annotations

import csv
import json
import re
import shutil
import sys
import uuid
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402

UTC = timezone.utc
AS_OF = date(2026, 11, 5)
NOW = datetime(2026, 11, 7, 10, 30, tzinfo=UTC)
CODE = fakes.FAKE_CODE
LINT_CFG = ("report_lint.json", "team-roster.md", "terminology.json", "markets.json")
LEAD = f"lead@{fakes.FAKE_DOMAIN}"
OWNER = f"owner@{fakes.FAKE_DOMAIN}"


def _noop(_s: float) -> None:
    return None


class _SendRecorder:
    def __init__(self):
        self.calls: list[tuple] = []

    def __call__(self, code: str, msg: Any) -> None:
        self.calls.append((code, str(msg.get("Subject", ""))))
        return None


def _prep(fr: Any, **knobs: Any) -> dict:
    from asa_autopilot import fake_data
    for n in LINT_CFG:
        src = fakes.REAL_ROOT / "config" / n
        if src.exists():
            shutil.copyfile(src, fr.root / "config" / n)
    return fake_data.make_scenario(fr, as_of=knobs.pop("as_of", AS_OF), **knobs)


def _activate(fr: Any, now: datetime, *, quality_week: bool = True) -> dict:
    """Máy (selftest) GIỮ khoá (ASA, ZZ) trên gốc giả này (sổ khoá GIẢ _selftests.CLAIMS — D3, thay "runner = máy hiện
    tại"); ghi ACTIVATE với 4 mã băm hiện hành vào sổ của gốc giả. `quality_week`: chạy luôn job chất lượng tuần (không
    kéo) để sổ có kết quả tuần — lượt hằng ngày đòi kết quả đó mới cho tăng chi."""
    from asa_autopilot import config, paths, run as RUN
    from asa_autopilot._selftests import grant
    from asa_autopilot.core import ledger as L
    grant(fr.root, CODE)
    b = config.load_bundle(CODE, now=now)
    L.append(paths.ledger_dir(CODE, ensure=True),
             [L.entry(M.LedgerEvent.ACTIVATE, product=CODE, hashes=dict(b.hashes), handle="ZzOwner", source="selftest")],
             key=fakes.FAKE_SECRET_KEYS["ledger"], now=now)
    if quality_week:
        RUN.quality_weekly(CODE, now=now, runner=True, keys=dict(fakes.FAKE_SECRET_KEYS), pull=False)
    return dict(b.hashes)


def _mail(frm: str, text: str, *, dkim: bool = True) -> Any:
    from asa_autopilot.core import commands as C
    return C.InboundMail(from_addr=frm, subject="Re: ZZ", text=text, headers={}, message_id=f"<{uuid.uuid4().hex}@t>",
                         auth_results="mx.test; dkim=pass header.d=example.test" if dkim else None)


def _lines() -> list[dict]:
    from asa_autopilot import paths
    from asa_autopilot.core import ledger as L
    return L.read(paths.ledger_dir(CODE))


def _state(now: datetime):
    from asa_autopilot.core import ledger as L
    return L.derive_state(_lines(), now=now)


def _bundle(now: datetime):
    from asa_autopilot import config
    return config.load_bundle(CODE, now=now, ledger_state=_state(now))


def _by_rule(run: Any, rule: M.RuleId, **kw: Any) -> list:
    out = [a for a in run.actions if a.rule_id == rule]
    for k, v in kw.items():
        out = [a for a in out if getattr(a, k) == v]
    return out


# ----------------------------------------------------------------------------------------------- A–D, F
def _t_main(h: Harness) -> None:
    from asa_autopilot import paths, run as RUN
    from asa_autopilot.core import commands as C, ledger as L
    from asa_autopilot.fake_client import FakeAsaClient
    rec = _SendRecorder()
    saved_send = RUN.send_mail
    RUN.send_mail = rec
    try:
        with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
            _prep(fr)
            # ---------------- A. SHADOW
            probe = FakeAsaClient()
            out = RUN.cycle(CODE, now=NOW, client=probe, sleep=_noop, worktree_ok=True)
            run = out["run"]
            h.check("A SHADOW: Mode SHADOW khi chưa kích hoạt", run.bundle.mode == M.Mode.SHADOW)
            # ≥ 4 (trước 10/11 là ≥ 5): R7 không còn cắt ngân sách camp KHÔNG chạm ngân sách (cắt vô nghĩa) / camp UNKNOWN
            h.check("A SHADOW: có kế hoạch (≥ 4 lệnh)", len(run.actions) >= 4, str(len(run.actions)))
            h.check("A SHADOW: không lệnh nào ở trạng thái đã áp",
                    not any(a.state in M.APPLIED_STATES for a in run.actions))
            h.check("A SHADOW: lệnh qua guard chỉ vướng G02/G04 → SHADOW_ONLY",
                    any(a.state == M.ActionState.SHADOW_ONLY for a in run.actions))
            h.check("A SHADOW: 0 lời gọi client ASA", probe.calls == [], str(probe.calls[:3]))
            h.check("A SHADOW: máy không giữ khoá → không tạo sổ", not paths.ledger_dir(CODE).exists())
            h.check("A SHADOW: không gửi thư", rec.calls == [], str(rec.calls))
            rep = out.get("report") or {}
            md = Path(rep.get("md_path", "")).read_text(encoding="utf-8") if rep.get("md_path") else ""
            h.check("A báo cáo: tên file đúng khuôn", re.fullmatch(
                r"all_ua_asa_20261107_asa-autopilot-daily_2026-11-07\.md", Path(rep.get("md_path", "x")).name or "")
                is not None, rep.get("md_path", ""))
            h.check("A báo cáo: nằm ở reports_dir của sản phẩm",
                    Path(rep.get("md_path", "")).parent.resolve() == paths.reports_dir(CODE).resolve())
            h.check("A báo cáo: qua report_lint (0 FAIL)", bool((rep.get("lint") or {}).get("ok")),
                    str((rep.get("lint") or {}).get("out", ""))[-400:])
            h.check("A báo cáo: tiêu đề '<Tên SP> ASA Autopilot [DDMM]'",
                    rep.get("subject") == "Synthetic ZZ ASA Autopilot [0711]", rep.get("subject"))
            h.check("A báo cáo: đủ mục §8b",
                    all(s in md for s in ("## 0. Chốt", "## 1. Thẻ chỉ số", "## 1b. Đề xuất scale",
                                          "## 2. Hôm nay máy đã thay đổi gì", "## 3. Kết quả các thay đổi trước",
                                          "## 4. Việc máy đã cân nhắc", "## 5. Máy đã học", "## 6. Cách dừng")))
            h.check("A báo cáo: số kiểu Việt (ngân sách 1.960,00 USD)", "1.960,00 USD" in md)
            h.check("A báo cáo: bảng thay đổi đủ 7 cột",
                    "| Mã | Thực thể | Thay đổi (trước → sau) | Vì sao | Kỳ vọng | Ngày chấm | Điều kiện tự hoàn |" in md)
            h.check("A báo cáo: có cách DUNG + mã đầu chuỗi băm", f"DUNG {CODE}" in md and "Mã đầu chuỗi băm" in md)
            eml = Path(rep.get("eml_path", ""))
            h.check("A thư báo cáo dựng thành .eml nháp", eml.exists() and eml.stat().st_size > 200)

            # ---------------- B. kích hoạt giả
            _activate(fr, NOW)
            from asa_autopilot import run as RUN2
            h.check("B máy giữ khoá (ASA, ZZ) (D3 — thay runner = máy hiện tại)", RUN2.is_runner(CODE)
                    and not RUN2.is_runner("YY") and not RUN2.is_runner())
            h.check("B 4 mã băm khớp ACTIVATE → LIVE", _bundle(NOW).mode == M.Mode.LIVE)

            # ---------------- C. LIVE
            client = FakeAsaClient.from_facts(run.facts)
            out = RUN.cycle(CODE, now=NOW, client=client, sleep=_noop, worktree_ok=True)
            run = out["run"]
            lines = _lines()
            keys = fakes.FAKE_SECRET_KEYS
            h.check("C LIVE: Mode LIVE", run.bundle.mode == M.Mode.LIVE)
            ok, _bad, why = L.verify(lines, keys["ledger"])
            h.check("C sổ: chuỗi băm HMAC hợp lệ", ok, why)
            ev = [(x.get("seq"), x.get("event"), x.get("action_id"), x) for x in lines]
            sc = [x for x in ev if x[1] == "SELFCHECK"]
            h.check("C A6: có dòng SELFCHECK ok", bool(sc) and bool(sc[-1][3].get("ok")), str(sc[-1:]))
            by_id = {a.action_id: a for a in run.actions}
            intents = [x for x in ev if x[1] == "INTENT"]
            h.check("C A6: lệnh ghi đầu tiên là lệnh GIẢM", bool(intents)
                    and by_id[intents[0][2]].direction == M.Direction.DOWN)
            up_exec = [x for x in ev if x[1] == "EXECUTED" and x[2] in by_id
                       and by_id[x[2]].direction == M.Direction.UP]
            h.check("C A6: mọi lệnh TĂNG chạy sau SELFCHECK", bool(sc) and all(x[0] > sc[0][0] for x in up_exec))
            done = [a for a in run.actions if a.state == M.ActionState.EXECUTED]
            h.check("C AUTO: ≥ 5 lệnh đã áp", len(done) >= 5, str([a.action_id for a in done]))
            rb_ok = all(client.state(a.entity.key()) is not None
                        and _same(client.state(a.entity.key()).value(a.field), a.after)
                        for a in done if a.op == M.Op.SET)
            h.check("C đọc lại: giá trị trên client giả = after của mọi lệnh SET", rb_ok)
            harvest = _by_rule(run, M.RuleId.S1_HARVEST)
            kw = [a for a in harvest if a.entity.kind == M.EntityKind.KEYWORD]
            neg = [a for a in harvest if a.entity.kind == M.EntityKind.NEGATIVE]
            h.check("C harvest: cặp nguyên tử từ khoá + negative đều đã áp", bool(kw) and bool(neg)
                    and kw[0].state == M.ActionState.EXECUTED and neg[0].state == M.ActionState.EXECUTED)
            seq_kw = [x[0] for x in ev if x[1] == "EXECUTED" and kw and x[2] == kw[0].action_id]
            seq_neg = [x[0] for x in ev if x[1] == "INTENT" and neg and x[2] == neg[0].action_id]
            h.check("C harvest: negative chỉ chạy sau khi từ khoá đã áp", bool(seq_kw) and bool(seq_neg)
                    and seq_neg[0] > seq_kw[0])
            creates = [c for c in client.write_calls() if c[0] == "CREATE"]
            h.check("C harvest: 1 từ khoá Exact + negative Exact được tạo trên client giả",
                    any(c[1] == "KEYWORD" for c in creates) and any(c[1] == "NEGATIVE" for c in creates))
            pend = [a for a in run.actions if a.state == M.ActionState.PENDING_APPROVAL]
            h.check("C vượt mức tự vượt → NEEDS_APPROVAL", bool(pend) and all(
                a.cls == M.ActionClass.NEEDS_APPROVAL for a in pend))
            camp_key = pend[0].entity.key() if pend else ""
            before_val = pend[0].before if pend else None
            h.check("C việc chờ duyệt KHÔNG ghi", bool(pend) and _same(client.state(camp_key).value(pend[0].field),
                                                                    before_val))
            pm = out.get("proposal_mail") or {}
            pid = (run.proposal or {}).get("proposal_id")
            tok = pm.get("token")
            h.check("C thư đề xuất: tiêu đề [ASA-DUYET] + dòng DUYET <mã>",
                    str(pm.get("subject", "")).startswith(f"[{M.SUBJECT_TAG}-DUYET]")
                    and f"DUYET {pid} {tok}" in str(pm.get("text", "")))
            h.check("C thư đề xuất: mã HMAC hợp lệ với phạm vi đề xuất",
                    bool(tok) and C.verify_token(tok, run.proposal["scope"], keys["approval"], now=NOW))
            h.check("C sổ: dòng NOTIFIED giữ phạm vi đề xuất",
                    any(x[1] == "NOTIFIED" and x[3].get("proposal_id") == pid for x in ev))
            from autopilot_core import receipts as _RC
            # thư [ASA-DUYET] xem lại KPI (feasible.reviews — dữ liệu giả có CPI ≈ 0,7 × KPI nên máy đề xuất SIẾT KPI)
            # là thư riêng, không tính vào cặp báo cáo + đề xuất scale
            people = [c for c in rec.calls if not _RC.is_receipt(c[1]) and "xem lại KPI" not in c[1]]
            h.check("C runner LIVE: thư báo cáo + đề xuất đi qua đường gửi (bộ ghi, không mạng)",
                    len(people) == 2 and people[0][1].endswith("[0711]"), str(rec.calls))
            rcpt = [c for c in rec.calls if _RC.is_receipt(c[1])]
            h.check("S3 runner LIVE: chấm chất lượng tuần xong → biên nhận máy-đọc cho máy canh (ZZ ASA QUALITY)",
                    len(rcpt) == 1 and (_RC.parse(rcpt[0][1]) or {}).get("network") == "ASA"
                    and (_RC.parse(rcpt[0][1]) or {}).get("kind") == "QUALITY", str(rcpt))
            h.check("C báo cáo LIVE qua report_lint", bool(((out.get("report") or {}).get("lint") or {}).get("ok")))

            # ---------------- D. DUYET
            t1 = NOW + timedelta(hours=1)
            n_writes = len(client.write_calls())
            bad_dom = _mail("someone@other.test", f"DUYET {pid} {tok}")
            bad_tok = _mail(LEAD, f"DUYET {pid} AAAAAAAAAA")
            quoted = _mail(LEAD, f"Cảm ơn\n\nOn Fri wrote:\n> DUYET {pid} {tok}")
            out = RUN.cycle(CODE, now=t1, slot=M.Slot.POLL, client=client, mails=[bad_dom, bad_tok, quoted],
                            sleep=_noop, worktree_ok=True, force=True)
            res = out["commands"]
            h.check("D DUYET sai domain → từ chối", any(r["verb"] == "DUYET" and not r["ok"] and "domain" in r["detail"]
                                                     for r in res), str(res))
            h.check("D DUYET sai mã → từ chối", any(r["verb"] == "DUYET" and not r["ok"] and "mã" in r["detail"]
                                                  for r in res), str(res))
            h.check("D mã nằm trong phần trích dẫn → không thành lệnh", len(res) == 2, str(res))
            h.check("D chưa duyệt hợp lệ → không ghi thêm", len(client.write_calls()) == n_writes)
            good = _mail(LEAD, f"DUYET {pid} {tok}")
            out = RUN.cycle(CODE, now=t1 + timedelta(minutes=5), slot=M.Slot.POLL, client=client, mails=[good],
                            sleep=_noop, worktree_ok=True, force=True)
            h.check("D DUYET đúng người đúng bậc → chấp nhận",
                    any(r["verb"] == "DUYET" and r["ok"] for r in out["commands"]), str(out["commands"]))
            h.check("D lượt poll chạy việc đã duyệt (đọc lại = after)",
                    bool(pend) and _same(client.state(camp_key).value(pend[0].field), pend[0].after),
                    str(client.state(camp_key)))
            again = _mail(LEAD, f"DUYET {pid} {tok}")
            out = RUN.cycle(CODE, now=t1 + timedelta(minutes=10), slot=M.Slot.POLL, client=client, mails=[again],
                            sleep=_noop, worktree_ok=True, force=True)
            h.check("D mã duyệt dùng lại → từ chối", any(r["verb"] == "DUYET" and not r["ok"]
                                                       for r in out["commands"]), str(out["commands"]))

            # ---------------- F. DUNG HOAN / TIEPTUC / KICHHOAT / DUNG
            t2 = NOW + timedelta(hours=2)
            up_sets = [a for a in RUN.load_state(paths.ledger_dir(CODE), t2)[1].actions.values()
                       if a.get("state") == "EXECUTED" and a.get("direction") == "UP" and a.get("op") == "SET"]
            out = RUN.cycle(CODE, now=t2, slot=M.Slot.POLL, client=client, mails=[_mail(LEAD, f"DUNG HOAN {CODE}")],
                            sleep=_noop, worktree_ok=True, force=True)
            st = _state(t2)
            rev = [r for r in out["commands"] if r["verb"] == "DUNG HOAN"]
            h.check("F DUNG HOAN: hoàn mọi lần tăng chi (SET) 7 ngày", bool(up_sets) and bool(rev)
                    and len(rev[0].get("reverted") or []) == len(up_sets)
                    and all(r["state"] == "EXECUTED" for r in rev[0]["reverted"]), str(rev))
            h.check("F DUNG HOAN: giá trị trên client về mức trước",
                    all(_same(client.state(a["entity_key"]).value(M.Field(a["field"])), a["before"]) for a in up_sets))
            h.check("F DUNG HOAN: action cha → ROLLED_BACK",
                    all(st.actions[a["action_id"]]["state"] == "ROLLED_BACK" for a in up_sets))
            h.check("F DUNG HOAN: sản phẩm DỪNG (Mode OFF)", st.killed and _bundle(t2).mode == M.Mode.OFF)
            w0 = len(client.write_calls())
            cm = {m["verb"]: m for m in out.get("command_mails") or []}     # lượt vừa DUNG HOAN cấp mã TIEPTUC
            h.check("F vừa DỪNG: runner gửi thư [ASA-TIEPTUC] kèm mã (đường cấp mã có thật)",
                    "TIEPTUC" in cm and cm["TIEPTUC"]["sent"] and f"TIEPTUC {CODE} {cm['TIEPTUC']['token']}"
                    in cm["TIEPTUC"]["text"] and any("TIEPTUC" in c[1] for c in rec.calls), str(cm))
            out = RUN.cycle(CODE, now=t2 + timedelta(minutes=5), client=client, sleep=_noop, worktree_ok=True,
                            force=True, report=False)
            h.check("F đang DỪNG: lượt chính không ghi gì", len(client.write_calls()) == w0)
            out = RUN.cycle(CODE, now=t2 + timedelta(minutes=10), client=client, sleep=_noop, worktree_ok=True,
                            force=True, report=False)
            h.check("F mã TIEPTUC còn hạn → lượt sau KHÔNG cấp lại", not out.get("command_mails"))
            t3 = NOW + timedelta(hours=3)
            from asa_autopilot import run as RR
            ktok, _ks = RR.issue_command_token("KICHHOAT", CODE, now=t3, ledger_dir=paths.ledger_dir(CODE), keys=keys,
                                               state=_state(t3), bundle=_bundle(t3))
            out = RUN.cycle(CODE, now=t3, slot=M.Slot.POLL, client=client, mails=[_mail(LEAD, f"KICHHOAT {CODE} {ktok}")],
                            sleep=_noop, worktree_ok=True, force=True, report=False)
            h.check("F KICHHOAT từ người bậc LEADER → từ chối (cần OWNER)",
                    any(r["verb"] == "KICHHOAT" and not r["ok"] for r in out["commands"]) and _state(t3).killed)
            forged = C.issue_token(RR.command_scope("TIEPTUC", CODE, kill_seq=RR._last_kill_seq(_state(t3))),
                                   keys["approval"])
            out = RUN.cycle(CODE, now=t3 + timedelta(minutes=2), slot=M.Slot.POLL, client=client,
                            mails=[_mail(LEAD, f"TIEPTUC {CODE} {forged}")], sleep=_noop, worktree_ok=True, force=True,
                            report=False)
            h.check("F mã TIEPTUC không hạn/không do runner cấp (khuôn cũ) → từ chối",
                    any(r["verb"] == "TIEPTUC" and not r["ok"] for r in out["commands"]) and _state(t3).killed,
                    str(out["commands"]))
            ttok = cm["TIEPTUC"]["token"] if "TIEPTUC" in cm else ""
            out = RUN.cycle(CODE, now=t3 + timedelta(minutes=5), slot=M.Slot.POLL, client=client,
                            mails=[_mail(LEAD, f"TIEPTUC {CODE} {ttok}")], sleep=_noop, worktree_ok=True, force=True,
                            report=False)
            h.check("F TIEPTUC hợp lệ → chạy tiếp, về LIVE (RESUME + ACTIVATE cùng mã băm)",
                    any(r["verb"] == "TIEPTUC" and r["ok"] for r in out["commands"])
                    and _bundle(t3 + timedelta(minutes=6)).mode == M.Mode.LIVE, str(out["commands"]))
            t4 = NOW + timedelta(hours=4)
            out = RUN.cycle(CODE, now=t4, slot=M.Slot.POLL, client=client, mails=[_mail(LEAD, f"DUNG {CODE}")],
                            sleep=_noop, worktree_ok=True, force=True, report=False)
            w1 = len(client.write_calls())
            h.check("F DUNG → dừng (Mode OFF)", _bundle(t4).mode == M.Mode.OFF
                    and any(r["verb"] == "DUNG" and r["ok"] for r in out["commands"]))
            out = RUN.cycle(CODE, now=t4 + timedelta(minutes=2), slot=M.Slot.POLL, client=client,
                            mails=[_mail(LEAD, f"TIEPTUC {CODE} {ttok}")], sleep=_noop, worktree_ok=True, force=True,
                            report=False)
            h.check("F phát lại thư TIEPTUC cũ (mã đã dùng) → từ chối, vẫn DỪNG",
                    any(r["verb"] == "TIEPTUC" and not r["ok"] for r in out["commands"])
                    and _bundle(t4 + timedelta(minutes=3)).mode == M.Mode.OFF, str(out["commands"]))
            out = RUN.cycle(CODE, now=t4 + timedelta(minutes=4), slot=M.Slot.POLL, client=client,
                            mails=[_mail(OWNER, f"KICHHOAT {CODE} {ktok}")], sleep=_noop, worktree_ok=True, force=True,
                            report=False)
            h.check("F KICHHOAT hợp lệ khi đang DỪNG → chốt cấu hình nhưng KHÔNG gỡ dừng (cần TIEPTUC)",
                    any(r["verb"] == "KICHHOAT" and r["ok"] and "TIEPTUC" in r["detail"] for r in out["commands"])
                    and _bundle(t4 + timedelta(minutes=5)).mode == M.Mode.OFF, str(out["commands"]))
            out = RUN.cycle(CODE, now=t4 + timedelta(minutes=6), slot=M.Slot.POLL, client=client,
                            mails=[_mail(OWNER, f"KICHHOAT {CODE} {ktok}")], sleep=_noop, worktree_ok=True, force=True,
                            report=False)
            h.check("F phát lại KICHHOAT (mã một lần) → từ chối",
                    any(r["verb"] == "KICHHOAT" and not r["ok"] and "đã dùng" in r["detail"]
                        for r in out["commands"]), str(out["commands"]))
            k2, _ = RR.issue_command_token("KICHHOAT", CODE, now=t4, ledger_dir=paths.ledger_dir(CODE), keys=keys,
                                           state=_state(t4), bundle=_bundle(t4))
            t5 = t4 + timedelta(hours=25)
            out = RUN.cycle(CODE, now=t5, slot=M.Slot.POLL, client=client, mails=[_mail(OWNER, f"KICHHOAT {CODE} {k2}")],
                            sleep=_noop, worktree_ok=True, force=True, report=False)
            h.check("F KICHHOAT quá 24 giờ → từ chối (mã hết hạn)",
                    any(r["verb"] == "KICHHOAT" and not r["ok"] for r in out["commands"]), str(out["commands"]))
            out = RUN.cycle(CODE, now=t5 + timedelta(minutes=5), client=client, sleep=_noop, worktree_ok=True,
                            force=True, report=False)
            h.check("F sau DUNG: lượt sau không ghi", len(client.write_calls()) == w1)
            ok, _bad, why = L.verify(_lines(), keys["ledger"])
            h.check("F sổ vẫn hợp lệ sau cả chuỗi lệnh", ok, why)
            h.check("F sổ COMMAND không lưu địa chỉ thư", not any("@" in json.dumps(x.get("detail", ""))
                                                               for x in _lines() if x.get("event") == "COMMAND"))
    finally:
        RUN.send_mail = saved_send


def _same(a: Any, b: Any) -> bool:
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return abs(float(a) - float(b)) < 0.005
    if isinstance(a, str) and isinstance(b, str):
        n = lambda s: "ENABLED" if s.upper() == "ACTIVE" else s.upper()  # noqa: E731
        return n(a) == n(b)
    return a == b


# ----------------------------------------------------------------------------------------------- E
def _t_readback(h: Harness) -> None:
    from asa_autopilot import run as RUN
    from asa_autopilot.fake_client import FakeAsaClient
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        _prep(fr)
        _activate(fr, NOW)
        r0 = RUN.build_run(CODE, now=NOW)
        client = FakeAsaClient.from_facts(r0.facts, readback_override=9.99)
        box = fakes.FakeMailbox()
        out = RUN.cycle(CODE, now=NOW, client=client, sleep=_noop, worktree_ok=True, send=False, report=False,
                        mailer=box)
        states = [r.state for r in out["results"]]
        am = out.get("alert_mail") or {}
        h.check("A4 đọc lại lệch → thư [ASA-CANH-BAO] riêng gửi NGAY qua hộp thư bot (giả)",
                len(box.sent) == 1 and box.sent[0]["subject"].startswith(f"[{M.SUBJECT_TAG}-CANH-BAO]")
                and "đọc lại lệch" in box.sent[0]["subject"] and am.get("sent") is True, str(box.subjects()))
        dung = [a for a in out["run"].alerts if a.get("kind") == "DUNG"]
        h.check("R8 đọc lại lệch dừng máy → vẫn lập DUNG (kill:<sự kiện>:<seq>) nhưng NÉN vào thư DOC_LAI gửi mới",
                len(dung) == 1 and dung[0].get("covered_by") and str(dung[0].get("subject", "")).startswith("kill:")
                and len(box.sent) == 1 and "DỪNG" not in box.sent[0]["subject"]
                and [a.get("kind") for a in am.get("alerts") or []] == ["DOC_LAI"],
                f"{dung} {box.subjects()}")
        h.check("A4 thư cảnh báo không chứa mã duyệt/kích hoạt, có cách DUNG",
                box.sent and f"DUNG {CODE}" in box.sent[0]["text"]
                and not any(w in box.sent[0]["text"] for w in ("DUYET ", "KICHHOAT ", "TIEPTUC ")))
        h.check("A4 sổ có dòng ALERT (đã gửi, khoá cảnh báo, không email)",
                any(x.get("event") == "ALERT" and x.get("sent") and x.get("alert_keys") and "@" not in json.dumps(x)
                    for x in _lines()))
        h.check("E đọc lại lệch → READBACK_MISMATCH", M.ActionState.READBACK_MISMATCH in states, str(states))
        lines = _lines()
        h.check("E đọc lại lệch → dòng KILL + SELFCHECK trượt",
                any(x.get("event") == "KILL" for x in lines)
                and any(x.get("event") == "SELFCHECK" and x.get("ok") is False for x in lines))
        h.check("E các lệnh còn lại bị bỏ (ABORTED), chỉ 1 lần ghi", client.sends == 1
                and all(s in (M.ActionState.ABORTED, M.ActionState.READBACK_MISMATCH, M.ActionState.DEFERRED)
                        for s in states), f"sends={client.sends} {states}")
        h.check("E sau đó Mode OFF", _bundle(NOW + timedelta(minutes=1)).mode == M.Mode.OFF)
        c2 = FakeAsaClient.from_facts(r0.facts)
        RUN.cycle(CODE, now=NOW + timedelta(hours=1), client=c2, sleep=_noop, worktree_ok=True, send=False,
                  report=False, force=True, mailer=box)
        h.check("E lượt sau KHÔNG ghi gì", c2.write_calls() == [], str(c2.write_calls()[:2]))
        h.check("A4 lượt sau (đang DỪNG) → một thư DỪNG", len(box.sent) == 2 and "DỪNG" in box.sent[1]["subject"],
                str(box.subjects()))
        RUN.cycle(CODE, now=NOW + timedelta(hours=2), client=c2, sleep=_noop, worktree_ok=True, send=False,
                  report=False, force=True, mailer=box)
        h.check("A4 cùng cảnh báo trong ngày → không gửi lại (khử trùng theo sổ)", len(box.sent) == 2,
                str(box.subjects()))
        failbox = fakes.FakeMailbox(fail="SMTP lỗi giả")
        out3 = RUN.cycle(CODE, now=NOW + timedelta(days=1), client=c2, sleep=_noop, worktree_ok=True, send=False,
                         report=False, force=True, mailer=failbox)
        h.check("A4 gửi lỗi → ghi ALERT sent=false (lượt sau thử lại), không ném",
                (out3.get("alert_mail") or {}).get("sent") is False
                and any(x.get("event") == "ALERT" and x.get("sent") is False for x in _lines()))


# ----------------------------------------------------------------------------------------------- G
def _t_watch(h: Harness) -> None:
    from asa_autopilot import paths, run as RUN
    from asa_autopilot.core import ledger as L
    from asa_autopilot.fake_client import FakeAsaClient
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        sc = _prep(fr)
        kid = sc["keywords"]["scale"]
        ekey = sc["keyword_keys"][kid]
        xday = AS_OF - timedelta(days=5)
        kfile = Path(sc["files"]["keyword"])
        with kfile.open(encoding="utf-8-sig", newline="") as fh:
            rd = csv.DictReader(fh)
            hdr, rows = rd.fieldnames, list(rd)
        cid, agid = ekey.split("/")[0][2:], ekey.split("/")[1][2:]
        text = next(r["keyword"] for r in rows if r["campaignId"] == cid and r["adGroupId"] == agid)
        for r in rows:          # sau ngày tăng bid: chi gấp 3, install giữ nguyên → CPI biên rất xấu
            if r["campaignId"] == cid and r["adGroupId"] == agid and r["keyword"] == text and r["date"] > xday.isoformat():
                r["spend"] = str(round(float(r["spend"]) * 3, 4))
        with kfile.open("w", encoding="utf-8-sig", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=hdr)
            wr.writeheader()
            wr.writerows(rows)
        ref = M.EntityRef(M.EntityKind.KEYWORD, cid, agid, kid)
        cur = RUN.build_run(CODE, now=NOW).facts.entities[ekey].bid
        prev = round(cur / 1.1, 2)
        a = M.Action(action_id=f"{M.ACTION_PREFIX}-{CODE}-{xday.strftime('%Y%m%d')}-01", product=CODE,
                     rule_id=M.RuleId.R5_SCALE, entity=ref, field=M.Field.BID, op=M.Op.SET, before=prev, after=cur,
                     direction=M.Direction.UP, cell="M1|GENERIC", step_pct=round(cur / prev - 1, 4),
                     reason_vi="thử watch", eval_after_days=3, state=M.ActionState.EXECUTED)
        ts = datetime.combine(xday, datetime.min.time(), tzinfo=UTC) + timedelta(hours=3)
        L.append(paths.ledger_dir(CODE, ensure=True),
                 [L.entry(M.LedgerEvent.PROPOSED, product=CODE, action=a, state="PROPOSED"),
                  L.entry(M.LedgerEvent.EXECUTED, product=CODE, action=a, executed_at=ts.isoformat())],
                 key=fakes.FAKE_SECRET_KEYS["ledger"], now=ts)
        _activate(fr, NOW)
        r0 = RUN.build_run(CODE, now=NOW)
        w = [x for x in r0.watch if x.action_id == a.action_id]
        h.check("G watch phán HOÀN cho lệnh tăng bid có CPI biên xấu",
                bool(w) and w[0].verdict == M.Verdict.REVERT, str([(x.action_id, x.verdict, x.note_vi) for x in r0.watch]))
        rb = [x for x in r0.actions if x.rule_id in (M.RuleId.W_REVERT, M.RuleId.W_HALF_REVERT)
              and x.parent_action_id == a.action_id]
        h.check("G lệnh hoàn tự sinh: trả bid về mức trước", bool(rb) and _same(rb[0].after, prev)
                and rb[0].direction == M.Direction.DOWN, str([(x.action_id, x.before, x.after) for x in rb]))
        client = FakeAsaClient.from_facts(r0.facts)
        RUN.cycle(CODE, now=NOW, client=client, sleep=_noop, worktree_ok=True, send=False, report=False)
        st = _state(NOW)
        h.check("G lệnh hoàn đã ghi + action cha ROLLED_BACK",
                _same(client.state(ekey).bid, prev) and st.actions[a.action_id]["state"] == "ROLLED_BACK",
                f"{client.state(ekey).bid} {st.actions[a.action_id]['state']}")
        h.check("G sổ có WATCH_RESULT cho action cha", any(x.get("event") == "WATCH_RESULT"
                                                          and x.get("action_id") == a.action_id for x in _lines()))


# ----------------------------------------------------------------------------------------------- H
def _t_borrow(h: Harness) -> None:
    import product
    from asa_autopilot import config, facts as F, paths
    with fakes.fake_root() as fr:
        sc = _prep(fr)
        yy_name = paths.cleaned_dir(CODE) / f"asa_campaign_daily_usd_{fakes.FAKE_SIBLING}_2026-10-01_2026-11-05.csv"
        try:
            product.assert_owner(yy_name, code=CODE)
            blocked = False
        except Exception:  # noqa: BLE001 — ProductError
            blocked = True
        h.check("H mượn số: file mang mã app khác bị assert_owner chặn", blocked)
        ok_name = paths.cleaned_dir(CODE) / f"asa_campaign_daily_usd_{CODE}_2026-10-01_2026-11-05.csv"
        h.check("H file đúng mã qua assert_owner", product.assert_owner(ok_name, code=CODE) == ok_name)
        b = config.load_bundle(CODE, now=NOW)
        f = F.load_facts(b, as_of=AS_OF)
        cids = set(str(x) for x in f.daily["campaign_id"].unique())
        h.check("H dòng app YY không lọt facts ZZ (daily)", sc["yy_campaign"] not in cids, str(cids))
        h.check("H dòng app YY không lọt facts ZZ (thực thể)",
                not any(e.ref.campaign_id == sc["yy_campaign"] for e in f.entities.values()))
        st = f.searchterms
        h.check("H search term của YY không lọt facts ZZ",
                st is None or len(st) == 0 or sc["yy_campaign"] not in set(str(x) for x in st["campaign_id"].unique()))


# ----------------------------------------------------------------------------------------------- I
ENGINE_SKIP = re.compile(r"^(fakes|fake_)")


def engine_files() -> list[Path]:
    pkg = _SCRIPTS / "asa_autopilot"
    out = []
    for p in sorted(pkg.rglob("*.py")):
        rel = p.relative_to(pkg).parts
        if "_selftests" in rel or "__pycache__" in rel or ENGINE_SKIP.match(p.name):
            continue
        out.append(p)
    return out + [_SCRIPTS / "asa_update.py", _SCRIPTS / "asa_write_guard.py"]


def _real_identifiers() -> tuple[set, set, set]:
    cfg = json.loads((fakes.REAL_ROOT / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    projs = cfg.get("projects") or {}
    codes = {str(c) for c in projs}
    ids: set[str] = set()
    markets: set[str] = set()
    for p in projs.values():
        if not isinstance(p, dict):
            continue
        for k, v in p.items():
            if re.search(r"(adam|org)_?id", k, re.I) and v:
                for x in (v if isinstance(v, list) else [v]):
                    if re.fullmatch(r"\d{5,}", str(x)):
                        ids.add(str(x))
        for m in p.get("markets") or []:
            markets.add(str(m))
    mk = fakes.REAL_ROOT / "config" / "markets.json"
    if mk.exists():
        try:
            mj = json.loads(mk.read_text(encoding="utf-8-sig"))
            for k in (mj.get("markets") or {}) if isinstance(mj.get("markets"), dict) else []:
                markets.add(str(k))
        except Exception:  # noqa: BLE001
            pass
    markets = {m for m in markets if re.fullmatch(r"[A-Z]{2}", m)}
    return codes, ids, markets


def _roster_handles() -> set:
    """Handle người thật trong config/team-roster.md (cột đầu bảng 'Danh sách')."""
    p = fakes.REAL_ROOT / "config" / "team-roster.md"
    out: set = set()
    if not p.exists():
        return out
    for ln in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*([A-Za-z][A-Za-z0-9]{3,})\s*\|", ln)
        if m and m.group(1) not in ("Handle",):
            out.add(m.group(1))
    return out


def scan_engine(files: list[Path]) -> list[str]:
    codes, ids, markets = _real_identifiers()
    people = _roster_handles()
    hits: list[str] = []
    for p in files:
        text = p.read_text(encoding="utf-8")
        for i, line in enumerate(text.splitlines(), 1):
            if "agnostic-ok" in line:
                continue
            for c in codes:
                if re.search(rf"[\"']{re.escape(c)}[\"']|_{re.escape(c)}_", line):
                    hits.append(f"{p.name}:{i} mã sản phẩm {c}")
            for x in ids:
                if re.search(rf"(?<!\d){x}(?!\d)", line):
                    hits.append(f"{p.name}:{i} ID {x}")
            for m in markets:
                if re.search(rf"[\"']{m}[\"']", line):
                    hits.append(f"{p.name}:{i} thị trường {m}")
            for who in people:
                if re.search(rf"(?<![A-Za-z0-9]){re.escape(who)}(?![A-Za-z0-9])", line):
                    hits.append(f"{p.name}:{i} tên người {who}")
    return hits


def _t_scan(h: Harness) -> None:
    files = engine_files()
    h.check("I quét chữ engine: đủ file (gói + writer + hook)", len(files) >= 20 and all(p.exists() for p in files),
            str(len(files)))
    codes, ids, markets = _real_identifiers()
    h.check("I đọc được danh sách định danh thật để đối chiếu", bool(codes) and bool(ids) and bool(markets))
    hits = scan_engine(files)
    h.check("I engine không chứa mã sản phẩm / adamId / orgId / thị trường thật / tên người", not hits,
            "; ".join(hits[:8]))
    h.check("I đọc được danh sách người (team-roster) để đối chiếu tên", bool(_roster_handles()))


# ----------------------------------------------------------------------------------------------- J
RAW_FIELD = {"bid": "bid.amount", "default_bid": "bidStrategy.bidAmount", "cpa_goal": "cpaGoal.amount",
             "daily_budget": "dailyBudget.value.amount", "status": "status", "search_match": "automatedKeywordsOptIn"}
ENTITY_TYPE = {"CAMPAIGN": "Campaign", "ADGROUP": "AdGroup", "KEYWORD": "Keyword", "NEGATIVE": "NegativeKeyword",
               "AD": "Ad"}


def _echo_history(path: Path, now: datetime, bot_user: str) -> None:
    """Giả lập change history của Apple: bỏ dòng bot giả của kịch bản, thêm đúng các lệnh máy đã gửi (theo sổ)."""
    from asa_autopilot import watch as W
    from asa_autopilot.core import ledger as L
    with path.open(encoding="utf-8-sig", newline="") as fh:
        rd = csv.DictReader(fh)
        hdr, rows = rd.fieldnames, [r for r in rd if r.get("modified_by") != bot_user]
    st = L.derive_state(_lines(), now=now)
    for a in L.executed(st):
        if not any(x.get("event") == "EXECUTED" for x in a.get("history") or []):
            continue
        ref = W.effective_ref(a)
        ts = W.executed_at(a)
        if ref is None or ts is None:
            continue
        kind = ref.kind.value
        eid = {"CAMPAIGN": ref.campaign_id, "ADGROUP": ref.adgroup_id}.get(kind, ref.keyword_id)
        create = a.get("op") == "CREATE"
        rows.append({"event_ts_utc": ts.strftime("%Y-%m-%dT%H:%M:%S.000"), "event_date": ts.date().isoformat(),
                     "ad_account_id": fakes.FAKE_ORG, "product": CODE, "map_basis": "adam", "user_type": "CUSTOMER",
                     "modified_by": bot_user, "transaction_id": f"tx-{a['action_id']}",
                     "event_type": "CREATE" if create else "UPDATE", "entity_type": ENTITY_TYPE.get(kind, kind),
                     "entity_id": eid, "campaign_id": ref.campaign_id, "ad_group_id": ref.adgroup_id or "",
                     "adam_id": fakes.FAKE_ADAM, "entity_name": ref.text or "", "match_type": ref.match_type or "",
                     "field": "(tạo mới)" if create else RAW_FIELD.get(str(a.get("field")), str(a.get("field"))),
                     "old_value": "" if create else str(a.get("before")), "new_value": "" if create else str(a.get("after")),
                     "detail_id": f"{ENTITY_TYPE.get(kind, kind)}.{eid}.tx-{a['action_id']}"})
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=hdr, extrasaction="ignore")
        wr.writeheader()
        wr.writerows(rows)


def _t_sim(h: Harness, days: int = 30) -> None:
    from asa_autopilot import fake_data, paths, run as RUN
    from asa_autopilot.fake_client import FakeAsaClient
    worst, worst_day, over_auto, over_hard, up_when_over = 0.0, None, [], [], []
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        _prep(fr)
        _activate(fr, NOW)
        keys = dict(fakes.FAKE_SECRET_KEYS)
        for d in range(days):
            now = NOW + timedelta(days=d)
            as_of = (now - timedelta(days=2)).date()
            for p in paths.cleaned_dir(CODE).glob("*.csv"):
                p.unlink()
            sc = fake_data.make_scenario(fr, as_of=as_of, overspend=0.85 + 0.03 * d, growth=0.02)
            _echo_history(Path(sc["files"]["change_history"]), now, sc["bot_user"])
            RUN.quality_weekly(CODE, now=now, runner=True, keys=keys, pull=False)   # job tuần: tuần đã chấm → bỏ qua
            run = RUN.build_run(CODE, now=now)
            if run.bundle.mode != M.Mode.LIVE:
                over_hard.append(f"ngày {d}: Mode {run.bundle.mode.value}")
                break
            client = FakeAsaClient.from_facts(run.facts, next_id=700001 + 100 * d)   # id Apple không lặp giữa các ngày
            RUN.execute_run(run, keys=keys, client=client, worktree_ok=True, sleep=_noop)
            al = run.alloc
            base = float(al.projection_month)
            up = 0.0
            for a in run.actions:
                if a.state == M.ActionState.EXECUTED and a.direction == M.Direction.UP:
                    dd = float(a.month_spend_delta or 0.0)
                    up += dd if dd > 0 else (float(a.experiment_cost_cap or 0.0) if a.is_experiment else 0.0)
            pct = (base + up) / float(al.budget_month)
            if up > 0 and pct > worst:
                worst, worst_day = pct, d
            if up > 0 and pct > float(al.auto_ceiling_pct) + 1e-6:
                over_auto.append(f"ngày {d}: {pct:.3f} > {al.auto_ceiling_pct}")
            if pct > 1.5 + 1e-6 and up > 0:
                over_hard.append(f"ngày {d}: {pct:.3f}")
            if up > 0 and base / float(al.budget_month) > float(al.allowed_ceiling_pct) + 1e-6:
                up_when_over.append(f"ngày {d}")
    h.check(f"J mô phỏng {days} ngày chạy hết (không dừng giữa chừng)", not any("Mode" in x for x in over_hard),
            "; ".join(over_hard))
    h.check("J không duyệt: dự phóng sau lệnh tăng ≤ mức tự vượt", not over_auto, "; ".join(over_auto[:5]))
    h.check("J không bao giờ > trần cứng 150%", not [x for x in over_hard if "Mode" not in x], "; ".join(over_hard))
    h.check("J dự phóng đã vượt mức đang được phép → không tăng chi", not up_when_over, "; ".join(up_when_over))
    h.check("J có ngày máy thật sự tăng chi trong trần (phép thử không rỗng)", worst > 0, f"{worst:.3f}@{worst_day}")


# ----------------------------------------------------------------------------------------------- Q (chất lượng tuần)
def _t_quality_job(h: Harness) -> None:
    """Q — chất lượng chấm 1 lần/tuần (Leader MKT 07/11): job tuần đúng thứ/giờ; lượt hằng ngày không kéo/chấm
    productPerf; job ghi sổ + file (runner) / chỉ file (không runner) / không gì (--dry-run); cổng trượt khi thiếu tuần;
    Q_REVERT không lặp mỗi ngày."""
    from asa_autopilot import facts as F, paths, quality as Q, run as RUN
    from asa_autopilot.core import ledger as L
    from asa_autopilot.fake_client import FakeAsaClient
    rec = _SendRecorder()
    saved = (RUN.send_mail, Q.assess_week, F.load_perf, RUN._run_cmd)
    RUN.send_mail = rec
    try:
        with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
            # New User iOS M1 70/ngày ⇒ ASA ≈ 37% user mới: R1 tụt 29% QUY ĐƯỢC cho traffic ASA (quality.attribute) —
            # với 150/ngày (ASA ≈ 17%) mức tụt vượt trần ASA giải thích được ⇒ NGOAI_ASA, không hoàn (stress test 10/11)
            sc = _prep(fr, quality_drop_market="M1", quality_drop="red", quality_drop_new_user=70)
            # D8 (14/11/2026): lịch = autopilot_core.taskreg.plan — người dùng HIỆN TẠI (Interactive, không mật khẩu,
            # không runner cố định); tên task giữ như cũ; giờ theo sổ lịch chung + policy.quality.schedule
            from autopilot_core import taskreg as TRG
            specs = RUN.install_specs(CODE)
            by = {sp.job: sp for sp in specs}
            wk = [sp for sp in specs if "quality-weekly" in sp.arguments]
            h.check("Q lịch: đúng MỘT task tuần, thứ Năm 13:35 (+20/+60 phút thử lại; lệch 5 phút với UAC)",
                    len(wk) == 1 and wk[0].weekday == "Thursday" and list(wk[0].times) == ["13:35", "13:55", "14:35"]
                    and wk[0].name.endswith("QUALITY_WEEKLY"), str([(x.name, x.weekday, x.times) for x in wk]))
            h.check("Q lịch: task hằng ngày (MAIN/AFTERNOON/EVENING/POLL) + EXPORT + LOOP không gọi job chất lượng",
                    all("quality-weekly" not in sp.arguments for sp in specs if sp not in wk) and len(specs) == 7,
                    str(len(specs)))
            main = by.get("MAIN")
            h.check("A9 lịch: MAIN 10:05 thử lại 10:25 + 11:05 (sổ lịch chung), tên task cũ, chạy run.py --product ZZ",
                    main is not None and list(main.times) == ["10:05", "10:25", "11:05"] and main.weekday is None
                    and main.name == "ASA-Autopilot-ZZ-MAIN" and main.arguments[1:3] == ("--product", "ZZ")
                    and main.arguments[0].replace("\\", "/").endswith("scripts/asa_autopilot/run.py"),
                    str(main))
            scr = TRG.register_script(specs)
            h.check("A9 lịch (D8): đăng ký cho NGƯỜI DÙNG HIỆN TẠI — Interactive, Limited, StartWhenAvailable, IgnoreNew, "
                    "2 giờ, chạy cả khi dùng pin; KHÔNG mật khẩu / -User runner",
                    "-LogonType Interactive" in scr and "-RunLevel Limited" in scr and "-StartWhenAvailable" in scr
                    and "IgnoreNew" in scr and "-AllowStartIfOnBatteries" in scr and "-DontStopIfGoingOnBatteries" in scr
                    and "-Password" not in scr and "-User " not in scr and "RUNNER_PASSWORD" not in scr, scr[:300])
            exp = [sp for sp in specs if "export" in sp.arguments]
            h.check("A9/A5 lịch: job EXPORT sổ tuần thứ Hai 09:15 (UAC xuất 09:30)", len(exp) == 1
                    and exp[0].weekday == "Monday" and exp[0].times[0] == "09:15", str(exp))
            lp = [sp for sp in specs if any("loop_job.py" in a for a in sp.arguments)]
            h.check("S4 lịch: LOOP thứ Hai 11:50 gọi autopilot_core/loop_job.py --network ASA", len(lp) == 1
                    and lp[0].weekday == "Monday" and lp[0].times[0] == "11:50" and "--network" in lp[0].arguments
                    and "ASA" in lp[0].arguments, str(lp)[:300])
            h.check("A9 lịch: install_commands = mô tả từng task (in kế hoạch, không đăng ký)",
                    len(RUN.install_commands(CODE)) == 7 and all("ASA-Autopilot-ZZ-" in x for x in RUN.install_commands(CODE)))
            pol0 = fr.load_policy()
            pol_c = json.loads(json.dumps(pol0))
            pol_c["_default"]["quality"]["schedule"].update({"weekday": 3, "time_local": "13:30"})
            fr.write_policy(pol_c)
            h.raises("S2 lịch: giờ QUALITY trùng phút với UAC (T5 13:30 = REFRESH/POLL của UAC) → từ chối lập lịch",
                     M.ConfigError, RUN.install_specs, CODE)
            fr.write_policy(pol0)
            pol = fr.load_policy()
            pol2 = json.loads(json.dumps(pol))
            pol2["_default"]["quality"]["schedule"].update({"weekday": 0, "time_local": "08:05"})
            fr.write_policy(pol2)
            wk2 = [sp for sp in RUN.install_specs(CODE) if "quality-weekly" in sp.arguments]
            h.check("Q lịch: thứ/giờ đọc từ policy.quality.schedule (0 → thứ Hai 08:05)",
                    len(wk2) == 1 and wk2[0].weekday == "Monday" and wk2[0].times[0] == "08:05",
                    str([(x.weekday, x.times) for x in wk2]))
            fr.write_policy(pol)
            pcs = [" ".join(c) for c in RUN.pull_commands(CODE, now=NOW)]
            h.check("Q lượt hằng ngày: bộ lệnh kéo số KHÔNG có productPerf",
                    pcs and not any("productperf" in c.lower() for c in pcs), str(pcs))

            # ---- job tuần chạy khô / không phải runner: không kéo, không ghi sổ
            pulls: list = []
            spy = (lambda cmd: pulls.append(cmd) or {"cmd": "giả", "rc": 0})
            dry = RUN.quality_weekly(CODE, now=NOW, dry_run=True, pull_fn=spy)
            h.check("Q --dry-run: in lệnh productPerf đúng cửa sổ (T2 tuần nền đầu → CN+3), không kéo, không ghi",
                    "powerbi_api_productperf.py" in dry["cmd"][1] and dry["cmd"][-4:] == ["--start", "2026-08-31",
                                                                                         "--end", "2026-11-04"]
                    and pulls == [] and dry["file"] is None and dry["ledger"] is None
                    and not paths.ledger_dir(CODE).exists(), str(dry["cmd"]))
            out_dir = fr.root / "q_out"
            nr = RUN.quality_weekly(CODE, now=NOW, runner=False, out_dir=out_dir, pull_fn=spy)
            h.check("Q không phải runner: chỉ ghi file vào --out, không kéo, không tạo sổ",
                    pulls == [] and Path(nr["file"]).parent == out_dir and Path(nr["file"]).name == "2026-W44.json"
                    and not paths.ledger_dir(CODE).exists(), str(nr.get("file")))
            h.check("Q kết quả tuần: tuần cohort 2026-W44 (26/10–01/11), M1 ĐỎ, M2 XANH, kèm số căn cứ",
                    nr["record"]["week"] == "2026-W44" and nr["record"]["cohort_start"] == "2026-10-26"
                    and nr["record"]["markets"]["M1"]["state"] == "RED"
                    and nr["record"]["markets"]["M2"]["state"] == "GREEN"
                    and nr["record"]["markets"]["M1"]["detail"].get("r1_recent") is not None,
                    json.dumps(nr["record"]["markets"], ensure_ascii=False)[:300])

            # ---- runner, chưa có kết quả tuần: cổng trượt
            _activate(fr, NOW, quality_week=False)
            r0 = RUN.build_run(CODE, now=NOW)
            g = r0.facts.integrity.get("quality_week") or {}
            live_up = [a for a in r0.actions if a.direction != M.Direction.DOWN
                       and a.state in (M.ActionState.PROPOSED, M.ActionState.APPROVED, M.ActionState.SHADOW_ONLY)]
            h.check("Q cổng: chưa có kết quả tuần đáng lẽ đã có → cổng quality_week trượt, không lệnh tăng nào được chạy",
                    not g.get("ok") and not r0.facts.integrity_ok and not live_up
                    and any(a.direction == M.Direction.DOWN for a in r0.actions),
                    f"{g} {[(a.rule_id.value, a.state.value) for a in live_up]}")
            h.check("Q cổng trượt → cảnh báo DU_LIEU nêu 'quality_week'",
                    any(x["kind"] == "DU_LIEU" and "quality_week" in x["text"] for x in r0.alerts))

            # ---- job tuần trên runner: kéo productPerf (giả) + ghi sổ + file; chạy lại cùng tuần → bỏ qua
            res = RUN.quality_weekly(CODE, now=NOW, runner=True, keys=dict(fakes.FAKE_SECRET_KEYS), pull_fn=spy)
            qlines = [x for x in _lines() if x.get("event") == "QUALITY_WEEK"]
            qfile = paths.audit_dir(CODE) / "quality" / "2026-W44.json"
            h.check("Q runner: job tuần gọi đúng lệnh kéo productPerf một lần", len(pulls) == 1
                    and "powerbi_api_productperf.py" in pulls[0][1], str(pulls))
            h.check("Q runner: ghi dòng sổ QUALITY_WEEK (chuỗi băm hợp lệ) + file <audit>/quality/2026-W44.json",
                    len(qlines) == 1 and qlines[0]["week"] == "2026-W44" and qfile.exists()
                    and L.verify(_lines(), fakes.FAKE_SECRET_KEYS["ledger"])[0], str(res.get("error")))
            again = RUN.quality_weekly(CODE, now=NOW + timedelta(hours=3), runner=True,
                                       keys=dict(fakes.FAKE_SECRET_KEYS), pull_fn=spy)
            h.check("Q runner: chạy lại cùng tuần → bỏ qua (không kéo lại, không thêm dòng)",
                    again.get("skipped") and len(pulls) == 1
                    and len([x for x in _lines() if x.get("event") == "QUALITY_WEEK"]) == 1)
            st = _state(NOW)
            h.check("Q sổ: derive_state giữ kết quả tuần mới nhất", (st.quality_week or {}).get("week") == "2026-W44")

            # ---- lượt hằng ngày không chấm/kéo chất lượng
            def _boom(*_a, **_k):
                raise AssertionError("lượt hằng ngày không được chấm/đọc productPerf")
            Q.assess_week, F.load_perf, RUN._run_cmd = _boom, _boom, _boom
            daily_pull: list = []
            pfn = (lambda code, now=None: daily_pull.append(code) or [{"cmd": "giả", "rc": 0}])
            r1 = RUN.build_run(CODE, now=NOW)
            client = FakeAsaClient.from_facts(r1.facts)
            ekey = sc["keyword_keys"][sc["keywords"]["scale"]]
            cur = r1.facts.entities[ekey].bid
            prev = round(cur / 1.1, 2)
            cid, agid, kid = ekey.split("/")[0][2:], ekey.split("/")[1][2:], sc["keywords"]["scale"]
            up = M.Action(action_id=f"{M.ACTION_PREFIX}-{CODE}-20261106-01", product=CODE, rule_id=M.RuleId.R5_SCALE,
                          entity=M.EntityRef(M.EntityKind.KEYWORD, cid, agid, kid), field=M.Field.BID, op=M.Op.SET,
                          before=prev, after=cur, direction=M.Direction.UP, cell="M1|GENERIC",
                          step_pct=round(cur / prev - 1, 4), reason_vi="thử Q_REVERT", eval_after_days=14,
                          state=M.ActionState.EXECUTED)
            ts = NOW - timedelta(days=1)
            L.append(paths.ledger_dir(CODE), [L.entry(M.LedgerEvent.PROPOSED, product=CODE, action=up, state="PROPOSED"),
                                              L.entry(M.LedgerEvent.EXECUTED, product=CODE, action=up,
                                                      executed_at=ts.isoformat())],
                     key=fakes.FAKE_SECRET_KEYS["ledger"], now=ts)
            o1 = RUN.cycle(CODE, now=NOW, client=client, sleep=_noop, worktree_ok=True, send=False, report=False,
                           pull=True, pull_fn=pfn)
            run1 = o1["run"]
            o2 = RUN.cycle(CODE, now=NOW + timedelta(hours=3, minutes=30), slot=M.Slot.AFTERNOON, client=client,
                           sleep=_noop, worktree_ok=True, send=False, report=False, pull=True, pull_fn=pfn)
            h.check("Q lượt MAIN + AFTERNOON chạy trọn mà không chấm/đọc productPerf (hàm chấm bị thay bằng bẫy)",
                    o1.get("run") is not None and o2.get("run") is not None and daily_pull == [CODE, CODE])
            h.check("Q lượt hằng ngày dùng trạng thái tuần trong sổ: cổng qua, M1 ĐỎ (tuần 2026-W44)",
                    run1.facts.integrity["quality_week"]["ok"] and run1.quality["M1"]["state"] == M.QualityState.RED
                    and run1.quality["M1"]["week"] == "2026-W44", str(run1.facts.integrity.get("quality_week")))
            qr1 = [r for r in o1["results"] if r.action_id in {a.action_id for a in _by_rule(run1, M.RuleId.Q_REVERT)}]
            h.check("Q ĐỎ: ngày đầu phát Q_REVERT cho lần tăng ở M1 và đã áp",
                    qr1 and all(r.state == M.ActionState.EXECUTED for r in qr1), str([(r.action_id, r.state) for r in qr1]))
            later = []
            for k in (1, 2, 4):
                ok = RUN.cycle(CODE, now=NOW + timedelta(days=k), client=client, sleep=_noop, worktree_ok=True,
                               send=False, report=False, pull=False)
                rk = ok["run"]
                later.append((k, len(_by_rule(rk, M.RuleId.Q_REVERT)), rk.quality.get("M1", {}).get("week"),
                              any("không phát lại" in str(s.get("reason_vi")) for s in rk.skipped)))
            h.check("Q ĐỎ: các ngày sau (cùng tuần ĐỎ) KHÔNG phát lại Q_REVERT, vẫn dùng trạng thái tuần 2026-W44",
                    all(n == 0 and w == "2026-W44" and sk for _k, n, w, sk in later), str(later))
            thu = RUN.build_run(CODE, now=NOW + timedelta(days=5))       # T5 12/11 sáng: job tuần 13:30 chưa chạy
            h.check("Q sáng thứ Năm (trước job 13:30) vẫn dùng tuần cũ, cổng KHÔNG trượt (hạn CN+5)",
                    thu.facts.integrity["quality_week"]["ok"], str(thu.facts.integrity.get("quality_week")))
            nxt = RUN.build_run(CODE, now=NOW + timedelta(days=6))       # T6 13/11: tới hạn tuần 2026-W45, chưa chấm
            h.check("Q tới hạn tuần kế mà job chưa chạy → cổng trượt (chỉ phanh/giảm)",
                    not nxt.facts.integrity["quality_week"]["ok"], str(nxt.facts.integrity.get("quality_week")))
    finally:
        RUN.send_mail, Q.assess_week, F.load_perf, RUN._run_cmd = saved


# ----------------------------------------------------------------------------------------------- K (phản biện 07/11)
def _t_export(h: Harness) -> None:
    """A5 — bản sổ tuần đã làm sạch → knowledge-base/actions/asa-autopilot/ (chỉ runner, không email/mã lệnh)."""
    from asa_autopilot import paths, run as RUN
    from asa_autopilot.core import ledger as L
    from asa_autopilot.fake_client import FakeAsaClient
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        _prep(fr)
        _activate(fr, NOW)
        r0 = RUN.build_run(CODE, now=NOW)
        RUN.cycle(CODE, now=NOW, client=FakeAsaClient.from_facts(r0.facts), sleep=_noop, worktree_ok=True,
                  send=False, report=False)
        L.append(paths.ledger_dir(CODE), [L.entry(M.LedgerEvent.COMMAND, product=CODE, verb="DUYET", ok=True,
                                                  handle="ZzOwner", detail="từ zz.owner@example.com: DUYET AS-ZZ-20261107-01 ABCDEFGH23",
                                                  token="ABCDEFGH23", from_addr="zz.owner@example.com")],
                 key=fakes.FAKE_SECRET_KEYS["ledger"], now=NOW + timedelta(minutes=5))
        wk = f"{NOW.isocalendar()[0]}-W{NOW.isocalendar()[1]:02d}"
        h.raises("A5 máy không phải runner → không xuất", M.ConfigError, RUN.export_week, CODE, now=NOW, week=wk,
                 keys=dict(fakes.FAKE_SECRET_KEYS), runner=False)
        res = RUN.export_week(CODE, now=NOW + timedelta(days=1), week=wk, keys=dict(fakes.FAKE_SECRET_KEYS),
                              runner=True)
        p = Path(res["path"])
        txt = p.read_text(encoding="utf-8") if p.exists() else ""
        h.check("A5 file ở knowledge-base/actions/asa-autopilot/<MÃ>_asa-autopilot-ledger_<tuần>.jsonl",
                p.exists() and p.parent.resolve() == paths.export_dir(CODE).resolve()
                and p.name == f"{CODE}_asa-autopilot-ledger_{wk}.jsonl", str(p))
        h.check("A5 có hành động + kết quả (PROPOSED/EXECUTED), mỗi dòng JSON",
                res["lines"] > 5 and {"PROPOSED", "EXECUTED"} <= set(res["events"])
                and all(json.loads(x) for x in txt.splitlines() if x.strip()), str(res["events"]))
        h.check("A5 không email, không mã lệnh/giấy phép/token trong bản xuất",
                "@" not in txt and "ABCDEFGH23" not in txt and '"permit"' not in txt and '"token"' not in txt
                and "<email>" in txt, txt[-300:])
        from autopilot_core import export as CE
        rows = [json.loads(x) for x in txt.splitlines() if x.strip()]
        h.check("S1c bản xuất ASA mang phong bì chung (export_schema + network ASA) — đọc chung với UAC",
                rows and all(r.get("export_schema") == CE.EXPORT_SCHEMA and r.get("network") == "ASA" for r in rows))
        views = [CE.normalize(r) for r in CE.iter_export(p.parent, CODE, "ASA") if r.get("action_id")]
        h.check("S1c khung nhìn chung đọc được bản xuất ASA (AS-…, entity, field)",
                views and all(v["action_id"].startswith("AS-") and v["entity"] for v in views), str(views[:1]))
        if str(_SCRIPTS / "loops") not in sys.path:
            sys.path.insert(0, str(_SCRIPTS / "loops"))
        import adapter_asa_autopilot as AAA
        h.check("S1c learning loop ASA đọc ĐÚNG bản xuất chung (không lùi về sổ máy)",
                len(AAA.load_lines(CODE)) == len(rows))
        res2 = RUN.export_week(CODE, now=NOW + timedelta(days=8), keys=dict(fakes.FAKE_SECRET_KEYS), runner=True)
        h.check("A5 mặc định = tuần T2–CN vừa xong", res2["week"] == wk, str(res2["week"]))
        bad = dict(fakes.FAKE_SECRET_KEYS, ledger=b"khoa-sai" * 4)
        h.raises("A5 chuỗi băm không kiểm được (khoá sai) → không xuất", M.ConfigError, RUN.export_week, CODE,
                 now=NOW, week=wk, keys=bad, runner=True)


def _t_fixes(h: Harness) -> None:
    """Khoá lỗi phản biện 07/11: DUNG + DUNG HOAN cùng thư; DUNG HOAN khi đã dừng báo thật; sổ bị chèn dòng giả (sai
    khoá) ⇒ DỪNG; --fake không ghi vào sổ thật; kill trên máy không phải runner; mã sản phẩm sai; hộp thư bot ASA;
    lượt MAIN kéo số."""
    import contextlib
    import io
    from asa_autopilot import paths, run as RUN
    from asa_autopilot.core import ledger as L
    from asa_autopilot.fake_client import FakeAsaClient
    rec = _SendRecorder()
    saved_send = RUN.send_mail
    RUN.send_mail = rec
    quiet = io.StringIO()
    try:
        with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
            _prep(fr)
            kf = paths.kill_file(CODE)
            with contextlib.redirect_stdout(quiet):
                rc = RUN.main(["--product", CODE, "kill"])
                rc_bad = RUN.main(["--product", "QQ", "plan"])
            h.check("K run.py kill trên máy KHÔNG phải runner → mã ≠ 0, không tạo file dừng (không tới runner)",
                    rc != 0 and not kf.exists(), f"rc={rc} file={kf.exists()}")
            h.check("K mã sản phẩm gõ sai → [KHAI BÁO] mã thoát 3 (không traceback)", rc_bad == 3, str(rc_bad))
            try:
                import send_email as SE
                boxes = SE._autopilot_mailboxes(CODE)
            except Exception as e:  # noqa: BLE001
                boxes = [f"lỗi {e}"]
            h.check("K hộp thư bot: run đọc/gửi theo asa_autopilot_mailbox và send_email chấp nhận hộp đó",
                    bool(RUN.bot_mailbox(CODE)) and RUN.bot_mailbox(CODE) in boxes, f"{RUN.bot_mailbox(CODE)} {boxes}")
            try:
                RUN.cycle(CODE, now=NOW, fake=True, ledger_dir=paths.ledger_dir(CODE), report=False)
                refused = False
            except M.ConfigError:
                refused = True
            h.check("K execute --fake trỏ --ledger-dir vào sổ THẬT → từ chối", refused)
            _activate(fr, NOW)
            r0 = RUN.build_run(CODE, now=NOW)
            client = FakeAsaClient.from_facts(r0.facts)
            pulled: list = []
            RUN.cycle(CODE, now=NOW, client=client, sleep=_noop, worktree_ok=True, report=False, pull=True,
                      pull_fn=lambda code, now=None: pulled.append(code) or [{"cmd": "giả", "rc": 0}])
            h.check("K lượt MAIN trên runner tự kéo số trước khi lập kế hoạch", pulled == [CODE], str(pulled))
            ups = RUN.revertable_ups(_state(NOW), now=NOW)
            h.check("K (phép thử không rỗng) lượt chính đã áp lệnh tăng chi", bool(ups), str(len(ups)))
            t1 = NOW + timedelta(hours=1)
            out = RUN.cycle(CODE, now=t1, slot=M.Slot.POLL, client=client,
                            mails=[_mail(LEAD, f"DUNG {CODE}\nDUNG HOAN {CODE}")], sleep=_noop, worktree_ok=True,
                            force=True, report=False)
            dh = [r for r in out["commands"] if r["verb"] == "DUNG HOAN"]
            h.check("K DUNG + DUNG HOAN cùng thư → hoàn ĐỦ mọi lần tăng (DUNG HOAN chạy trước DUNG)",
                    bool(dh) and dh[0]["ok"] and len(dh[0].get("reverted") or []) == len(ups)
                    and all(_same(client.state(a["entity_key"]).value(M.Field(a["field"])), a["before"]) for a in ups),
                    str(dh))
            h.check("K sau đó sản phẩm DỪNG", _bundle(t1 + timedelta(minutes=1)).mode == M.Mode.OFF)

        with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
            # gộp v3 ↔ luongtd (TK-1): lệnh tạm dừng test của DUNG HOAN bị guard / writer chặn (vd G10 khi cổng toàn vẹn
            # trượt) → thư trả lời KHÔNG được báo "đã dừng … và hoàn"; phải báo CHƯA tạm dừng được test (tắt tay)
            _prep(fr)
            _activate(fr, NOW)
            client = FakeAsaClient.from_facts(RUN.build_run(CODE, now=NOW).facts)
            real_revert = RUN.cmd_revert
            RUN.cmd_revert = lambda *a, **k: [{"action_id": "AS-ZZ-20261107-91", "state": M.ActionState.BLOCKED.value,
                                               "parent": None, "stop_test": True}]
            try:
                out = RUN.cycle(CODE, now=NOW + timedelta(hours=1), slot=M.Slot.POLL, client=client,
                                mails=[_mail(LEAD, f"DUNG HOAN {CODE}")], sleep=_noop, worktree_ok=True, force=True,
                                report=False)
            finally:
                RUN.cmd_revert = real_revert
            dh = [r for r in out["commands"] if r["verb"] == "DUNG HOAN"]
            h.check("K DUNG HOAN: lệnh tạm dừng test bị chặn (BLOCKED) → ok=False + 'CHƯA tạm dừng được thực thể thử "
                    "nghiệm' (không báo xong)", bool(dh) and not dh[0]["ok"]
                    and "CHƯA tạm dừng được thực thể thử nghiệm" in dh[0]["detail"] and "BLOCKED" in dh[0]["detail"],
                    str(dh))

        with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
            _prep(fr)
            _activate(fr, NOW)
            r0 = RUN.build_run(CODE, now=NOW)
            client = FakeAsaClient.from_facts(r0.facts)
            RUN.cycle(CODE, now=NOW, client=client, sleep=_noop, worktree_ok=True, report=False, pull=False)
            ups = RUN.revertable_ups(_state(NOW), now=NOW)
            t1 = NOW + timedelta(hours=1)
            RUN.cycle(CODE, now=t1, slot=M.Slot.POLL, client=client, mails=[_mail(LEAD, f"DUNG {CODE}")],
                      sleep=_noop, worktree_ok=True, force=True, report=False)
            out = RUN.cycle(CODE, now=t1 + timedelta(minutes=5), slot=M.Slot.POLL, client=client,
                            mails=[_mail(LEAD, f"DUNG HOAN {CODE}")], sleep=_noop, worktree_ok=True, force=True,
                            report=False)
            dh = [r for r in out["commands"] if r["verb"] == "DUNG HOAN"]
            h.check("K DUNG HOAN khi sản phẩm ĐÃ dừng → báo CHƯA hoàn được N lần tăng (ok=False), không báo thành công",
                    bool(ups) and bool(dh) and not dh[0]["ok"] and dh[0].get("revert_missing") == len(ups)
                    and "CHƯA hoàn" in dh[0]["detail"], str(dh))
            # sổ bị chèn dòng RESUME + APPROVED ký bằng khoá SAI (ai đó ghi tay / --fake vào sổ thật)
            ldir = paths.ledger_dir(CODE)
            t2 = t1 + timedelta(hours=1)
            L.append(ldir, [L.entry(M.LedgerEvent.RESUME, product=CODE, source="tay", reason="giả"),
                            L.entry(M.LedgerEvent.APPROVED, product=CODE, action_id="SCALE-X", handle="ZzOwner",
                                    tier="OWNER", ceiling_pct=1.5, expires_at=(t2 + timedelta(hours=5)).isoformat())],
                     key=b"wrong-key-0123456789abcdef", now=t2)
            raw = L.derive_state(_lines(), now=t2)
            h.check("K (đối chứng) không kiểm chuỗi băm thì dòng giả có hiệu lực: hết DỪNG + có duyệt OWNER",
                    not raw.killed and "SCALE-X" in raw.approvals)
            _l, st = RUN.load_state(ldir, t2, fakes.FAKE_SECRET_KEYS["ledger"])
            h.check("K kiểm chuỗi băm bằng khoá sổ → DỪNG, bỏ mọi duyệt/kích hoạt suy từ sổ",
                    st.killed and "chuỗi băm" in st.kill_reason and not st.approvals and not st.activations,
                    st.kill_reason)
            w0 = len(client.write_calls())
            out = RUN.cycle(CODE, now=t2 + timedelta(minutes=5), client=client, sleep=_noop, worktree_ok=True,
                            force=True, report=False, pull=False)
            h.check("K sổ sai chuỗi băm → lượt chính Mode OFF, KHÔNG ghi gì",
                    out["run"].bundle.mode == M.Mode.OFF and len(client.write_calls()) == w0,
                    f"{out['run'].bundle.mode} writes={len(client.write_calls()) - w0}")
    finally:
        RUN.send_mail = saved_send


# ----------------------------------------------------------------------------------------------- report + adapter
def _t_report_unit(h: Harness) -> None:
    from asa_autopilot import report as RP
    h.check("report: số kiểu Việt", RP.num(1234.5) == "1.234,50" and RP.usd(2) == "2,00 USD" and RP.pct(1.2) == "120%")
    run = {"product": CODE, "name": "Synthetic ZZ", "today": "2026-11-07", "as_of": "2026-11-05", "mode": "LIVE",
           "kpi_cpi": 2.0, "budget_month": 3000.0, "alloc": None, "cards": {}, "actions": [], "watch": []}
    out = RP.build_daily(run)
    h.check("report: dựng được khi thiếu số (không ném lỗi)", "## 0. Chốt" in out["md"] and out["text"])
    h.check("report: tên file all_ua_asa_<YYYYMMDD>_asa-autopilot-daily_<ngày>.md",
            RP.report_filename(run) == "all_ua_asa_20261107_asa-autopilot-daily_2026-11-07.md")


def _t_sim_approval(h: Harness) -> None:
    """A8 — mô phỏng nhiều ngày (simulate.py, client giả, sổ tạm) trên số giả: nhánh có duyệt chạy việc đã duyệt
    nhưng không vượt mức duyệt / 150%; nhánh không duyệt ≤ mức tự vượt; KPI thấp hơn CPI → không tăng chi."""
    from asa_autopilot import simulate as SIM
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        _prep(fr)
        start = AS_OF - timedelta(days=3)
        ra = SIM.simulate(CODE, days=4, start=start, approve=True, assume_gates=True)
        rows = ra["rows"]
        ap = [x for x in rows if x.get("approved_after_pct") is not None]
        h.check("A8 sim duyệt: chạy đủ 4 ngày, có ngày đề xuất được duyệt và việc đã duyệt được chạy",
                len(rows) == 4 and bool(ap) and sum(x["approved_exec"] for x in ap) > 0, str(rows)[:600])
        h.check("A8 sim duyệt: sau duyệt ≤ mức duyệt ≤ 150%, không vi phạm",
                not ra["violations"] and all(x["approved_after_pct"] <= float(x["approved_ceiling"]) + 1e-6
                                             and float(x["approved_ceiling"]) <= 1.5 for x in ap),
                "; ".join(ra["violations"][:3]))
        h.check("A8 sim duyệt: mức duyệt > mức tự vượt (nhánh duyệt thật sự mở thêm trần)",
                any(float(x["approved_ceiling"]) > float(x["auto_pct"]) + 1e-6 for x in ap), str(ap[:1]))
        rn = SIM.simulate(CODE, days=4, start=start, approve=False, assume_gates=True)
        h.check("A8 sim không duyệt: sau lệnh tăng ≤ mức tự vượt, không vi phạm",
                not rn["violations"] and all(x["after_pct"] <= float(x["auto_pct"]) + 1e-6 or x["ups"] == 0
                                             for x in rn["rows"]), "; ".join(rn["violations"][:3]))
        rc = SIM.simulate(CODE, days=3, start=start, kpi=0.5, assume_gates=True)
        h.check("A8 sim CPI xấu (KPI < CPI): không lệnh tăng nào, chế độ CUT, có lệnh giảm",
                not rc["violations"] and sum(x["ups"] for x in rc["rows"]) == 0
                and all(x["regime"] == M.Regime.CUT.value for x in rc["rows"])
                and sum(x["downs"] for x in rc["rows"]) > 0, str(rc["rows"])[:400])
        md = SIM.summary_md({"có duyệt": ra}, code=CODE)
        h.check("A8 tóm tắt .md có bảng theo ngày", "| Ngày | as_of |" in md and "Vi phạm trần / CPI: 0" in md)


def _t_report_crash(h: Harness) -> None:
    """R2 — cảnh báo khẩn đi TRƯỚC báo cáo ngày; báo cáo nổ không nuốt cảnh báo, có thêm cảnh báo BAO_CAO_LOI."""
    from asa_autopilot import run as RUN
    from asa_autopilot.fake_client import FakeAsaClient
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        _prep(fr)
        _activate(fr, NOW)
        r0 = RUN.build_run(CODE, now=NOW)
        client = FakeAsaClient.from_facts(r0.facts, readback_override=9.99)
        box = fakes.FakeMailbox()
        seen: dict = {}
        orig = RUN.write_report

        def boom(*_a, **_k):
            seen["mails_before_report"] = list(box.subjects())
            raise KeyError("trường lạ giả lập")
        RUN.write_report = boom
        try:
            out = RUN.cycle(CODE, now=NOW, client=client, sleep=_noop, worktree_ok=True, send=False, report=True,
                            mailer=box, narrate=False)
            raised = None
        except Exception as exc:  # noqa: BLE001
            out, raised = {}, exc
        finally:
            RUN.write_report = orig
        subj = box.subjects()
        h.check("R2 báo cáo ngày nổ → cycle không ném, ghi report_error", raised is None and out.get("report_error"),
                f"{raised!r} {out.get('report_error')}")
        h.check("R2 thư [ASA-CANH-BAO] đọc lại lệch đã gửi TRƯỚC khi dựng báo cáo",
                any("đọc lại lệch" in s for s in seen.get("mails_before_report") or []), str(seen))
        h.check("R2 báo cáo lỗi → thêm một thư cảnh báo khẩn 'báo cáo ngày lỗi'",
                len(subj) == 2 and "báo cáo ngày lỗi" in subj[1], str(subj))


def _t_funnel_check(h: Harness) -> None:
    """R3/R4 — A7 đối soát funnel: phía funnel quy về ô bằng CỘT của file (market + loai_campaign), không qua bảng
    tên→ô của engine; camp của sản phẩm thiếu ở engine = LỆCH trừ khi facts đã loại và đã ghi (cổng adam); lệch thật
    ⇒ cổng toàn vẹn 'funnel' trượt (chặn tăng chi) + cảnh báo khẩn."""
    import pandas as pd
    from types import SimpleNamespace as NS
    from asa_autopilot import reconcile as RC, run as RUN
    as_of = date(2026, 11, 5)

    def facts(camps, excluded=()):
        rows, ents = [], {}
        for cid, name, mkt, ct, sp, ins in camps:
            ref = M.EntityRef(M.EntityKind.CAMPAIGN, cid)
            ents[ref.key()] = M.EntityState(ref, name=name)
            rows.append({"level": "campaign", "date": as_of, "campaign_id": cid, "market": mkt, "ctype": ct,
                         "spend": sp, "installs": ins})
        integ = {"_ok": True, "adam": {"ok": not excluded, "detail": "", "excluded": list(excluded)}}
        return NS(as_of=as_of, daily=pd.DataFrame(rows), entities=ents, product=CODE, integrity=integ,
                  adam_id=fakes.FAKE_ADAM)

    def fd(file_rows):
        """asa_funnel_decomp giả: chỉ hàm đọc + khử trùng (dòng của file theo cột thật)."""
        rows = [{"date": as_of.isoformat(), "campaignId": r[0], "campaignName": r[1], "market": r[2],
                 "loai_campaign": r[3], "spend": str(r[4]), "installs": str(r[5]),
                 "adamId": r[6] if len(r) > 6 else fakes.FAKE_ADAM} for r in file_rows]
        return NS(LoadResult=lambda **k: NS(**k), _dedupe_rows=lambda files, res: list(rows),
                  to_float=lambda v: float(v or 0), _name_span=lambda p: ("", ""))
    base = [("1", "M1_Generic", "M1", "GENERIC", 100.0, 50.0), ("2", "M2_Brand", "M2", "BRAND", 100.0, 50.0)]
    fbase = [("1", "M1_Generic", "M1", "Generic", 100.0, 50.0), ("2", "M2_Brand", "M2", "Brand", 100.0, 50.0)]
    orig = RC._funnel_module
    try:
        RC._funnel_module = lambda _c: fd(fbase)
        r = RC.funnel_check(facts(base), NS(product=CODE), files=[Path("khong-co.csv")])
        h.check("R3 file ↔ engine trùng từng ô (ô phía funnel theo cột market + loai_campaign) → khớp",
                r["ok"] is True and not r["mismatch_cells"], str(r.get("unexplained")))
        RC._funnel_module = lambda _c: fd(fbase + [("3", "M1_Lạ", "M1", "Generic", 3.0, 1.0)])
        r = RC.funnel_check(facts(base), NS(product=CODE), files=[Path("khong-co.csv")])
        h.check("R3 camp của sản phẩm có trong file, engine không có (dù chỉ 3 USD) → LỆCH, không 'đã giải thích' "
                "chung chung",
                r["ok"] is False and not r["explained"]
                and any(x.get("campaign_id") == "3" for x in r["unexplained"]) and "M1|GENERIC" in r["mismatch_cells"],
                str(r.get("unexplained")))
        r = RC.funnel_check(facts(base, excluded=["3"]), NS(product=CODE), files=[Path("khong-co.csv")])
        h.check("R3 camp đó nằm trong danh sách facts đã loại (cổng adam đã ghi) → đã giải thích, ô vẫn khớp",
                r["ok"] is True and [x["campaign_id"] for x in r["explained"]] == ["3"]
                and "adam" in r["explained"][0]["why"], str(r))
        RC._funnel_module = lambda _c: fd(fbase + [("9", "M1_App_khac", "M1", "Generic", 50.0, 9.0, "999999999")])
        r = RC.funnel_check(facts(base), NS(product=CODE), files=[Path("khong-co.csv")])
        h.check("R3 dòng tự ghi adamId app khác (điều kiện đã kiểm trên dòng) → đã giải thích, không cộng vào ô",
                r["ok"] is True and [x["campaign_id"] for x in r["explained"]] == ["9"], str(r))
        RC._funnel_module = lambda _c: fd(fbase)
        wrong = [("1", "M1_Generic", "M2", "DISCOVERY", 100.0, 50.0), base[1]]
        r = RC.funnel_check(facts(wrong), NS(product=CODE), files=[Path("khong-co.csv")])
        h.check("R4 engine xếp camp sai ô (M2·DISCOVERY, file ghi M1·Generic) → LỆCH cả hai ô (không còn vòng tròn)",
                r["ok"] is False and set(r["mismatch_cells"]) == {"M1|GENERIC", "M2|DISCOVERY"}, str(r["cells"]))
        dup = [("1", "Brand", "M1", "BRAND", 60.0, 30.0), ("2", "Brand", "M2", "BRAND", 40.0, 20.0)]
        RC._funnel_module = lambda _c: fd([("1", "Brand", "M1", "Brand", 60.0, 30.0),
                                           ("2", "Brand", "M2", "Brand", 40.0, 20.0)])
        r = RC.funnel_check(facts(dup), NS(product=CODE), files=[Path("khong-co.csv")])
        h.check("R4 hai camp cùng tên ở hai ô → quy ô theo cột của file, khớp từng ô (không gộp theo tên)",
                r["ok"] is True and {c["cell"]: c["decomp_spend"] for c in r["cells"]} == {"M1|BRAND": 60.0,
                                                                                          "M2|BRAND": 40.0}, str(r))
        # R4: lệch thật ⇒ cổng toàn vẹn 'funnel' trượt (G10 + luật chặn tăng chi) + cảnh báo KHẨN; đọc lỗi ⇒ chỉ SO_LIEU
        RC._funnel_module = lambda _c: fd(fbase)
        fx = facts(wrong)
        run = NS(facts=fx, alerts=[], funnel=None)
        RUN.apply_funnel_check(run, RC.funnel_check(fx, NS(product=CODE), files=[Path("khong-co.csv")]))
        al = [a for a in run.alerts if a.get("kind") == "DOI_SOAT_SO"]
        h.check("R4 đối soát lệch → integrity['funnel'] trượt, _ok=False (chỉ phanh/giảm) + cảnh báo khẩn DOI_SOAT_SO",
                fx.integrity["_ok"] is False and fx.integrity["funnel"]["ok"] is False
                and set(fx.integrity["funnel"]["cells"]) == {"M1|GENERIC", "M2|DISCOVERY"}
                and len(al) == 1 and al[0].get("urgent") is True, str(run.alerts))
        from asa_autopilot import guards as G
        fm = M.Facts(product=CODE, as_of=as_of, org_id="1", adam_id=fakes.FAKE_ADAM, currency="USD", entities={},
                     daily=None, searchterms=None, sov=None, changes=None, perf=None, user_ads=None, sibling_kw=None,
                     integrity=fx.integrity)
        ref = M.EntityRef(M.EntityKind.KEYWORD, "1", "11", "111")

        def act(direction, rule):
            return M.Action(action_id="x", product=CODE, rule_id=rule, entity=ref, field=M.Field.BID, op=M.Op.SET,
                            before=1.0, after=1.1 if direction == M.Direction.UP else 0.9, direction=direction,
                            cell="M1|GENERIC", reason_vi="t", evidence={})
        up = G.g10_integrity(act(M.Direction.UP, M.RuleId.R5_SCALE), NS(facts=fm), M.Phase.PLAN, None)
        dn = G.g10_integrity(act(M.Direction.DOWN, M.RuleId.R4_HEADROOM), NS(facts=fm), M.Phase.PLAN, None)
        h.check("R4 cổng 'funnel' trượt → G10 chặn lệnh TĂNG, vẫn cho phanh chiều DOWN",
                up.outcome != M.GuardOutcome.PASS and "funnel" in up.detail and dn.outcome == M.GuardOutcome.PASS,
                f"{up} {dn}")
        run2 = NS(facts=facts(base), alerts=[], funnel=None)
        RUN.apply_funnel_check(run2, {"ok": False, "error": "không có file", "cells": [], "unexplained": []})
        h.check("R4 đối soát ĐỌC LỖI → cảnh báo SO_LIEU không khẩn + cổng 'funnel' trượt (luật 7: đọc lỗi = chặn tăng)",
                [a["kind"] for a in run2.alerts] == ["SO_LIEU"] and not run2.alerts[0].get("urgent")
                and run2.facts.integrity.get("funnel", {}).get("ok") is False
                and run2.facts.integrity.get("_ok") is False)
    finally:
        RC._funnel_module = orig


def _t_sim_label(h: Harness) -> None:
    """R6 — nhánh mô phỏng 0 lệnh tăng ghi 'chưa kiểm được' (không ghi '0 vi phạm'); có dòng cộng dồn độc lập."""
    from asa_autopilot import simulate as SIM
    row = {"day": 0, "as_of": "2026-11-01", "cpi_mtd": None, "kpi": 2.0, "regime": "NORMAL", "proj_pct": 0.9,
           "allowed_pct": 1.2, "after_pct": 0.9, "ups": 0, "downs": 1, "pending": 0, "approved_after_pct": None,
           "approved_exec": 0, "cum_after_pct": 0.9, "cum_up_usd": 0.0}
    md = SIM.summary_md({"thật": {"rows": [row], "violations": [], "exercised": False, "start": "2026-11-01",
                                  "days": 1}}, code=CODE)
    h.check("R6 0 lệnh tăng → 'chưa kiểm được', không in 'Vi phạm trần / CPI: 0'",
            "chưa kiểm được" in md and "Vi phạm trần / CPI: 0" not in md, md[:600])
    row2 = dict(row, ups=3, cum_after_pct=1.62)
    md2 = SIM.summary_md({"x": {"rows": [row2], "violations": [], "exercised": True, "cum_warnings": ["ngày 0: …"],
                                "start": "2026-11-01", "days": 1}}, code=CODE)
    h.check("R6 có lệnh tăng → in số vi phạm + dòng cộng dồn (162,0% / vượt 150%: 1 ngày)",
            "Vi phạm trần / CPI: 0" in md2 and "vượt 150%: 1 ngày" in md2, md2[:800])


def _t_brake_alert(h: Harness) -> None:
    """R4 — lệnh phanh/giảm bị writer từ chối vì năng lực profile (CPA goal v1, không MANUAL_CPT) → cảnh báo khẩn."""
    from asa_autopilot import run as RUN
    ag = M.EntityRef(M.EntityKind.ADGROUP, "100", "200")

    def act(i, direction):
        return M.Action(action_id=f"AS-ZZ-20261107-{i:02d}", product=CODE, rule_id=M.RuleId.R3_REPAIR, entity=ag,
                        field=M.Field.CPA_GOAL, op=M.Op.SET, before=1.5, after=1.3, direction=direction,
                        cell="M1|GENERIC")
    acts = [act(1, M.Direction.DOWN), act(2, M.Direction.UP), act(3, M.Direction.DOWN)]

    def res(i, why, state=M.ActionState.REFUSED):
        return M.ExecResult(f"AS-ZZ-20261107-{i:02d}", state,
                            write=M.WriteResult(status=M.WriteStatus.REFUSED, refused_reason=why))
    a = RUN.brake_unavailable_alert(acts, [res(1, "UNSUPPORTED_ON_PROFILE"), res(2, "UNSUPPORTED_ON_PROFILE"),
                                           res(3, "CAS_MISMATCH")])
    h.check("R4 lệnh GIẢM CPA goal bị UNSUPPORTED_ON_PROFILE → cảnh báo khẩn MAT_PHANH (chỉ đếm lệnh không tăng)",
            bool(a) and a["kind"] == "MAT_PHANH" and a["urgent"] and a["text"].startswith("1 lệnh"), str(a))
    h.check("R4 từ chối vì dữ liệu (CAS) / lệnh tăng → không báo mất phanh",
            RUN.brake_unavailable_alert(acts, [res(2, "UNSUPPORTED_ON_PROFILE"), res(3, "CAS_MISMATCH")]) is None)
    h.check("R4 thư cảnh báo mất phanh không nói 'máy đã dừng'",
            "Máy KHÔNG tự dừng" in RUN.alert_mail(CODE, [a], today=NOW.date())[1])
    # R8: khoá khử trùng = loại + chủ thể ổn định — cùng sự cố, chữ đổi số giữa các lượt ⇒ cùng khoá (không gửi lại)
    a_later = RUN.brake_unavailable_alert(acts + [act(4, M.Direction.DOWN)],
                                          [res(1, "UNSUPPORTED_ON_PROFILE"), res(4, "UNSUPPORTED_ON_PROFILE")])
    h.check("R8 MAT_PHANH cùng thực thể·trường, chữ đổi số lệnh (1 → 2) → CÙNG khoá khử trùng",
            a_later and a_later["text"] != a["text"] and RUN.alert_key(a_later) == RUN.alert_key(a),
            f"{a.get('subject')} | {a_later and a_later.get('subject')}")
    f1 = {"kind": "DOI_SOAT_SO", "urgent": True, "subject": "funnel:M1|GENERIC", "text": "lệch 12,40 USD"}
    f2 = {"kind": "DOI_SOAT_SO", "urgent": True, "subject": "funnel:M1|GENERIC", "text": "lệch 15,10 USD"}
    f3 = {"kind": "DOI_SOAT_SO", "urgent": True, "subject": "funnel:M2|BRAND", "text": "lệch 12,40 USD"}
    h.check("R8 cùng ô lệch, số đổi → cùng khoá; ô khác → khoá khác; loại khác → khoá khác",
            RUN.alert_key(f1) == RUN.alert_key(f2) and RUN.alert_key(f1) != RUN.alert_key(f3)
            and RUN.alert_key(f1) != RUN.alert_key({**f1, "kind": "DOI_SOAT"}))
    t1 = {"kind": "X", "text": "Ô M1 lệch 12,4 USD (3 lệnh) ở C:1001/A:2"}
    t2 = {"kind": "X", "text": "Ô M1 lệch 15 USD (5 lệnh) ở C:1001/A:2"}
    t3 = {"kind": "X", "text": "Ô M2 lệch 15 USD (5 lệnh) ở C:1001/A:2"}
    t4 = {"kind": "X", "text": "Ô M1 lệch 15 USD (5 lệnh) ở C:1001/A:3"}
    h.check("R8 cảnh báo chưa khai subject: bỏ con số đứng riêng, GIỮ mã/id (M1, C:1001/A:2)",
            RUN.alert_key(t1) == RUN.alert_key(t2) and RUN.alert_key(t2) != RUN.alert_key(t3)
            and RUN.alert_key(t2) != RUN.alert_key(t4))
    st1 = type("S", (), {"kills": [{"event": "KILL", "seq": 7}], "kill_reason": "a"})()
    st2 = type("S", (), {"kills": [{"event": "KILL", "seq": 9}], "kill_reason": "a"})()
    st3 = type("S", (), {"kills": [{"event": "READBACK_MISMATCH", "seq": 7}], "kill_reason": "a"})()
    st4 = type("S", (), {"kills": [{"event": "KILL", "seq": 7}, {"event": "RESUME", "seq": 8}], "kill_reason": ""})()
    st5 = type("S", (), {"kills": [{"event": "CHAIN_BROKEN", "seq": None, "reason": "x"}], "kill_reason": "x"})()
    st6 = type("S", (), {"kills": [{"event": "CHAIN_BROKEN", "seq": None, "reason": "y"}], "kill_reason": "y"})()
    h.check("R8 DUNG: chủ thể = kill:<sự kiện>:<seq> của dòng dừng trên sổ (cùng dòng → cùng khoá; lần dừng mới / "
            "sự kiện khác → khoá mới)",
            RUN._kill_subject(st1) == "kill:KILL:7" and RUN._kill_subject(st2) == "kill:KILL:9"
            and RUN._kill_subject(st3) == "kill:READBACK_MISMATCH:7"
            and RUN.alert_key({"kind": "DUNG", "subject": RUN._kill_subject(st1)})
            != RUN.alert_key({"kind": "DUNG", "subject": RUN._kill_subject(st3)}),
            f"{RUN._kill_subject(st1)} {RUN._kill_subject(st3)}")
    h.check("R8 DUNG: dòng không seq (sổ sai chuỗi) → khoá theo băm lý do; 'kill:switch' CHỈ khi sổ không còn dòng dừng "
            "hiệu lực (chưa có / mới nhất là RESUME)",
            RUN._kill_subject(st5).startswith("kill:CHAIN_BROKEN:") and RUN._kill_subject(st5) != RUN._kill_subject(st6)
            and RUN._kill_subject(object()) == "kill:switch" and RUN._kill_subject(st4) == "kill:switch",
            f"{RUN._kill_subject(st5)} {RUN._kill_subject(st4)}")
    R = M.ActionState
    res_a = [type("X", (), {"action_id": "AS-ZZ-20261107-02", "state": R.READBACK_MISMATCH})(),
             type("X", (), {"action_id": "AS-ZZ-20261107-01", "state": R.UNKNOWN})(),
             type("X", (), {"action_id": "AS-ZZ-20261107-03", "state": R.EXECUTED})()]
    res_b = [type("X", (), {"action_id": "AS-ZZ-20261107-09", "state": R.READBACK_MISMATCH})()]
    h.check("R8 DOC_LAI: chủ thể = các action_id đọc lại lệch/không xác định (sự cố khác → khoá khác)",
            RUN._readback_subject(res_a) == "readback:AS-ZZ-20261107-01,AS-ZZ-20261107-02"
            and RUN._readback_subject(res_b) != RUN._readback_subject(res_a), RUN._readback_subject(res_a))
    rk1 = type("S", (), {"kills": [{"event": "KILL", "seq": 4, "source": "reconcile"}]})()
    rk2 = type("S", (), {"kills": [{"event": "KILL", "seq": 4, "source": "reconcile"}, {"event": "RESUME", "seq": 5},
                                   {"event": "KILL", "seq": 11, "source": "reconcile"}]})()
    no_kill = type("S", (), {"kills": []})()
    m1 = {"bot_without_ledger": [{"entity_key": "C:1/A:2", "field": "bid"}], "ledger_without_apple": []}
    m2 = {"bot_without_ledger": [{"entity_key": "C:1/A:3", "field": "bid"}], "ledger_without_apple": []}
    h.check("R8 DOI_SOAT: chủ thể = dòng KILL đối soát vừa ghi (reconcile:<seq>); chưa có dòng → băm khoản lệch",
            RUN._reconcile_subject(rk1, m1) == "reconcile:4" and RUN._reconcile_subject(rk2, m1) == "reconcile:11"
            and RUN._reconcile_subject(no_kill, m1) != RUN._reconcile_subject(no_kill, m2)
            and RUN._reconcile_subject(no_kill, m1) == RUN._reconcile_subject(no_kill, dict(m1)),
            f"{RUN._reconcile_subject(rk2, m1)} {RUN._reconcile_subject(no_kill, m1)}")


def _t_alert_incidents(h: Harness) -> None:
    """R8 — hai sự cố khẩn KHÁC nhau trong cùng ngày org không gộp về một khoá: DOC_LAI/DOI_SOAT lần hai (sau TIEPTUC)
    vẫn có thư; DUNG theo sau chỉ bị nén khi cảnh báo che nó THỰC SỰ đi trong thư đó."""
    from types import SimpleNamespace as NS
    from asa_autopilot import run as RUN
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        _prep(fr)
        r0 = RUN.build_run(CODE, now=NOW)
        keys = dict(fakes.FAKE_SECRET_KEYS)
        box = fakes.FakeMailbox()

        def send(alerts: list, now: datetime) -> dict:
            run = NS(alerts=alerts, now=now, today=r0.today, bundle=r0.bundle)
            return RUN.send_urgent_alerts(CODE, run, keys=keys, ldir=r0.ledger_dir, vkey=keys.get("ledger"), send=True,
                                          mailer=box) or {}

        def doc(ids: str) -> dict:
            return {"kind": "DOC_LAI", "urgent": True, "text": "Đọc lại lệch — DỪNG", "subject": "readback:" + ids}

        def dung(seq: int, cover: list) -> dict:
            return {"kind": "DUNG", "urgent": True, "text": "Máy vừa DỪNG", "subject": f"kill:READBACK_MISMATCH:{seq}",
                    "covered_by": [RUN.alert_key(a) for a in cover]}
        d1 = doc("AS-ZZ-20261107-01")
        r1 = send([d1, dung(5, [d1])], NOW)
        h.check("R8 sự cố 1: thư DOC_LAI, DUNG theo sau bị nén (DOC_LAI gửi mới trong cùng thư)",
                len(box.sent) == 1 and [a["kind"] for a in r1.get("alerts") or []] == ["DOC_LAI"], str(box.subjects()))
        d2 = doc("AS-ZZ-20261107-07")
        r2 = send([d2, dung(9, [d2])], NOW + timedelta(hours=4))
        h.check("R8 sự cố 2 cùng ngày (lệnh khác, sau TIEPTUC) → khoá mới → CÓ thư (trước đây khoá 'readback' cố định "
                "nuốt mất)", len(box.sent) == 2 and r2.get("sent") is True, str(box.subjects()))
        r3 = send([d2, dung(12, [d2])], NOW + timedelta(hours=5))
        h.check("R8 DOC_LAI che DUNG đã gửi từ trước (khoá cũ) → DUNG KHÔNG bị nén, vẫn có thư DỪNG",
                len(box.sent) == 3 and [a["kind"] for a in r3.get("alerts") or []] == ["DUNG"]
                and "DỪNG" in box.sent[2]["subject"], str(box.subjects()))
        o1 = {"kind": "DOI_SOAT", "urgent": True, "text": "Đối soát lệch — DỪNG", "subject": "reconcile:21"}
        o2 = {"kind": "DOI_SOAT", "urgent": True, "text": "Đối soát lệch — DỪNG", "subject": "reconcile:33"}
        send([o1], NOW + timedelta(hours=6))
        send([o2], NOW + timedelta(hours=7))
        send([o2], NOW + timedelta(hours=7, minutes=30))
        h.check("R8 DOI_SOAT hai lần lệch khác nhau trong ngày → hai thư; cùng lần lệch → không gửi lại",
                len(box.sent) == 5, str(box.subjects()))


def _t_narrative(h: Harness) -> None:
    """A10 — diễn giải Claude: KHÔNG công cụ (dữ liệu qua stdin, kết quả qua stdout); mã/email/chuỗi giống khoá ẩn;
    số lạ bị bỏ; LLM lỗi → bản số vẫn đi."""
    from asa_autopilot import report as RP, run as RUN
    argv = RP.narrative_argv("claude")
    deny = argv[argv.index("--disallowedTools") + 1:argv.index("--strict-mcp-config")]
    h.check("A10 claude -p: KHÔNG công cụ nào (--tools \"\"), không có --allowedTools, chặn Read/Write/Bash/Web; "
            "không MCP",
            argv[1] == "-p" and argv[argv.index("--tools") + 1] == "" and "--allowedTools" not in argv
            and all(t in deny for t in ("Read", "Write", "Bash", "Glob", "Grep", "WebFetch"))
            and "--strict-mcp-config" in argv, str(argv))
    h.check("A10 claude -p: không còn luật Read nào không giới hạn đường dẫn (R3)",
            not any(x == "Read" or x.startswith("Read(") for x in argv[:argv.index("--disallowedTools")]), str(argv))
    summ = {"product": CODE, "name": "Synthetic ZZ", "today": "2026-11-07", "as_of": "2026-11-05", "mode": "LIVE",
            "kpi_cpi": 2.4, "budget_month": 1960.0, "alloc": {"projection_pct": 1.07}, "actions": [], "watch": [],
            "cards": {"mtd": {"label": "2026-11-01..2026-11-05", "spend": 312.5, "installs": 150, "cpi": 2.08}},
            "_control_recipients": ["ZzLead"], "commands": [{"verb": "DUYET", "detail": "zz.lead@example.com"}],
            "proposal": {"proposal_id": "AS-ZZ-20261107-SC", "note": "DUYET AS-ZZ-20261107-SC ABCDEFGH23"}}
    pl = RP.llm_payload(summ)
    blob = json.dumps(pl, ensure_ascii=False)
    h.check("A10 bản đưa LLM: bỏ người nhận/lệnh thư, che email + mã lệnh",
            "_control_recipients" not in pl and "commands" not in pl and "@" not in blob and "ABCDEFGH23" not in blob)
    seen: dict = {}

    hexkey = "k9f3a1c0d2e4b6a8f0c1d3e5a7b9c2d4e6f8a0b1c3d5e7f9a2b4c6d8e0f1a3b5c7"

    def fake_ok(argv_, *, cwd, input, timeout):  # noqa: A002
        seen["input_files"] = sorted(p.name for p in Path(cwd).iterdir())
        seen["prompt"] = input
        return 0, ("# Vì sao số như vậy\n- CPI luỹ kế 2,08 USD dưới KPI 2,4 (cards.mtd.cpi, kpi_cpi).\n"
                   "- Spend sẽ lên 999,99 USD tuần tới.\n- Liên hệ zz.lead@example.com.\n"
                   "DUYET AS-ZZ-20261107-SC ABCDEFGH23\n- Dự phóng 107% ngân sách (alloc.projection_pct).\n"
                   f"- Khoá: {hexkey}\n- Mã: ABCDEFGHJKLMNPQR2345\n"), ""
    txt = RP.narrative(summ, runner=fake_ok) or ""
    h.check("A10 thư mục làm việc RỖNG; bản tóm tắt đi qua stdin", seen.get("input_files") == []
            and '"kpi_cpi": 2.4' in str(seen.get("prompt")) and "@" not in str(seen.get("prompt")),
            str(seen.get("input_files")))
    h.check("A10 bỏ dòng có chuỗi giống khoá/mã (hex, base32) dù không có số lạ (R3)",
            hexkey not in txt and "ABCDEFGHJKLMNPQR2345" not in txt and "Khoá" not in txt, txt)
    h.check("A10 giữ câu có số lấy từ bản tóm tắt; tiêu đề hạ cấp ####", "2,08 USD" in txt and "107%" in txt
            and txt.startswith("#### "), txt)
    h.check("A10 bỏ dòng có số LẠ (999,99), dòng lệnh DUYET + mã; che email",
            "999,99" not in txt and "DUYET" not in txt and "ABCDEFGH23" not in txt and "@" not in txt, txt)
    # R5: chỉ nhận số là GIÁ TRỊ SỐ thật của bản tóm tắt; % phải khớp trường tỉ lệ; bỏ dòng khuyên bid/ngân sách
    pl5 = {"kpi_cpi": 2.4, "cards": {"mtd": {"cpi": 0.57, "installs": 150}},
           "actions": [{"action_id": "AS-ZZ-20261107-37", "cell": "M1|GENERIC", "step_pct": -0.18,
                        "reason_vi": "CPI 37 ngày qua 12 USD"}], "as_of": "2026-11-05"}
    out5 = RP.sanitize_narrative("- CPI của ô M1 tăng 37% so với tuần trước, dự kiến vượt KPI 12 ngày nữa.\n"
                                 "- Nên giảm bid 18% ở M2.\n"
                                 "- CPI thực 0,57 USD, dưới KPI 2,4 (cards.mtd.cpi, kpi_cpi), số liệu tới 05/11.\n"
                                 "- KPI 240% so với thực tế.\n- Mã lượt 20261107.", pl5)
    h.check("R5 bỏ dòng bịa (37% không phải trường tỉ lệ; 12 chỉ có trong chữ/mã) và dòng khuyên chỉnh bid 18%",
            "37%" not in out5 and "18%" not in out5 and "bid" not in out5, out5)
    h.check("R5 giữ dòng hợp lệ (0,57 · 2,4 là giá trị số thật; ngày 05/11 có trong bản tóm tắt)",
            "0,57 USD" in out5 and "05/11" in out5, out5)
    h.check("R5 không nhận ×100 bừa (KPI 2,4 → '240%') và chữ số trong mã/ngày (20261107)",
            "240%" not in out5 and "20261107" not in out5, out5)
    h.check("A10 LLM trả lỗi → None + lý do", RP.narrative(summ, runner=lambda *a, **k: (1, "", "x")) is None
            and "mã 1" in str(RP.last_narrative_error))
    out = RP.build_daily(summ, narrative_md=txt)
    h.check("A10 báo cáo có mục 5b diễn giải, trong thư cũng có", RP.NARRATIVE_HEADING in out["md"]
            and "Diễn giải (Claude" in out["text"] and "## 6. Cách dừng" in out["md"])
    out2 = RP.build_daily(summ, narrative_note="`claude -p` trả mã 1")
    h.check("A10 LLM lỗi → báo cáo số vẫn đủ mục + ghi chú lý do", "## 1. Thẻ chỉ số" in out2["md"]
            and "Diễn giải tự động không chạy được" in out2["md"])
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        _prep(fr)
        res = RUN.cycle(CODE, now=NOW, send=False, narrate=True, narrative_runner=fake_ok)
        rep = res.get("report") or {}
        md = Path(rep.get("md_path", "x")).read_text(encoding="utf-8") if rep.get("md_path") else ""
        h.check("A10 lượt chạy: báo cáo .md có diễn giải và vẫn qua report_lint",
                RP.NARRATIVE_HEADING in md and bool((rep.get("lint") or {}).get("ok")) and rep.get("narrative"),
                str((rep.get("lint") or {}).get("out", ""))[-300:])
        res2 = RUN.cycle(CODE, now=NOW, send=False, narrate=True, narrative_runner=lambda *a, **k: (2, "", ""),
                         force=True)
        rep2 = res2.get("report") or {}
        h.check("A10 lượt chạy: LLM lỗi → vẫn có báo cáo số + thư nháp", bool(rep2.get("md_path"))
                and Path(rep2["md_path"]).exists() and Path(rep2.get("eml_path", "x")).exists()
                and rep2.get("narrative") is None and rep2.get("narrative_note"))


def _t_narrative_probe(h: Harness) -> None:
    """R5b — số trong diễn giải LLM: mỗi chuỗi số MỘT cách đọc; chữ số dính chữ/dấu chấm vẫn bị kiểm; % viết bằng chữ;
    số viết chữ / bội số / dải / phân số; % đúng ô; khuyên chỉnh bid·CPT·spend; ngày chỉ được miễn khi có ngữ cảnh ngày.
    Đủ các ca của probe kiểm định (KEEP = câu hợp lệ phải giữ, DROP = câu bịa/khuyên phải bỏ)."""
    from asa_autopilot import report as RP
    pl = {"kpi_cpi": 2.4, "today": "2026-11-07", "as_of": "2026-11-05",
          "cards": {"mtd": {"cpi": 2.08, "installs": 15, "spend": 312.5, "n_cells": 5}},
          "alloc": {"projection_pct": 1.07},
          "cells": [{"cell": "M1|GENERIC", "ttr": 0.12, "installs": 25, "spend": 52.0},
                    {"cell": "M2|BRAND", "ttr": 0.31, "installs": 3, "spend": 9.4}],
          "actions": [{"action_id": "AS-ZZ-20261107-37", "campaign_id": 1234567890, "step_pct": -0.18,
                       "campaign_name": "M1 Generic x3 test", "rule": "S6"}]}
    cases = [
        ("số thập phân kiểu Việt bịa (chữ số = số nguyên 15)", "- CPI ô M1 là 1,5 USD (cards.mtd.cpi).", "DROP"),
        ("số thập phân dấu chấm bịa (chữ số = số nguyên 25)", "- CPI ô M2 khoảng 2.5 USD.", "DROP"),
        ("dấu nghìn bịa 5.000 (số nguyên 5 có thật)", "- Spend tháng sẽ lên 5.000 USD.", "DROP"),
        ("dấu nghìn bịa 3.000 (số nguyên 3 có thật)", "- Spend ô M2 đã tới 3.000 USD.", "DROP"),
        ("1.234,56 bịa", "- Spend 1.234,56 USD.", "DROP"),
        ("bội số x3 (chữ số dính chữ)", "- CPI ô M1 tăng x3 so với tuần trước.", "DROP"),
        ("dấu chấm đầu .5", "- CPI giảm .5 USD.", "DROP"),
        ("dính chữ USD999", "- Spend thêm USD999 mỗi ngày.", "DROP"),
        ("từ quan hệ gấp đôi / gấp ba", "- CPI ô M1 gấp đôi KPI, Spend tăng gấp ba.", "DROP"),
        ("số viết chữ", "- Lượt tải giảm mười hai phần trăm, Spend tăng một nghìn USD.", "DROP"),
        ("'25 phần trăm' = %, 25 chỉ là số đếm", "- TTR ô M1 đạt 25 phần trăm.", "DROP"),
        ("% của ô KHÁC (TTR M2 31% gán cho M1)", "- TTR ô M1 là 31%.", "DROP"),
        ("15% mà 15 chỉ là số đếm", "- CR ô M1 15%.", "DROP"),
        ("% toàn khổ 99％", "- Spend tăng 99％ so với kỳ trước.", "DROP"),
        ("chữ số toàn khổ ９９９", "- Spend sẽ lên ９９９ USD.", "DROP"),
        ("mảnh mã 123456 của campaign_id", "- Camp 123456 chi nhiều.", "DROP"),
        ("ngày lạ 31/12", "- Số liệu tới 31/12.", "DROP"),
        ("phân số giả ngày 5/11 (không ngữ cảnh ngày)", "- CPI giảm 5/11 so với KPI.", "DROP"),
        ("khuyên tăng CPT tối đa", "- Nên tăng CPT tối đa ô M1 thêm 18%.", "DROP"),
        ("mệnh lệnh tăng bid không có từ khuyên", "- Tăng bid ô M1 lên 2,4 USD ngay.", "DROP"),
        ("khuyên đẩy spend", "- Nên đẩy spend ô M1 lên 52 USD.", "DROP"),
        ("'Có thể hạ giá thầu'", "- Có thể hạ giá thầu ô M2 xuống 2,08 USD.", "DROP"),
        ("dải 2-3 (2 chỉ là làm tròn 2,08)", "- CPI dao động 2-3 USD.", "DROP"),
        ("số hợp lệ 2,08 / 2,4", "- CPI luỹ kế 2,08 USD dưới KPI 2,4 (cards.mtd.cpi, kpi_cpi).", "KEEP"),
        ("107% hợp lệ", "- Dự phóng 107% ngân sách (alloc.projection_pct).", "KEEP"),
        ("12% tỉ lệ đúng ô", "- TTR ô M1 12% (cells.ttr).", "KEEP"),
        ("312,5 USD hợp lệ", "- Spend luỹ kế 312,5 USD.", "KEEP"),
        ("dòng người theo dõi nhắc ngân sách (không động từ chỉnh)",
         "- Người theo dõi nên xem ô M1 vì dự phóng 107% ngân sách.", "KEEP"),
        ("ngày có ngữ cảnh 'tới 05/11'", "- CPI 2,08 USD, số liệu tới 05/11.", "KEEP"),
        ("dải có hai đầu là số thật nguyên vẹn", "- Spend ô M2 và M1 trong khoảng 9,4–52 USD.", "KEEP"),
        ("mã lệnh nguyên văn được miễn", "- Lệnh AS-ZZ-20261107-37 giảm 18% (step_pct).", "KEEP"),
        # R3 — bội số / số viết chữ (kiểm TRƯỚC khi miễn mã: 'x3' có trong tên camp vẫn không che bội số)
        ("bội số 'x  3' hai dấu cách", "- CPI ô M1 tăng x  3 so với tuần trước.", "DROP"),
        ("bội số 'x3' trùng mã trong tên camp", "- CPI ô M1 tăng x3 so với tuần trước.", "DROP"),
        ("'2-fold' (2 = làm tròn 2,08)", "- CPI rose 2-fold vs KPI.", "DROP"),
        ("'hai lần'", "- CPI ô M1 cao hơn KPI hai lần.", "DROP"),
        ("'ba lần'", "- Spend ô M2 tăng ba lần.", "DROP"),
        ("'twofold'", "- CPI rose twofold vs KPI.", "DROP"),
        ("'quadrupled'", "- Spend quadrupled.", "DROP"),
        # R3 — % đổi cách viết đơn vị (25 chỉ là số đếm)
        ("hai dấu cách trước %", "- TTR ô M1 đạt 25  %.", "DROP"),
        ("'pct'", "- TTR ô M1 đạt 25 pct.", "DROP"),
        ("'per cent'", "- TTR ô M1 đạt 25 per cent.", "DROP"),
        ("'điểm %'", "- TTR ô M1 tăng 25 điểm %.", "DROP"),
        ("'%25' (% đứng trước số)", "- TTR ô M1 đạt %25.", "DROP"),
        ("phần nghìn 25‰", "- TTR ô M1 đạt 25‰.", "DROP"),
        ("% của ô khác, dòng nêu loại camp thay mã thị trường", "- TTR ô generic là 31%.", "DROP"),
        ("% đúng ô, dòng nêu loại camp", "- TTR ô brand là 31%.", "KEEP"),
        # R3 — khuyên chỉnh bid/ngân sách đổi cách viết
        ("'Tăng chi' (chi đứng một mình)", "- Tăng chi ô M1 lên 52 USD.", "DROP"),
        ("'Hạ thầu' (thầu đứng một mình)", "- Hạ thầu ô M2 xuống 2,08 USD.", "DROP"),
        ("đòn bẩy trước động từ 'nên nâng thành'", "- Ngân sách ô M1 nên nâng thành 52 USD.", "DROP"),
        ("'nên ở mức' không động từ chỉnh", "- Bid ô M1 nên ở mức 2,4 USD.", "DROP"),
        ("'nên được tăng lên mức'", "- Bid ô M1 nên được tăng lên mức 2,4 USD.", "DROP"),
        ("'Cân nhắc hạ … còn'", "- Cân nhắc hạ bid ô M2 còn 2,08 USD.", "DROP"),
        ("tiếng Anh 'Consider lowering'", "- Consider lowering the M2 bid to 2.08 USD.", "DROP"),
        ("'Đề xuất ngân sách: 52'", "- Đề xuất ngân sách ô M1: 52 USD mỗi ngày.", "DROP"),
        ("'Recommend a bid of'", "- Recommend a bid of 2.4 USD for M1.", "DROP"),
        ("'budget should be'", "- M1 budget should be 52 USD.", "DROP"),
        ("'Nên cho … thêm 52 USD ngân sách'", "- Nên cho ô M1 thêm 52 USD ngân sách.", "DROP"),
        ("không dấu 'Tang bid … len'", "- Tang bid o M1 len 2,4 USD.", "DROP"),
        ("mệnh lệnh sau dấu hai chấm", "- Ô M1: tăng bid lên 2,4 USD.", "DROP"),
        # R3 — câu tả (không từ khuyên) và câu người theo dõi phải GIỮ
        ("tả: spend tăng lên 52", "- Spend ô M1 tăng lên 52 USD trong kỳ.", "KEEP"),
        ("tả: máy đã hạ bid (mã luật có trong bản tóm tắt)", "- Máy đã hạ bid ô M2 xuống 2,08 USD (S6).", "KEEP"),
        ("tả: CPT giảm xuống 2,08", "- CPT trung bình ô M2 giảm xuống 2,08 USD.", "KEEP"),
        ("người theo dõi 'nên kiểm spend'", "- Người theo dõi nên kiểm spend ô M1 (52 USD).", "KEEP"),
        ("người theo dõi 'nên xem … vì spend tăng'", "- Người theo dõi nên xem ô M1 vì spend tăng nhanh.", "KEEP"),
        ("hai ô, mỗi % đúng ô", "- TTR M1 12%, M2 31%.", "KEEP"),
    ]
    bad = []
    for name, line, exp in cases:
        got = "KEEP" if RP.sanitize_narrative(line, pl).strip() else "DROP"
        if got != exp:
            bad.append(f"{name}: {got}≠{exp}")
    h.check(f"R5b diễn giải LLM: {len(cases)} ca probe (bịa/khuyên → bỏ, hợp lệ → giữ)", not bad, "; ".join(bad))
    desc = ["- Spend ô M1 tăng lên 52 USD trong kỳ.", "- Máy đã hạ bid ô M2 xuống 2,08 USD (S6).",
            "- CPT trung bình ô M2 giảm xuống 2,08 USD.", "- Máy định hạ bid ô M2 xuống 2,08 USD."]
    h.check("R5b câu tả thay đổi (không từ khuyên) không bị coi là khuyên chỉnh bid/ngân sách",
            not any(RP._advice_on_lever(x) for x in desc), str([x for x in desc if RP._advice_on_lever(x)]))
    h.check("R5b _num_values: MỘT cách đọc ('1,5'→1,5 · '5.000'→5000 · '2.5'→2,5 · '1.234,56'→1234,56 · mơ hồ → rỗng)",
            RP._num_values("1,5") == {1.5} and RP._num_values("5.000") == {5000.0} and RP._num_values("2.5") == {2.5}
            and RP._num_values("1.234,56") == {1234.56} and RP._num_values("1,234.56") == {1234.56}
            and RP._num_values(".5") == {0.5} and RP._num_values("0,125") == {round(0.125, 2)}
            and RP._num_values("1.2.3") == set() and RP._num_values("1.234.56,7.8") == set())


def _t_adapter(h: Harness) -> None:
    loops = _SCRIPTS / "loops"
    if str(loops) not in sys.path:
        sys.path.insert(0, str(loops))
    import adapter_asa_autopilot as AD
    try:
        AD._selftest()
        ok = True
    except Exception as e:  # noqa: BLE001
        ok = False
        print(f"  adapter: {e}")
    h.check("adapter loop autopilot: selftest", ok)


def _t_test_mail(h: Harness) -> None:
    """SPEC v3 §D.2 (gói Z): thư TEST qua run.process_commands → testing_asa → thư phiếu trả lời (mã DUYET chỉ trong
    thư, CC Leader / Owner) → DUYET <mã test> <mã> của người yêu cầu → TEST_CONFIRM; mã sai → không xác nhận."""
    from asa_autopilot import paths
    from asa_autopilot import run as RUN
    with fakes.fake_root(control=fakes.sample_control_v2(kpi_cpi=2.4, budget_month={"default": 20000.0})) as fr:
        _prep(fr)
        _activate(fr, NOW)
        box, keys = fakes.FakeMailbox(), dict(fakes.FAKE_SECRET_KEYS)
        ld = paths.ledger_dir(CODE, ensure=True)
        lead = f"lead@{fakes.FAKE_DOMAIN}"
        res = RUN.process_commands(CODE, [_mail(lead, 'TEST ZZ ASA M1 "AI" kw: "ai chat", "ai tutor" 15% 21 ngày')],
                                   now=NOW, ledger_dir=ld, keys=keys, mailer=box, send=True)
        r0 = next((r for r in res if r.get("verb") == "TEST"), {})
        tid = str(r0.get("test_id") or "")
        txt = box.sent[-1]["text"] if box.sent else ""
        m = re.search(r"DUYET (AS-ZZ-\d{8}-9\d{3}) ([A-Z2-7]{10})", txt)
        tm = r0.get("ticket_mail") or {}
        h.check("Z-ASA thư TEST → phiếu + thư trả lời [ASA-TEST] có mã DUYET, CC Leader / Owner",
                r0.get("ok") is True and tid.endswith("-9001") and m is not None and m.group(1) == tid
                and tm.get("sent") is True and tm.get("cc_n", 0) >= 1
                and box.sent[-1]["subject"].startswith(f"[{M.SUBJECT_TAG}-TEST]"), f"{r0} {box.subjects()}")
        tok = m.group(2) if m else ""
        h.check("Z-ASA mã xác nhận KHÔNG nằm trong sổ / kết quả lệnh",
                tok and tok not in json.dumps(_lines(), ensure_ascii=False) and tok not in json.dumps(res, default=str))
        bad = RUN.process_commands(CODE, [_mail(lead, f"DUYET {tid} AAAAAAAAAA")], now=NOW, ledger_dir=ld, keys=keys,
                                   mailer=box, send=True)
        h.check("Z-ASA DUYET mã sai → không xác nhận", not any(r.get("ok") for r in bad if r.get("verb") == "DUYET")
                and not any(x.get("event") == "TEST_CONFIRM" for x in _lines()), str(bad)[:300])
        ok = RUN.process_commands(CODE, [_mail(lead, f"DUYET {tid} {tok}")], now=NOW, ledger_dir=ld, keys=keys,
                                  mailer=box, send=True)
        h.check("Z-ASA DUYET <mã test> <mã> của người yêu cầu (khoá runner truyền vào testing_asa) → TEST_CONFIRM",
                any(r.get("ok") for r in ok if r.get("verb") == "DUYET")
                and any(x.get("event") == "TEST_CONFIRM" for x in _lines()), str(ok)[:300])
    # bản gộp 14/11/2026: lệnh MỞ test như TIEPTUC — người có bậc LEADER trong danh bạ runner nhưng KHÔNG có trong
    # control.approvers hiệu lực → không lập phiếu, không ghi sổ (bậc danh bạ thôi chưa đủ)
    with fakes.fake_root(control=fakes.sample_control_v2(kpi_cpi=2.4, budget_month={"default": 20000.0})) as fr:
        _prep(fr)
        book = fakes.sample_approvers()
        book["approvers"]["ZzOther"] = {"emails": [f"other@{fakes.FAKE_DOMAIN}"], "tier": "LEADER",
                                        "products": [CODE]}
        fr.write_json(fr.secrets_dir() / M.APPROVERS_FILE, book)
        _activate(fr, NOW)
        box, keys = fakes.FakeMailbox(), dict(fakes.FAKE_SECRET_KEYS)
        ld = paths.ledger_dir(CODE, ensure=True)
        res = RUN.process_commands(CODE, [_mail(f"other@{fakes.FAKE_DOMAIN}",
                                                'TEST ZZ ASA M1 "AI" kw: "ai chat", "ai tutor" 15% 21 ngày')],
                                   now=NOW, ledger_dir=ld, keys=keys, mailer=box, send=True)
        r1 = next((r for r in res if r.get("verb") == "TEST"), {})
        h.check("Z-ASA TEST của người chỉ có bậc trong danh bạ runner (không có trong control.approvers) → từ chối, "
                "không phiếu, không dòng TEST_* trên sổ",
                r1.get("ok") is False and "control.approvers" in str(r1.get("detail"))
                and not any(str(x.get("event") or "").startswith("TEST_") for x in _lines()), str(r1)[:300])


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("e2e")
    for fn in (_t_report_unit, _t_adapter, _t_scan, _t_borrow, _t_main, _t_readback, _t_watch, _t_quality_job,
               _t_fixes, _t_sim, _t_export, _t_narrative, _t_narrative_probe, _t_alert_incidents, _t_sim_approval, _t_report_crash, _t_brake_alert, _t_funnel_check, _t_sim_label,
               _t_test_mail):
        try:
            fn(h)
        except Exception:  # noqa: BLE001
            import traceback
            h.check(f"{fn.__name__} không ném lỗi", False, traceback.format_exc()[-1500:])
    return h.result()
