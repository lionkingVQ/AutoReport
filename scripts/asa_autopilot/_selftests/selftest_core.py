"""selftest_core — lõi network-agnostic: sổ chuỗi băm, trạng thái suy ra, giấy phép, lệnh email, kích hoạt,
kill, đồng hồ, runner. Offline, chỉ thư mục tạm; định danh giả của fakes (ZZ, example.test)."""
from __future__ import annotations

import json
import shutil
import subprocess
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from asa_autopilot import fakes
from asa_autopilot._selftests import Harness
from asa_autopilot.core import activation, clock, commands, kill, ledger, runner

UTC = timezone.utc
CODE = fakes.FAKE_CODE
DOM = fakes.FAKE_DOMAIN
KEY = fakes.FAKE_SECRET_KEYS["ledger"]
AKEY = fakes.FAKE_SECRET_KEYS["approval"]
PKEY = fakes.FAKE_SECRET_KEYS["permit"]


def _t(s: str) -> datetime:
    return datetime.fromisoformat(s).replace(tzinfo=UTC)


def _act(aid: str, *, ek: str = "C:1/A:2/K:3", fld: str = "bid", before=1.0, after=1.2, rule="R5_SCALE",
         state="PROPOSED", parent=None) -> dict:
    return {"action_id": aid, "product": CODE, "rule_id": rule, "entity_key": ek, "field": fld, "op": "SET",
            "before": before, "after": after, "direction": "UP", "state": state, "parent_action_id": parent}


def _rewrite(directory: Path, fn) -> None:
    """Sửa file sổ trực tiếp (giả lập kẻ sửa tay) — fn(list[str]) -> list[str] trên file tháng đầu."""
    p = sorted(directory.glob("*.jsonl"))[0]
    lines = p.read_text(encoding="utf-8").splitlines()
    p.write_text("\n".join(fn(lines)) + "\n", encoding="utf-8")


def _test_ledger_chain(h: Harness, tmp: Path) -> None:
    sd = tmp / "keys"
    sd.mkdir()
    (sd / "ledger-hmac.key").write_text(KEY.hex(), encoding="utf-8")
    h.check("read_key đọc khoá hex", ledger.read_key(sd, "ledger") == KEY)
    h.raises("read_key thiếu khoá → LedgerError", ledger.LedgerError, ledger.read_key, sd, "permit")

    d = tmp / "led"
    now = _t("2026-11-05T03:00:00")
    w = ledger.append(d, [ledger.entry("RUN_START", product=CODE, slot="MAIN", day="2026-11-05"),
                          ledger.entry("PROPOSED", product=CODE, action=_act("AS-ZZ-20261105-01")),
                          ledger.entry("ALERT", product=CODE, level="P2", nan_value=float("nan"))], key=KEY, now=now)
    lines = ledger.read(d)
    h.check("append ghi 3 dòng seq 1..3", [x["seq"] for x in lines] == [1, 2, 3] and len(w) == 3)
    h.check("NaN thành null", lines[2].get("nan_value") is None)
    ok, idx, why = ledger.verify(lines, KEY)
    h.check("verify sổ nguyên vẹn", ok and idx is None, why)
    ledger.append(d, [ledger.entry("RUN_DONE", product=CODE, slot="MAIN", day="2026-12-01")], key=KEY,
                  now=_t("2026-12-01T03:00:00"))
    files = sorted(p.name for p in d.glob("*.jsonl"))
    lines = ledger.read(d)
    h.check("chuỗi nối xuyên 2 file tháng", files == ["2026-11.jsonl", "2026-12.jsonl"]
            and ledger.verify(lines, KEY)[0] and lines[-1]["prev_hash"] == lines[-2]["hash"])
    h.check("sai khoá bị bắt ở dòng 0", ledger.verify(lines, b"x" * 32)[:2] == (False, 0))
    h.raises("dòng thiếu event bị từ chối", ValueError, ledger.append, d, [{"product": CODE}], key=KEY, now=now)

    def copy_dir(name: str) -> Path:
        c = tmp / name
        shutil.copytree(d, c)
        return c

    c1 = copy_dir("tamper")
    _rewrite(c1, lambda ls: [ls[0], ls[1], ls[2].replace('"P2"', '"P1"')])
    ok, idx, _ = ledger.verify(ledger.read(c1), KEY)
    h.check("sửa 1 dòng bị bắt đúng chỗ", not ok and idx == 2, f"idx={idx}")
    c2 = copy_dir("delete")
    _rewrite(c2, lambda ls: [ls[0], ls[2]])
    ok, idx, _ = ledger.verify(ledger.read(c2), KEY)
    h.check("xoá dòng giữa bị bắt", not ok and idx == 1, f"idx={idx}")
    c3 = copy_dir("reorder")
    _rewrite(c3, lambda ls: [ls[1], ls[0], ls[2]])
    h.check("đổi thứ tự dòng bị bắt", not ledger.verify(ledger.read(c3), KEY)[0])
    c4 = copy_dir("insert")
    forged = dict(json.loads((c4 / "2026-11.jsonl").read_text(encoding="utf-8").splitlines()[1]))
    forged.update({"seq": 3, "event": "RESUME", "prev_hash": forged["hash"]})
    forged["hash"] = "f" * 64

    def ins(ls):
        return ls[:2] + [json.dumps(forged)] + ls[2:]
    _rewrite(c4, ins)
    ok, idx, _ = ledger.verify(ledger.read(c4), KEY)
    h.check("chèn dòng giả bị bắt", not ok and idx == 2, f"idx={idx}")
    c5 = copy_dir("corrupt")
    with open(c5 / "2026-12.jsonl", "a", encoding="utf-8") as fh:
        fh.write('{"seq": 5, "event": "KI')
    h.raises("dòng cuối hỏng → không ghi tiếp", ledger.LedgerError, ledger.append, c5,
             [ledger.entry("ALERT", product=CODE)], key=KEY, now=now)
    h.check("dòng hỏng → derive_state coi như dừng", ledger.derive_state(ledger.read(c5), now=now).killed)


def _lifecycle_lines(tmp: Path) -> tuple[list[dict], datetime]:
    d = tmp / "life"
    E = ledger.entry
    t0 = _t("2026-11-01T02:00:00")
    ledger.append(d, [E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261101-01")),
                      E("INTENT", product=CODE, action_id="AS-ZZ-20261101-01"),
                      E("EXECUTED", product=CODE, action_id="AS-ZZ-20261101-01"),
                      E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261101-02", state="BLOCKED", ek="C:9"))],
                  key=KEY, now=t0)
    t1 = _t("2026-11-02T02:00:00")
    ledger.append(d, [E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261102-01", after=1.4, before=1.2)),
                      E("EXECUTED", product=CODE, action_id="AS-ZZ-20261102-01"),
                      E("WATCH_RESULT", product=CODE, action_id="AS-ZZ-20261101-01", verdict="KEEP"),
                      E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261102-02", rule="W_REVERT", after=1.2,
                                                               before=1.4, parent="AS-ZZ-20261102-01")),
                      E("EXECUTED", product=CODE, action_id="AS-ZZ-20261102-02"),
                      E("ROLLED_BACK", product=CODE, action_id="AS-ZZ-20261102-01",
                        rolled_back_by="AS-ZZ-20261102-02"),
                      E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261102-03", fld="daily_budget",
                                                               ek="C:1", state="PENDING_APPROVAL")),
                      E("APPROVED", product=CODE, action_id="AS-ZZ-20261102-03", handle="ZzLead", tier="LEADER",
                        ceiling_pct=1.35, expires_at="2026-11-03T02:00:00+00:00"),
                      E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261102-04", fld="daily_budget",
                                                               ek="C:5", state="PENDING_APPROVAL")),
                      E("APPROVED", product=CODE, action_id="AS-ZZ-20261102-04", handle="ZzLead", tier="LEADER"),
                      E("STALE", product=CODE, action_id="AS-ZZ-20261102-04"),
                      E("HUMAN_EDIT", product=CODE, entity_key="C:7", field="daily_budget", old=10, new=20,
                        changed_at="2026-11-01T20:00:00+00:00"),
                      E("MEMORY_UPDATE", product=CODE, payload={"v": 1}),
                      E("MEMORY_UPDATE", product=CODE, payload={"v": 2}),
                      E("SELFCHECK", product=CODE, ok=True),
                      E("RUN_DONE", product=CODE, slot="MAIN", day="2026-11-02")],
                  key=KEY, now=t1)
    return ledger.read(d), t1


def _test_derive(h: Harness, tmp: Path) -> None:
    lines, t1 = _lifecycle_lines(tmp)
    st = ledger.derive_state(lines, now=t1 + timedelta(hours=1))
    a1 = st.actions["AS-ZZ-20261101-01"]
    h.check("PROPOSED→INTENT→EXECUTED→KEEP = VERIFIED, có executed_at",
            a1["state"] == "VERIFIED" and a1["executed_at"] and [x["event"] for x in a1["history"]]
            == ["PROPOSED", "INTENT", "EXECUTED", "WATCH_RESULT"], str(a1.get("state")))
    h.check("PROPOSED BLOCKED giữ BLOCKED, không tính đã áp",
            st.actions["AS-ZZ-20261101-02"]["state"] == "BLOCKED"
            and "AS-ZZ-20261101-02" not in {a["action_id"] for a in ledger.executed(st)})
    a3 = st.actions["AS-ZZ-20261102-01"]
    h.check("ROLLED_BACK ghi action con hoàn", a3["state"] == "ROLLED_BACK"
            and a3["rolled_back_by"] == "AS-ZZ-20261102-02")
    h.check("action con mang parent_action_id",
            st.actions["AS-ZZ-20261102-02"]["parent_action_id"] == "AS-ZZ-20261102-01")
    h.check("reverted_levels trả mức bị hoàn",
            ledger.reverted_levels(st, "C:1/A:2/K:3", "bid", _t("2026-10-01T00:00:00")) == [1.4])
    h.check("approvals: còn hạn giữ, STALE bỏ", set(st.approvals) == {"AS-ZZ-20261102-03"}
            and st.approvals["AS-ZZ-20261102-03"]["tier"] == "LEADER")
    st_late = ledger.derive_state(lines, now=_t("2026-11-04T00:00:00"))
    h.check("approval quá expires_at bị loại", "AS-ZZ-20261102-03" not in st_late.approvals)
    le = ledger.last_executed(st, "C:1/A:2/K:3", "bid")
    h.check("last_executed lấy lần áp mới nhất", le and le["action_id"] == "AS-ZZ-20261102-02")
    h.check("executed_since lọc theo mốc", [a["action_id"] for a in ledger.executed_since(
        st, since=_t("2026-11-02T00:00:00"), entity_key="C:1/A:2/K:3")] == ["AS-ZZ-20261102-01", "AS-ZZ-20261102-02"])
    he = ledger.human_edit_since(st, "C:7", "daily_budget", _t("2026-11-01T00:00:00"))
    h.check("human_edit_since tìm thấy theo giờ người sửa", he and he["new"] == 20 and he["ts"].startswith("2026-11-01T20"))
    h.check("human_edit_since lệch trường / quá mốc → None",
            ledger.human_edit_since(st, "C:7", "status", _t("2026-11-01T00:00:00")) is None
            and ledger.human_edit_since(st, "C:7", None, _t("2026-11-01T21:00:00")) is None)
    h.check("memory = MEMORY_UPDATE mới nhất; selfcheck có", st.memory == {"v": 2} and st.selfcheck
            and st.selfcheck.get("ok") is True)
    h.check("run_done đúng ngày + lượt", ledger.run_done(st, date(2026, 11, 2), "MAIN")
            and not ledger.run_done(st, date(2026, 11, 2), "EVENING")
            and not ledger.run_done(st, date(2026, 11, 1), "MAIN"))
    h.check("next_action_id tăng tiếp + tôn trọng taken",
            ledger.next_action_id(st, CODE, date(2026, 11, 2), prefix="AS") == "AS-ZZ-20261102-05"
            and ledger.next_action_id(st, CODE, date(2026, 11, 2), prefix="AS", taken=["AS-ZZ-20261102-09"])
            == "AS-ZZ-20261102-10"
            and ledger.next_action_id(st, CODE, date(2026, 11, 3), prefix="AS") == "AS-ZZ-20261103-01")
    h.check("head_hash = hash dòng cuối", st.head_hash == lines[-1]["hash"] and st.last_seq == len(lines))

    # kill / resume / tự dừng
    d = tmp / "killres"
    E = ledger.entry
    t = _t("2026-11-05T01:00:00")
    ledger.append(d, [E("KILL", product=CODE, reason="DUNG từ thư", source="email")], key=KEY, now=t)
    s1 = ledger.derive_state(ledger.read(d), now=t)
    ledger.append(d, [E("RESUME", product=CODE, reason="TIEPTUC", source="email")], key=KEY, now=t)
    s2 = ledger.derive_state(ledger.read(d), now=t)
    ledger.append(d, [E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261105-01")),
                      E("UNKNOWN", product=CODE, action_id="AS-ZZ-20261105-01")], key=KEY, now=t)
    s3 = ledger.derive_state(ledger.read(d), now=t)
    h.check("KILL → dừng; RESUME → bỏ dừng; UNKNOWN → dừng",
            s1.killed and "DUNG" in s1.kill_reason and not s2.killed and s3.killed and "UNKNOWN" in s3.kill_reason)
    d2 = tmp / "rbm"
    ledger.append(d2, [E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261105-02")),
                       E("READBACK_MISMATCH", product=CODE, action_id="AS-ZZ-20261105-02")], key=KEY, now=t)
    s4 = ledger.derive_state(ledger.read(d2), now=t)
    h.check("READBACK_MISMATCH → dừng + state", s4.killed
            and s4.actions["AS-ZZ-20261105-02"]["state"] == "READBACK_MISMATCH")

    # count_on_day qua nửa đêm múi giờ
    d3 = tmp / "midnight"
    ledger.append(d3, [E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261107-01")),
                       E("EXECUTED", product=CODE, action_id="AS-ZZ-20261107-01"),
                       E("PROPOSED", product=CODE, action=_act("AS-ZZ-20261107-02", fld="existence", ek="C:1/A:2/N:x",
                                                                 rule="S2_NEGATIVE")),
                       E("ALREADY_APPLIED", product=CODE, action_id="AS-ZZ-20261107-02")],
                  key=KEY, now=_t("2026-11-07T16:30:00"))
    s5 = ledger.derive_state(ledger.read(d3), now=_t("2026-11-07T17:00:00"))
    c_utc = ledger.count_on_day(s5, date(2026, 11, 7), "UTC")
    c_p8 = ledger.count_on_day(s5, date(2026, 11, 8), "+08:00")
    c_p8_prev = ledger.count_on_day(s5, date(2026, 11, 7), "+08:00")
    h.check("count_on_day theo ngày LOCAL (16:30Z = 00:30 hôm sau ở +08)",
            c_utc["total"] == 2 and c_p8["total"] == 2 and c_p8_prev["total"] == 0, f"{c_utc} {c_p8} {c_p8_prev}")
    h.check("count_on_day: numeric chỉ tính bid/budget/…; by_rule/by_entity",
            c_utc["numeric"] == 1 and c_utc["by_rule"] == {"R5_SCALE": 1, "S2_NEGATIVE": 1}
            and c_utc["by_entity"].get("C:1/A:2/K:3") == 1)
    try:
        c_iana = ledger.count_on_day(s5, date(2026, 11, 8), "Etc/GMT-8")
        h.check("count_on_day với múi giờ IANA", c_iana["total"] == 2)
    except ValueError:
        h.check("count_on_day với múi giờ IANA (thiếu tzdata → báo lỗi rõ)", True)

    # export làm sạch
    ex = ledger.export_sanitized([{"seq": 1, "event": "COMMAND", "product": CODE, "hash": "a" * 64,
                                   "prev_hash": ledger.GENESIS, "from_addr": f"lead@{DOM}", "token": "ABCDEFGHIJ",
                                   "note": f"gửi bởi lead@{DOM}", "handle": "ZzLead"}])
    blob = json.dumps(ex, ensure_ascii=False)
    h.check("export_sanitized bỏ email/token, giữ handle + 16 ký tự mã băm",
            "@" not in blob and "ABCDEFGHIJ" not in blob and "ZzLead" in blob and ex[0]["hash_prefix"] == "a" * 16)

    # QUALITY_WEEK: giữ bản của tuần cohort mới nhất (dòng tuần cũ ghi sau không đè; cùng tuần → dòng sau thắng)
    qw = lambda seq, wk, cs, at: {"seq": seq, "event": "QUALITY_WEEK", "product": CODE, "week": wk,  # noqa: E731
                                  "cohort_start": cs, "assessed_at": at, "markets": {"M1": {"state": "GREEN"}}}
    st_q = ledger.derive_state([qw(1, "2026-W44", "2026-10-26", "a"), qw(2, "2026-W43", "2026-10-19", "b"),
                                qw(3, "2026-W44", "2026-10-26", "c")], now=t1)
    h.check("derive_state QUALITY_WEEK: giữ tuần cohort mới nhất, cùng tuần thì dòng sau thắng",
            (st_q.quality_week or {}).get("week") == "2026-W44" and st_q.quality_week.get("assessed_at") == "c"
            and ledger.derive_state([], now=t1).quality_week is None, str(st_q.quality_week))


def _test_permit(h: Harness) -> None:
    p = ledger.issue_permit(PKEY, "AS-ZZ-20261107-01", "C:1/A:2/K:3", "bid", 1.25)
    h.check("permit 32 hex", len(p) == 32 and all(c in "0123456789abcdef" for c in p))
    h.check("verify_permit đúng", ledger.verify_permit(PKEY, p, "AS-ZZ-20261107-01", "C:1/A:2/K:3", "bid", 1.25))
    h.check("verify_permit sai giá trị / trường / id / khoá đều trượt",
            not ledger.verify_permit(PKEY, p, "AS-ZZ-20261107-01", "C:1/A:2/K:3", "bid", 1.26)
            and not ledger.verify_permit(PKEY, p, "AS-ZZ-20261107-01", "C:1/A:2/K:3", "default_bid", 1.25)
            and not ledger.verify_permit(PKEY, p, "AS-ZZ-20261107-02", "C:1/A:2/K:3", "bid", 1.25)
            and not ledger.verify_permit(KEY, p, "AS-ZZ-20261107-01", "C:1/A:2/K:3", "bid", 1.25)
            and not ledger.verify_permit(PKEY, None, "AS-ZZ-20261107-01", "C:1/A:2/K:3", "bid", 1.25))
    h.check("permit: 2 và 2.0 cùng giấy phép",
            ledger.issue_permit(PKEY, "x", "e", "bid", 2) == ledger.issue_permit(PKEY, "x", "e", "bid", 2.0))


def _test_tokens(h: Harness) -> None:
    now = _t("2026-11-07T03:00:00")
    scope = {"verb": "DUYET", "action_id": "AS-ZZ-20261107-01", "expires_at": "2026-11-08T03:00:00+00:00"}
    tok = commands.issue_token(scope, AKEY)
    h.check("token 10 ký tự base32", len(tok) == 10 and all(c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567" for c in tok))
    h.check("token đúng (kể cả gõ chữ thường)", commands.verify_token(tok, scope, AKEY, now=now)
            and commands.verify_token(tok.lower(), scope, AKEY, now=now))
    bad = ("A" if tok[0] != "A" else "B") + tok[1:]
    h.check("token sai bị từ chối", not commands.verify_token(bad, scope, AKEY, now=now))
    h.check("token hết hạn bị từ chối", not commands.verify_token(tok, scope, AKEY, now=_t("2026-11-08T03:00:01")))
    h.check("token sai scope (id khác / verb khác / khoá khác) bị từ chối",
            not commands.verify_token(tok, {**scope, "action_id": "AS-ZZ-20261107-02"}, AKEY, now=now)
            and not commands.verify_token(tok, {**scope, "verb": "KICHHOAT"}, AKEY, now=now)
            and not commands.verify_token(tok, scope, KEY, now=now))


def _test_parse(h: Harness) -> None:
    tok = "ABCDE23456"
    text = ("Dừng zz\n\nDUYỆT AS-ZZ-20261107-01 abcde23456\nchữ ký\nDUNG ALL\n\n"
            "Vào Th 6, 7 thg 11, 2026 lúc 10:00 Bot <bot@example.test> đã viết:\n> DUNG HOAN ZZ\n")
    body = commands.strip_quoted(text)
    cmds = commands.parse_commands(body)
    h.check("trích dẫn bị bỏ + không dấu + dòng rác bị bỏ qua (đọc tiếp — cùng bộ quét dòng với UAC)",
            [(c.verb, c.args) for c in cmds] == [("DUNG", ["ZZ"]), ("DUYET", ["AS-ZZ-20261107-01", tok]),
                                                 ("DUNG", ["ALL"])],
            str([(c.verb, c.args) for c in cmds]))
    h.check("strip_quoted bỏ khối 'On … wrote:' nhiều dòng",
            commands.strip_quoted("DUNG ZZ\nOn Fri, Nov 7, 2026 at 10:00 AM Bot <\nbot@example.test> wrote:\n"
                                  "DUNG ALL") == "DUNG ZZ")
    html = ('<div dir="ltr">TIEPTUC ZZ ' + tok + '<br></div><div class="gmail_quote">'
            '<blockquote>DUNG ALL</blockquote></div>')
    hc = commands.parse_commands(commands.strip_quoted("", html))
    h.check("html: gmail_quote/blockquote bị bỏ", [(c.verb, c.args) for c in hc] == [("TIEPTUC", ["ZZ", tok])])
    fw = commands.parse_commands("ＤＵＮＧ\u3000ｚｚ\nDỪNG\u200b HOÀN ZZ\nTỪ CHỐI AS-ZZ-20261107-01 CPI biên quá cao")
    h.check("toàn-độ rộng / ký tự ẩn / lệnh hai chữ",
            [c.verb for c in fw] == ["DUNG", "DUNG HOAN", "TUCHOI"] and fw[0].args == ["ZZ"]
            and fw[2].args == ["AS-ZZ-20261107-01", "CPI biên quá cao"], str([(c.verb, c.args) for c in fw]))
    many = commands.parse_commands("\n".join(f"TUCHOI AS-ZZ-20261107-0{i} x" for i in range(8)))
    h.check("thừa 5 lệnh (không phải dừng) → chỉ lấy 5 lệnh đầu", len(many) == 5
            and many[-1].args[0] == "AS-ZZ-20261107-04")
    stops = commands.parse_commands("\n".join(f"DUNG Z{i}" for i in range(8)))
    h.check("lệnh DUNG không tính vào trần 5 lệnh (không bao giờ rơi lệnh dừng)", len(stops) == 8)
    greet = commands.parse_commands("Chào bot,\nDUNG ZZ")
    h.check("lời chào đầu thư → vẫn đọc DUNG ZZ (như UAC)", [(c.verb, c.args) for c in greet] == [("DUNG", ["ZZ"])])
    h.check("câu thường / mã sai → không lệnh nào",
            commands.parse_commands("Dừng lại giúp mình nhé") == []
            and commands.parse_commands("DUYET AS-ZZ-20261107-01 0000000000") == []
            and commands.parse_commands("KICHHOAT ALL " + tok) == []
            and commands.parse_commands("DUNG HOAN ALL") == [])


def _test_sender(h: Harness) -> None:
    appr = fakes.sample_approvers()
    good_auth = f"mx.{DOM}; dkim=pass header.d={DOM}; spf=pass"

    def mail(frm: str, *, auth: str | None = good_auth, headers: dict | None = None) -> commands.InboundMail:
        return commands.InboundMail(from_addr=frm, subject="Re: [ASA-DUYET]", text="DUYET x", headers=headers or {},
                                    auth_results=auth)

    kw = dict(domains=[DOM], product=CODE, bot_mailbox=fakes.FAKE_MAILBOX)
    ok, hd, _ = commands.verify_sender(mail(f"Lead <lead@{DOM}>"), appr, need_tier="LEADER", **kw)
    h.check("người duyệt đúng bậc hợp lệ", ok and hd == "ZzLead")
    h.check("domain lạ bị từ chối", not commands.verify_sender(mail("lead@evil.test"), appr, need_tier="LEADER", **kw)[0])
    h.check("không có trong danh sách bị từ chối",
            not commands.verify_sender(mail(f"intern@{DOM}"), appr, need_tier="LEADER", **kw)[0])
    h.check("thiếu bậc (LEADER duyệt việc cần OWNER) bị từ chối",
            not commands.verify_sender(mail(f"lead@{DOM}"), appr, need_tier="OWNER", **kw)[0]
            and commands.verify_sender(mail(f"owner@{DOM}"), appr, need_tier="OWNER", **kw)[0])
    h.check("thư mang header người gửi do máy dựng bị từ chối",
            not commands.verify_sender(mail(f"owner@{DOM}", headers={commands.SENDER_HEADER.lower(): "send_email.py"}), appr,
                                       need_tier="OWNER", **kw)[0])
    h.check("thư từ hộp thư bot bị từ chối (kể cả lệnh DUNG)",
            not commands.verify_sender(mail(fakes.FAKE_MAILBOX), appr, need_tier=None, **kw)[0])
    h.check("auth fail / thiếu auth bị từ chối",
            not commands.verify_sender(mail(f"lead@{DOM}", auth="dkim=fail; spf=softfail"), appr,
                                       need_tier="LEADER", **kw)[0]
            and not commands.verify_sender(mail(f"lead@{DOM}", auth=None), appr, need_tier="LEADER", **kw)[0])
    ok_d, hd_d, _ = commands.verify_sender(mail(f"anyone@{DOM}"), appr, need_tier=None, **kw)
    h.check("DUNG chỉ cần domain công ty", ok_d and hd_d is None)
    h.check("người duyệt ngoài phạm vi sản phẩm bị từ chối",
            not commands.verify_sender(mail(f"lead@{DOM}"), appr, need_tier="LEADER", domains=[DOM],
                                       product=fakes.FAKE_SIBLING, bot_mailbox=fakes.FAKE_MAILBOX)[0])
    # giả mạo From: kẻ ngoài pass SPF cho domain CỦA HỌ, DMARC fail → không được coi là người duyệt
    spoof = f"mx.test; spf=pass smtp.mailfrom=attacker.test; dkim=none; dmarc=fail (p=NONE) header.from={DOM}"
    h.check("giả mạo From: chỉ spf=pass (domain phong bì khác) + dmarc=fail → từ chối",
            not commands.verify_sender(mail(f"owner@{DOM}", auth=spoof), appr, need_tier="OWNER", **kw)[0])
    h.check("dkim=pass nhưng header.d là domain KHÁC From → từ chối",
            not commands.verify_sender(mail(f"owner@{DOM}", auth="mx.test; dkim=pass header.d=attacker.test"),
                                       appr, need_tier="OWNER", **kw)[0])
    h.check("dmarc=pass header.from đúng domain → hợp lệ",
            commands.verify_sender(mail(f"owner@{DOM}", auth=f"mx.test; dkim=none; dmarc=pass header.from={DOM}"),
                                   appr, need_tier="OWNER", **kw)[0])
    h.check("dkim=pass header.d là subdomain của From (căn chỉnh relaxed) → hợp lệ",
            commands.verify_sender(mail(f"owner@{DOM}", auth=f"mx.test; dkim=pass header.d=mail.{DOM}"),
                                   appr, need_tier="OWNER", **kw)[0])
    h.check("DUNG cũng cần chứng thực domain (spf=pass đứng riêng không đủ)",
            not commands.verify_sender(mail(f"anyone@{DOM}", auth="mx.test; spf=pass smtp.mailfrom=attacker.test"),
                                       appr, need_tier=None, **kw)[0])


def _test_activation(h: Harness, tmp: Path) -> None:
    d = tmp / "act"
    (d / "eng" / "sub").mkdir(parents=True)
    ctl, pol, appr = d / "control.json", d / "policy.json", d / "approvers.json"
    ctl.write_text('{"kpi_cpi": 2.0}\n', encoding="utf-8")
    pol.write_bytes(b'{"a": 1}\r\n')
    appr.write_text("{}", encoding="utf-8")
    e1, e2 = d / "eng" / "a.py", d / "eng" / "sub" / "b.py"
    e1.write_text("x = 1\n", encoding="utf-8")
    e2.write_text("y = 2\n", encoding="utf-8")
    kw = dict(control_path=ctl, policy_path=pol, engine_paths=[e2, e1], approvers_path=appr)
    hs = activation.compute_hashes(**kw)
    h.check("4 mã băm sha256", set(hs) == set(activation.HASH_KEYS) and all(len(v) == 64 for v in hs.values()))
    h.check("CRLF/LF cùng mã băm; thứ tự engine_paths không đổi mã",
            activation.file_hash(pol) == __import__("hashlib").sha256(b'{"a": 1}\n').hexdigest()
            and activation.compute_hashes(**{**kw, "engine_paths": [e1, e2]})["engine"] == hs["engine"])
    h.check("approvers None → missing", activation.compute_hashes(**{**kw, "approvers_path": None})["approvers"]
            == activation.MISSING)
    ld = tmp / "actled"
    t = _t("2026-11-06T03:00:00")
    ledger.append(ld, [ledger.entry("ACTIVATE", product=CODE, hashes=hs, handle="ZzOwner")], key=KEY, now=t)
    st = ledger.derive_state(ledger.read(ld), now=t)
    h.check("is_activated khi 4 mã khớp", activation.is_activated(st, hs))
    ctl.write_text('{"kpi_cpi": 2.5}\n', encoding="utf-8")
    hs2 = activation.compute_hashes(**kw)
    diff = activation.activation_diff(hs, hs2)
    h.check("đổi control → mất kích hoạt + diff nêu đúng thành phần",
            not activation.is_activated(st, hs2) and "file điều khiển" in diff and "policy chung" not in diff, diff)
    e1.write_text("x = 3\n", encoding="utf-8")
    h.check("đổi mã engine → mã engine đổi", activation.compute_hashes(**kw)["engine"] != hs["engine"])
    h.check("activation_diff không đổi / chưa kích hoạt",
            activation.activation_diff(hs, dict(hs)) == "không đổi"
            and "chưa kích hoạt" in activation.activation_diff(None, hs))
    ledger.append(ld, [ledger.entry("KILL", product=CODE, reason="DUNG")], key=KEY, now=t)
    st2 = ledger.derive_state(ledger.read(ld), now=t)
    h.check("KILL sau ACTIVATE → không còn kích hoạt", not activation.is_activated(st2, hs))
    h.check("chưa có ACTIVATE → False", not activation.is_activated(ledger.LedgerState(), hs))


def _test_kill_clock_runner(h: Harness, tmp: Path) -> None:
    kf = tmp / "KILL"
    pol = {"global": {"kill_switch": False}}
    h.check("không nguồn nào bật → không dừng", kill.is_killed(policy=pol, state=ledger.LedgerState(), kill_file=kf)
            == (False, ""))
    h.check("policy kill_switch → dừng",
            kill.is_killed(policy={"global": {"kill_switch": True}}, state=ledger.LedgerState(), kill_file=kf)[0])
    h.check("state.killed → dừng kèm lý do",
            "abc" in kill.is_killed(policy=pol, state=ledger.LedgerState(killed=True, kill_reason="abc"),
                                    kill_file=kf)[1])
    kill.touch_kill_file(kf, "khẩn")
    h.check("file dừng khẩn → dừng; gỡ file → hết", kill.is_killed(policy=pol, state=ledger.LedgerState(),
                                                                    kill_file=kf)[0]
            and kill.clear_kill_file(kf) and not kf.exists())
    h.check("policy hỏng / sổ không đọc được → coi như dừng",
            kill.is_killed(policy=None, state=ledger.LedgerState(), kill_file=None)[0]
            and kill.is_killed(policy=pol, state=None, kill_file=None)[0])

    # đồng hồ: Thứ Bảy 07/11/2026 16:30Z
    now = _t("2026-11-07T16:30:00")
    h.check("in_window theo giờ local [start,end) + thứ",
            clock.in_window(now, "UTC", [10, 17], list(range(7)))
            and not clock.in_window(now, "+08:00", [10, 17], list(range(7)))      # 00:30 CN
            and clock.in_window(now, "+08:00", [22, 2], [6])                        # khung qua nửa đêm, CN
            and not clock.in_window(now, "UTC", [10, 17], [0, 1, 2, 3, 4])          # T7 không thuộc T2–T6
            and not clock.in_window(_t("2026-11-07T17:00:00"), "UTC", [10, 17], list(range(7))))
    h.check("data_as_of / month_key / days_in_month",
            clock.data_as_of(now, "+08:00", 2) == date(2026, 11, 6) and clock.month_key(date(2026, 2, 3)) == "2026-02"
            and clock.days_in_month(date(2028, 2, 10)) == 29)
    h.raises("giờ trần (không tz) bị từ chối", ValueError, clock.local, datetime(2026, 11, 7), "UTC")
    h.raises("múi giờ không đọc được → ValueError", ValueError, clock.local, now, "Không/Có")

    # runner
    me = runner.identity()
    h.check("is_runner (đường cũ, D3 nhiều máy): LUÔN False — kể cả khối runner khớp đúng máy này (không cấp quyền "
            "ghi theo tên máy; quyền = giữ khoá sổ khoá chung)",
            not runner.is_runner({"runner": {"host": "", "user": ""}}) and not runner.is_runner({})
            and not runner.is_runner({"runner": {"host": me["host"].upper(), "user": me["user"]}})
            and not runner.is_runner({"runner": {"host": me["host"] + "-x", "user": me["user"]}}))
    nonrepo = tmp / "norepo"
    nonrepo.mkdir()
    h.check("git: ngoài repo → head rỗng, worktree không sạch",
            runner.git_head(nonrepo) == "" and runner.worktree_clean(nonrepo) is False)
    repo = tmp / "repo"
    repo.mkdir()
    try:
        g = ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.test", "-c",
             "commit.gpgsign=false"]
        subprocess.run(["git", "init", "-q", str(repo)], check=True, capture_output=True)
        (repo / "f.txt").write_text("1", encoding="utf-8")
        subprocess.run(g + ["add", "f.txt"], check=True, capture_output=True)
        subprocess.run(g + ["commit", "-q", "--no-verify", "-m", "t"], check=True, capture_output=True)
        head_ok, clean_ok = len(runner.git_head(repo)) == 40, runner.worktree_clean(repo)
        (repo / "f.txt").write_text("2", encoding="utf-8")
        h.check("git: repo sạch → head 40 ký tự, sạch; sửa file → bẩn",
                head_ok and clean_ok and not runner.worktree_clean(repo))
    except Exception as e:  # noqa: BLE001
        h.check("git: dựng repo thử", False, f"{type(e).__name__}: {e}")
    lk = tmp / "lock"
    with runner.run_lock(lk, timeout=1):
        h.raises("run_lock đang giữ → LockTimeout", runner.LockTimeout, lambda: runner.run_lock(lk, timeout=0.2)
                 .__enter__())
    with runner.run_lock(lk, timeout=0.5):
        h.check("run_lock nhả rồi lấy lại được", True)


def _test_worktree(h: Harness, tmp: Path) -> None:
    """G05 (D5, 14/11/2026) chỉ xét file ĐƯỜNG GHI (mã engine/lõi, writer, send_email, config/*autopilot*.json,
    projects.json, control của sản phẩm): báo cáo ngày / dữ liệu kéo về / docs / file lạ ngoài đường ghi không làm
    'bẩn'; git đọc lỗi → bẩn (fail-closed)."""
    import subprocess
    from asa_autopilot.core import runner
    from asa_autopilot import config, fakes, run as RUN
    repo = tmp / "wt_repo"
    (repo / "scripts" / "asa_autopilot").mkdir(parents=True)
    (repo / "config").mkdir()
    (repo / "docs").mkdir()
    (repo / "products" / "ZZ" / "Reports" / "UA").mkdir(parents=True)
    (repo / "products" / "ZZ" / "Raw Data").mkdir(parents=True)
    (repo / "products" / "ZZ" / "product-info").mkdir(parents=True)
    (repo / "scripts" / "asa_autopilot" / "a.py").write_text("x = 1\n", encoding="utf-8")
    (repo / "scripts" / "khac.py").write_text("x = 1\n", encoding="utf-8")
    (repo / "config" / "asa_autopilot.json").write_text("{}\n", encoding="utf-8")
    (repo / "docs" / "d.md").write_text("a\n", encoding="utf-8")
    (repo / "products" / "ZZ" / "Raw Data" / "d.csv").write_text("a\n1\n", encoding="utf-8")

    def git(*a: str) -> int:
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True).returncode
    if git("init", "-q") != 0:
        h.check("worktree: có git để thử", False, "không chạy được git init")
        return
    git("-c", "user.email=t@t", "-c", "user.name=t", "add", "-A")
    git("-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "x", "--no-verify")
    with fakes.fake_root():
        def st() -> dict:
            return config.write_path_state("ZZ", dirty=runner.dirty_paths(repo))
        h.check("worktree sạch sau commit → G05 đạt", st()["ok"] and runner.worktree_clean(repo), str(st()))
        (repo / "products" / "ZZ" / "Reports" / "UA" / "all_ua_asa_x_asa-autopilot-daily_x.md").write_text(
            "r", encoding="utf-8")
        (repo / "products" / "ZZ" / "Raw Data" / "d.csv").write_text("a\n2\n", encoding="utf-8")
        (repo / "docs" / "d.md").write_text("b\n", encoding="utf-8")
        (repo / "scripts" / "khac.py").write_text("x = 2\n", encoding="utf-8")
        h.check("báo cáo ngày + CSV kéo lại + docs + script ngoài đường ghi: git thô = bẩn, G05 = sạch",
                not runner.worktree_clean(repo) and st()["ok"], str(st()))
        (repo / "scripts" / "asa_autopilot" / "pandas.py").write_text("x = 2\n", encoding="utf-8")
        r = st()
        h.check("file MỚI chưa theo dõi trong scripts/asa_autopilot/ → bẩn, nêu tên file",
                not r["ok"] and "scripts/asa_autopilot/pandas.py" in r["dirty"], str(r))
        (repo / "scripts" / "asa_autopilot" / "pandas.py").unlink()
        (repo / "config" / "asa_autopilot.json").write_text('{"a": 1}\n', encoding="utf-8")
        r = st()
        h.check("sửa config/*autopilot*.json → bẩn", not r["ok"] and r["dirty"] == ["config/asa_autopilot.json"],
                str(r))
        git("checkout", "--", "config/asa_autopilot.json")
        h.check("thư mục không phải repo git → coi như bẩn (fail-closed)",
                not config.write_path_state("ZZ", repo=tmp / "khong_phai_repo")["ok"])
        h.check("run.write_path_state = config.write_path_state (G05 của run.py không còn tập CODE_PREFIXES cũ)",
                not hasattr(RUN, "is_code_path") and not hasattr(RUN, "CODE_PREFIXES")
                and RUN._worktree_ok() is False)


def _test_v3_contract(h: Harness) -> None:
    """SPEC v3 (gói A2) — hợp đồng model: loại ADVANTAGE, luật / sự kiện / động từ mới, mã test, trường Action /
    EntityState mới; guard mới nằm ở enum riêng (guards.GUARDS vẫn đủ đúng GuardId)."""
    from asa_autopilot import model as M
    from autopilot_core import structops as SO, testing as TS
    CT = M.CampaignType
    h.check("v3 model: CampaignType có ADVANTAGE; nhãn hiển thị GENERIC = 'Category'; mọi loại có nhãn",
            CT.ADVANTAGE.value == "ADVANTAGE" and M.CTYPE_LABEL["GENERIC"] == "Category"
            and set(M.CTYPE_LABEL) == {c.value for c in CT})
    h.check("v3 model: tập loại khai = BRAND|COMPETITOR|CATEGORY|ADVANTAGE|DISCOVERY; CATEGORY → GENERIC; UNKNOWN không "
            "khai được; tên khai ngược GENERIC → CATEGORY",
            set(M.DECLARED_CTYPE) == {"BRAND", "COMPETITOR", "CATEGORY", "ADVANTAGE", "DISCOVERY"}
            and M.DECLARED_CTYPE["CATEGORY"] == CT.GENERIC and "UNKNOWN" not in M.DECLARED_CTYPE
            and M.CTYPE_DECLARED_NAME["GENERIC"] == "CATEGORY")
    # bản gộp 14/11/2026: thêm `control` (control.campaign_types theo id) và `structure` (suy cấu trúc snapshot) — thứ tự
    # ưu tiên khai báo → người sửa theo id → máy tạo → tên → cấu trúc → không
    h.check("v3 model: nguồn loại camp declared / control / created / name / structure / none",
            [s.value for s in M.CtypeSource] == ["declared", "control", "created", "name", "structure", "none"])
    R = M.RuleId
    new = {R.S10_SPLIT, R.S11_CROSS_NEG, R.S12_DEDUPE, R.T_OPEN, R.T_BRAKE, R.T_EXTEND, R.T_MERGE, R.T_CLOSE}
    h.check("v3 model: STRUCTURE_RULES gồm S10–S12 + mọi T_*; R5_BUDGET_DOWN là luật số (ngoài STRUCTURE_RULES)",
            new <= M.STRUCTURE_RULES and M.TEST_RULES <= M.STRUCTURE_RULES
            and R.R5_BUDGET_DOWN not in M.STRUCTURE_RULES and R.S5_NEW_CAMPAIGN in M.STRUCTURE_RULES)
    h.check("v3 model: LedgerEvent có STRUCT_CREATED + đúng bộ sự kiện test của lõi (testing.RECORDS)",
            M.STRUCT_EVENT.value == SO.STRUCT_EVENT
            and {e.value for e in M.TEST_EVENTS} == set(TS.RECORDS)
            and all(ev in {e.value for e in M.LedgerEvent} for ev in TS.RECORDS))
    h.check("v3 model: động từ TEST (không mã) + HOAN (cần mã); VERB_NEEDS_TOKEN đủ mọi động từ",
            M.ApprovalVerb.TEST.value == "TEST" and M.VERB_NEEDS_TOKEN[M.ApprovalVerb.TEST] is False
            and M.VERB_NEEDS_TOKEN[M.ApprovalVerb.HOAN] is True and set(M.VERB_NEEDS_TOKEN) == set(M.ApprovalVerb))
    tid = TS.make_test_id(M.ACTION_PREFIX, CODE, date(2026, 11, 11), 9001)
    h.check("v3 model: TEST_SEQ_MIN = lõi; mã test không phải action id thường; action id thường / sai dạng",
            M.TEST_SEQ_MIN == TS.TEST_SEQ_MIN == 9000 and tid == "AS-ZZ-20261111-9001"
            and TS.is_test_id(tid) and not M.regular_action_seq_ok(tid)
            and M.regular_action_seq_ok("AS-ZZ-20261111-01") and M.regular_action_seq_ok("AS-ZZ-20261111-8999")
            and not M.regular_action_seq_ok("AS-ZZ-20261111-9000") and not M.regular_action_seq_ok("rác"))
    a = M.Action(action_id="AS-ZZ-20261111-01", product=CODE, rule_id=R.T_OPEN,
                 entity=M.EntityRef(M.EntityKind.CAMPAIGN, "NEW:camp"), field=M.Field.EXISTENCE, op=M.Op.CREATE,
                 before=None, after={"name": "x"}, direction=M.Direction.NONE, cell="M1|GENERIC", purpose="test",
                 test_id=tid, intent_key="0123456789", placeholder="NEW:camp")
    j = a.to_json()
    old = M.Action(action_id="AS-ZZ-20261111-02", product=CODE, rule_id=R.R5_SCALE,
                   entity=M.EntityRef(M.EntityKind.CAMPAIGN, "1"), field=M.Field.DAILY_BUDGET, op=M.Op.SET,
                   before=10.0, after=11.0, direction=M.Direction.UP, cell="M1|GENERIC")
    h.check("v3 model: Action mang purpose / test_id / intent_key / placeholder (to_json); lệnh cũ mặc định None",
            (j["purpose"], j["test_id"], j["intent_key"], j["placeholder"], j["rule_id"])
            == ("test", tid, "0123456789", "NEW:camp", "T_OPEN")
            and (old.purpose, old.test_id, old.intent_key, old.placeholder) == (None, None, None, None))
    es = M.EntityState(ref=M.EntityRef(M.EntityKind.CAMPAIGN, "1"), end_time="2026-12-02T00:00:00Z")
    h.check("v3 model: EntityState mặc định ctype_source none, type_override None; value(END_TIME) = endTime",
            es.ctype_source == "none" and es.type_override is None and not es.mixed and es.purpose is None
            and es.value(M.Field.END_TIME) == "2026-12-02T00:00:00Z" and M.Field.END_TIME not in M.MONEY_FIELDS)
    from asa_autopilot import guards as G
    # đổi theo SPEC v3 §A.6.3 (gói A3 nối G32 / G33 vào guards.GUARDS — bàn giao A3 → Z)
    h.check("v3 model: G32_STRUCT / G33_TEST ở enum riêng — guards.GUARDS = GuardId + GuardIdV3 (sau A3)",
            not ({g.value for g in M.GuardIdV3} & {g.value for g in M.GuardId})
            and [g.value for g in M.GuardIdV3] == ["G32_STRUCT", "G33_TEST"]
            and list(G.GUARDS) == list(M.GuardId) + list(M.GuardIdV3))
    f = M.Facts(product=CODE, as_of=date(2026, 11, 11), org_id="1", adam_id="2", currency="USD", entities={},
                daily=None, searchterms=None, sov=None, changes=None, perf=None, user_ads=None, sibling_kw=None)
    h.check("v3 model: Facts có campaign_ctype / ctype_source / created (mặc định rỗng)",
            f.campaign_ctype == {} and f.ctype_source == {} and f.created == {})


def _test_v3_testing_skeleton(h: Harness) -> None:
    """Khung testing_asa (gói A2): giao diện cố định cho A3; phần đọc sổ thật (test mở, thực thể đóng băng)."""
    from asa_autopilot import model as M, testing_asa as TA
    from autopilot_core import commands as C
    t0 = _t("2026-11-11T03:00:00")
    for fn in (TA.plan, TA.watch):
        h.check(f"testing_asa khung: {fn.__name__}() → [] (không mở test nào)",
                fn(facts=None, alloc=None, bundle=None, ctx=None, lines=[], now=t0) == [])
    h.check("testing_asa khung: stop_all() → []", TA.stop_all([], now=t0) == [])
    cmd = C.parse_commands('TEST ZZ ASA M1 "AI" kw: "ai chat"', known_codes={CODE})
    res = TA.handle_command(cmd[0] if cmd else None, "ZzLead", product=CODE, lines=[], now=t0)
    h.check("testing_asa khung: handle_command(TEST) → ok False, nói rõ chưa ghi gì (tiếng Việt)",
            bool(cmd) and res["verb"] == "TEST" and res["ok"] is False and "chưa ghi gì" in res["detail"], str(res))
    ref = M.EntityRef(M.EntityKind.CAMPAIGN, "NEW:camp")

    def act(rule, **kw):
        return M.Action(action_id="AS-ZZ-20261111-03", product=CODE, rule_id=rule, entity=ref, field=M.Field.STATUS,
                        op=M.Op.SET, before="PAUSED", after="ENABLED", direction=M.Direction.UP, cell="M1|GENERIC",
                        **kw)
    g_test = TA.fund_check(act(M.RuleId.T_OPEN), None)
    g_tid = TA.fund_check(act(M.RuleId.S5_NEW_CAMPAIGN, test_id="AS-ZZ-20261111-9001"), None)
    g_ev = TA.fund_check(act(M.RuleId.S5_NEW_CAMPAIGN, evidence={"test_id": "AS-ZZ-20261111-9001"}), None)
    g_other = TA.fund_check(act(M.RuleId.R5_SCALE), None)
    h.check("testing_asa khung: fund_check — lệnh test (T_*, test_id, evidence.test_id) → BLOCK G33_TEST; lệnh khác → PASS",
            all(g.gid == M.GuardIdV3.G33_TEST and g.outcome == M.GuardOutcome.BLOCK for g in (g_test, g_tid, g_ev))
            and g_other.outcome == M.GuardOutcome.PASS and g_other.gid == M.GuardIdV3.G33_TEST)
    tid, tid2 = "AS-ZZ-20261111-9001", "AS-ZZ-20261111-9002"
    sc = fakes.struct_created(campaign_id="800001", ad_group_ids=("800002",), keyword_ids=("800003",), purpose="test",
                              test_id=tid, end_date="2026-12-02", key_content=("ai",))
    orphan = fakes.struct_created(campaign_id="800101", purpose="test", test_id=tid2, end_date="2026-12-02",
                                  action_id="AS-ZZ-20261111-04")
    tmpl = fakes.struct_created(campaign_id="800201", ctype="BRAND", action_id="AS-ZZ-20261111-05")
    life = [{"event": ev, "product": CODE, "test_id": tid} for ev in
            ("TEST_REQUEST", "TEST_PLAN", "TEST_CONFIRM", "TEST_OPEN")]
    lines = life + [{"event": "STRUCT_CREATED", "product": CODE, **sc},
                    {"event": "STRUCT_CREATED", "product": CODE, **orphan},
                    {"event": "STRUCT_CREATED", "product": CODE, **tmpl},
                    {"event": "TEST_CHECK", "product": CODE, "test_id": tid, "interim": "KEEP"}]
    h.check("testing_asa: open_tests đọc sổ (RUNNING); bản ghi test không có dòng TEST_* có trạng thái rỗng → không mở",
            TA.open_tests(lines, now=t0) == {tid: "RUNNING"}, str(TA.open_tests(lines, now=t0)))
    h.check("testing_asa: frozen_entities = camp + ad group + keyword của test đang chạy; camp khuôn / bản ghi mồ côi "
            "không đóng băng", TA.frozen_entities(lines, now=t0) == {"800001", "800002", "800003"},
            str(TA.frozen_entities(lines, now=t0)))
    closed = lines + [{"event": "TEST_CLOSE", "product": CODE, "test_id": tid, "reason": "LOSE"}]
    h.check("testing_asa: test đã đóng → không còn thực thể đóng băng, không còn test mở",
            TA.frozen_entities(closed, now=t0) == set() and TA.open_tests(closed, now=t0) == {})


def _test_v3_fake_client(h: Harness) -> None:
    """Client ASA giả (gói A2): trạng thái negative, pricingModel v1, tìm theo tên, trùng tên, quá giờ sau khi Apple đã
    tạo, keyword trùng HTTP 200, endTime + nền tảng tự dừng đúng hạn, KHÔNG BAO GIỜ xoá."""
    import asa_update as W
    from asa_autopilot import fake_client as FC, model as M
    K = M.EntityKind
    camp = M.EntityRef(K.CAMPAIGN, "1")
    ag = M.EntityRef(K.ADGROUP, "1", "11")
    base = {camp.key(): FC.entity(K.CAMPAIGN, "1", name="M1_ZZ_Category", status="ENABLED", daily_budget=10.0,
                                  adam_id=fakes.FAKE_ADAM, currency="USD"),
            ag.key(): FC.entity(K.ADGROUP, "1", "11", name="Exact", status="ENABLED", default_bid=1.0)}
    c = FC.FakeAsaClient(base)
    nid, _ = c.create(K.NEGATIVE, camp, {"text": "xx pdf", "matchType": "EXACT"})
    nref = M.EntityRef(K.NEGATIVE, "1", None, nid)
    c.set_field(nref, M.Field.STATUS, "PAUSED")
    h.check("client giả: negative cấp camp tạo được rồi TẠM DỪNG được (F3) — đọc lại PAUSED",
            c.get(nref).status == "PAUSED" and c.sends == 2)
    v1 = FC.FakeAsaClient(base, api_version="v1")
    try:
        v1.create(K.ADGROUP, camp, {"name": "ag_v1", "pricingModel": "CPC", "defaultBidAmount": 1.0})
        rej = False
    except W.ApiError as e:
        rej = e.status == 400 and "pricingModel" in e.body
    ok_id, _ = v1.create(K.ADGROUP, camp, {"name": "ag_v1", "pricingModel": "CPT", "defaultBidAmount": 1.0})
    v5_id, _ = FC.FakeAsaClient(base).create(K.ADGROUP, camp, {"name": "ag_v5", "pricingModel": "CPC",
                                                               "defaultBidAmount": 1.0})
    h.check("client giả: v1 từ chối pricingModel CPC (400, không tạo), nhận CPT; v5 vẫn nhận CPC (F2)",
            rej and v1.sends == 1 and v1.created_payloads[M.EntityRef(K.ADGROUP, "1", ok_id).key()]["pricingModel"]
            == "CPT" and bool(v5_id))
    name = "M1_ZZ_CATEGORY_ap1a2b3c4d"
    payload = {"name": name, "adamId": fakes.FAKE_ADAM, "countriesOrRegions": ["M1"], "dailyBudgetAmount": 5.0,
               "status": "PAUSED", "endTime": "2026-12-02T00:00:00Z"}
    t = FC.FakeAsaClient(base, timeout_after_send=1)
    try:
        t.create(K.CAMPAIGN, None, dict(payload))
        timed = False
    except W.TransportTimeout:
        timed = True
    found = t.find_campaigns(name)
    h.check("client giả: quá giờ SAU khi Apple đã tạo → tìm theo tên thấy đúng một camp (writer → ALREADY_APPLIED)",
            timed and len(found) == 1 and found[0].end_time == "2026-12-02T00:00:00Z" and t.find_campaigns("khác") == [])
    d = FC.FakeAsaClient(base, reject_duplicate_names=True)
    d.create(K.CAMPAIGN, None, dict(payload))
    try:
        d.create(K.CAMPAIGN, None, dict(payload))
        dup = False
    except W.ApiError as e:
        dup = e.status == 400 and "DUPLICATE_NAME" in e.body
    h.check("client giả: trùng tên camp → Apple từ chối 400, vẫn đúng một camp",
            dup and len(d.find_campaigns(name)) == 1 and d.sends == 1)
    ff = FC.FakeAsaClient(base, find_fail=True)
    h.raises("client giả: đọc tìm theo tên lỗi → ApiError (đọc lỗi = UNKNOWN ở writer)", W.ApiError,
             ff.find_campaigns, name)
    k = FC.FakeAsaClient(base, dup_keyword_http200=True)
    k.create(K.KEYWORD, ag, {"text": "Learn XX", "matchType": "EXACT", "bidAmount": 1.0})
    try:
        k.create(K.KEYWORD, ag, {"text": "learn xx", "matchType": "EXACT", "bidAmount": 1.1})
        dk = None
    except W.ApiError as e:
        dk = e
    kws = k.find_keywords(K.KEYWORD, ag, "learn xx", "EXACT")
    other_mt, _ = k.create(K.KEYWORD, ag, {"text": "learn xx", "matchType": "BROAD", "bidAmount": 1.0})
    perr = getattr(W, "PayloadError", None)
    h.check("client giả: keyword trùng chữ + matchType → 'HTTP 200 kèm lỗi' (PayloadError / ApiError không mã HTTP, "
            "DUPLICATE_KEYWORD), Apple không tạo; find_keywords thấy đúng một bản; khác matchType vẫn tạo",
            dk is not None and dk.status is None and "DUPLICATE_KEYWORD" in dk.body and not dk.definitive
            and (perr is None or isinstance(dk, perr))
            and len(kws) == 1 and kws[0].bid == 1.0 and k.dup_rejects == 1 and bool(other_mt))
    k.create(K.NEGATIVE, camp, {"text": "xx pdf", "matchType": "EXACT"})
    try:
        k.create(K.NEGATIVE, camp, {"text": "XX PDF", "matchType": "EXACT"})
        dn = False
    except W.ApiError as e2:
        dn = e2.status is None
    h.check("client giả: negative cấp camp trùng → 'HTTP 200 kèm lỗi'; find_keywords(NEGATIVE, camp) chỉ thấy negative "
            "cấp camp; find_campaigns() không tên → mọi camp",
            dn and len(k.find_keywords(K.NEGATIVE, camp, "xx pdf", "EXACT")) == 1
            and k.find_keywords(K.NEGATIVE, ag, "xx pdf", "EXACT") == [] and len(k.find_campaigns()) == 1)
    x = FC.FakeAsaClient(base)
    sends0 = x.sends
    deny = 0
    for label, fn in (("delete()", lambda: x.delete(camp)), ("remove()", lambda: x.remove(camp)),
                      ("bulk_delete()", lambda: x.bulk_delete([camp])),
                      ("SET trạng thái xoá", lambda: x.set_field(camp, M.Field.STATUS, "DELE" + "TED")),
                      ("tạo có khoá xoá lồng sâu", lambda: x.create(K.KEYWORD, ag, {"text": "a", "matchType": "EXACT",
                                                                                    "x": [{"dele" + "ted": True}]}))):
        try:
            fn()
        except FC.DeleteReachedClient:
            deny += 1
    h.check("client giả: mọi đường xoá (delete / remove / bulk_delete / trạng thái xoá / khoá xoá) → DeleteReachedClient, "
            "không áp gì", deny == 5 and x.delete_attempts == 5 and x.sends == sends0
            and x.get(camp).status == "ENABLED")
    e = FC.FakeAsaClient(base)
    cid, _ = e.create(K.CAMPAIGN, None, dict(payload, name="M1_ZZ_CATEGORY_ap5a6b7c8d"))
    cref = M.EntityRef(K.CAMPAIGN, cid)
    e.set_field(cref, M.Field.STATUS, "ENABLED")
    before = e.serving(cref)
    e.advance(_t("2026-12-01T23:59:00"))
    still = e.serving(cref)
    stopped = e.advance(_t("2026-12-02T00:00:00"))
    h.check("client giả: camp có endTime — nền tảng tự dừng đúng hạn (NOT_RUNNING, CAMPAIGN_END_DATE_REACHED), kể cả "
            "khi máy không ghi gì", before and still and stopped == [cref.key()] and not e.serving(cref)
            and e.serving_reasons[cref.key()] == [FC.END_REASON] and e.get(cref).status == "ENABLED")
    g = FC.FakeAsaClient(base)
    gid, _ = g.create(K.CAMPAIGN, None, dict(payload, name="M1_ZZ_CATEGORY_ap9a9b9c9d"))
    gref = M.EntityRef(K.CAMPAIGN, gid)
    g.set_field(gref, M.Field.STATUS, "ENABLED")
    g.set_field(gref, M.Field.END_TIME, "2026-12-09T00:00:00Z")
    g.advance(_t("2026-12-02T00:00:00"))
    h.check("client giả: gia hạn endTime (Field.END_TIME) → qua hạn cũ vẫn phục vụ",
            g.serving(gref) and g.get(gref).end_time == "2026-12-09T00:00:00Z")


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("core")
    tmp = Path(tmp)
    _test_v3_contract(h)
    _test_v3_testing_skeleton(h)
    _test_v3_fake_client(h)
    _test_ledger_chain(h, tmp)
    _test_derive(h, tmp)
    _test_permit(h)
    _test_tokens(h)
    _test_parse(h)
    _test_sender(h)
    _test_activation(h, tmp)
    _test_kill_clock_runner(h, tmp)
    _test_worktree(h, tmp)
    return h.result()
