"""Selftest nhóm activation_request — đường THẬT cấp thư đề nghị KICHHOAT (sản phẩm giả ZZ, offline, hộp thư giả).

Trước đây approvals.build_activation_emails chỉ được gọi từ selftest và không code nào ghi dòng NOTIFIED mang
detail.activation_request → mọi thư KICHHOAT thật kết thúc ở NO_ACTIVATION_REQUEST, không sản phẩm nào lên ACTIVE.

K1  D5 (14/11/2026): KHÔNG cần khai khối `activation` — máy giữ khoá TỰ gửi thư 1/2 + 2/2 khi mã khoá lệch / chưa
    kích hoạt (như ASA); preflight không còn đòi chép mã vào control; worktree có file đường ghi sửa dở → không gửi
    (nêu tên file).
K2  khai đúng 4 mã → thư 1/2 (thay đổi đọc được: mã băm 12 ký tự, người duyệt hiệu lực, KHÔNG mã, không email) + thư
    2/2 (mã) tới người T3 HIỆU LỰC (gồm người duyệt toàn cục), Cc always_cc ở điểm gửi; dòng NOTIFIED ACTIVATION_DIFF +
    ACTIVATION_REQUEST (4 mã + nonce + hạn + ảnh chụp người, không email); mã khớp phạm vi KICHHOAT.
K3  một lần mỗi bộ mã: gọi lại / lượt POLL → không gửi lại khi mã còn hạn.
K4  KICHHOAT qua lượt POLL: người T2 → TIER_TOO_LOW; người duyệt toàn cục → CONTROL_ACTIVATE (4 mã + commit) → ACTIVE,
    không đề nghị nữa. D5 (14/11/2026): đổi always_cc (chỉ policy_sha — mã kiểm toán) → VẪN ACTIVE; đổi người duyệt
    toàn cục (super_approvers → approvers_sha — mã khoá) + khai lại → HASH_MISMATCH → thư mới ghi mã khoá ĐỔI/giữ
    nguyên + "thêm …".
K5  cấu hình đổi sau thư: mã cũ → NO_ACTIVATION_REQUEST (chưa có đề nghị mới) / TOKEN_INVALID (đã có) — không bao
    giờ kích hoạt bộ mã cũ; cùng lượt gửi đề nghị mới cho bộ mã mới, mã mới → ACTIVE.
K6  mã hết hạn: chưa đủ approval.renotify_days → không nhắc; đủ → thư mới (nonce mới), mã cũ không dùng được. Sản
    phẩm đang DỪNG: thư ghi "kích hoạt không gỡ dừng", KICHHOAT xong vẫn dừng.
K7  chặn: chạy thử / không hộp thư / hộp thư hỏng (lượt POLL không ném) / worktree bẩn / product_core hỏng / không có
    người T3 (cảnh báo P2, không ghi sổ) / thư 2/2 gửi lỗi (không ghi sổ, lượt sau gửi lại cả hai).
"""
from __future__ import annotations

import dataclasses
import json
import re
import sys
from datetime import timedelta
from pathlib import Path
from typing import Any, Callable, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
OWNER = f"owner@{fakes.FAKE_DOMAIN}"
BOSS = f"boss@{fakes.FAKE_DOMAIN}"
LEAD1 = f"lead1@{fakes.FAKE_DOMAIN}"
LEAD2 = f"lead2@{fakes.FAKE_DOMAIN}"
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
_TOKEN_IN = re.compile(rf"KICHHOAT {CODE} ([A-Z2-7]{{10}})")
_HEX64 = re.compile(r"\b[0-9a-f]{64}\b")


def _E():
    from uac_autopilot._selftests import selftest_e2e as E
    return E


def _R():
    from uac_autopilot import run as R
    return R


def _C():
    from uac_autopilot import config as C
    return C


def _approvers() -> dict[str, Any]:
    raw = fakes.sample_approvers()
    raw["approvers"]["ZzBoss"] = {"emails": [BOSS], "max_tier": "T3", "products": ["ALL"]}
    return raw


def _core(always_cc: tuple[str, ...] = ("ZzBoss", "ZzLead2")) -> dict[str, Any]:
    return fakes.sample_core_settings(super_approvers=("ZzBoss",), always_cc=always_cc)


def _declare(fr: fakes.FakeRoot, *, mode: str = "APPROVE",
             mutate: Optional[Callable[[dict], None]] = None) -> dict[str, str]:
    """Người đề nghị khai khối `activation` = 4 mã băm tính được + requested_by/at (KHÔNG ghi CONTROL_ACTIVATE)."""
    from uac_autopilot import config
    raw = fakes.sample_control(mode=mode)
    if mutate:
        mutate(raw)
    fr.write_control(raw)
    ctx = config.product_ctx(CODE)
    hs = config.computed_hashes(config.load_control(CODE, ctx), config.load_policy(CODE), config.load_approvers())
    raw["activation"].update(hs)
    raw["activation"].update(requested_by="ZzOwner", requested_at=_E().NOW.isoformat())
    fr.write_control(raw)
    return hs


def _text(msg: Any) -> str:
    return msg.get_body(preferencelist=("plain",)).get_content()


def _addrs(v: Any) -> set[str]:
    return {a.strip().lower() for a in str(v or "").split(",") if a.strip()}


def _act_lines(sess: Any, kind: str) -> list[dict[str, Any]]:
    return [x for x in sess.lines if x.get("event") == "NOTIFIED" and (x.get("detail") or {}).get("kind") == kind]


def _box(sess: Any) -> fakes.FakeMailbox:
    return fakes.FakeMailbox(always_cc=_R().always_cc_emails(sess))


def _token(box: fakes.FakeMailbox, k: int = -1) -> str:
    m = _TOKEN_IN.search(_text(box.sent[k]["msg"]))
    return m.group(1) if m else ""


# ----------------------------------------------------------------------------- K1 + K2 + K3
def _t_issue(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "issue0", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()):
        s0 = E._session(T.RunSlot.ADHOC, E.NOW)
        need, why = R.activation_readiness(s0)
        h.check("K1 D5: chưa khai khối activation → NOT_ACTIVATED, cần đề nghị, KHÔNG có lý do chặn",
                s0.activation.status is T.ActivationStatus.NOT_ACTIVATED and need and why == [],
                f"{s0.activation.status.value} {why}")
        pf = R.preflight(s0)
        h.check("K1 D5: preflight không còn đòi chép mã băm vào control; nói rõ máy tự gửi thư đề nghị",
                not any("Đề nghị KICHHOAT chưa gửi được" in p for p in pf)
                and any("tự gửi thư đề nghị KICHHOAT" in p for p in pf) and not any(_HEX64.search(p) for p in pf),
                str(pf)[:400])
        box0 = _box(s0)
        r0 = R.request_activation(s0, box0)
        t0 = _text(box0.sent[0]["msg"]) if box0.sent else ""
        h.check("K1 D5: máy giữ khoá TỰ gửi thư 1/2 + 2/2 khi chưa khai khối (không có dòng 'người đề nghị')",
                r0["sent"] and len(box0.sent) == 2 and len(_act_lines(s0, A.ACTIVATION_REQUEST_KIND)) == 1
                and "người đề nghị" not in t0 and "chỉ phần này đổi mới cần KICHHOAT" in t0, f"{r0} {t0[:300]}")
        h.check("K1 ghi chú báo cáo không đổ mã băm 64 ký tự vào thư ngày",
                not any(_HEX64.search(n) for n in s0.notes), str(s0.notes)[:300])
        sw = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(days=2), worktree=(False, E.COMMIT))
        sw.worktree_dirty = ["products/ZZ/product-info/ua-campaign-specs/google_uac_control.json",
                             "scripts/uac_autopilot/policy.py"]
        need_w, why_w = R.activation_readiness(sw)
        h.check("K1 D5: control / engine đang sửa dở → không đề nghị, nêu tên file đường ghi",
                need_w and any("google_uac_control.json" in w and "policy.py" in w for w in why_w), str(why_w))
    with fakes.fake_root(tmp / "issue", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        hs = _declare(fr)
        s1 = E._session(T.RunSlot.ADHOC, E.NOW)
        need1, why1 = R.activation_readiness(s1)
        h.check("K2 có khối activation (người đề nghị khai) → NOT_ACTIVATED, sẵn sàng đề nghị (không lý do chặn)",
                s1.activation.status is T.ActivationStatus.NOT_ACTIVATED and need1 and why1 == [] and s1.hashes == hs,
                f"{s1.activation.status.value} {why1}")
        box = _box(s1)
        r1 = R.request_activation(s1, box)
        h.check("K2 gửi đúng 2 thư: 1/2 thay đổi, 2/2 mã", r1["sent"] and len(box.sent) == 2
                and box.sent[0]["msg"]["Subject"] == A.SUBJECT_ACTIVATION_DIFF.format(code=CODE)
                and box.sent[1]["msg"]["Subject"] == A.SUBJECT_ACTIVATION_CODE.format(code=CODE),
                str([s["msg"]["Subject"] for s in box.sent]))
        m1, m2 = box.sent[0]["msg"], box.sent[1]["msg"]
        t1, t2 = _text(m1), _text(m2)
        tok = _token(box)
        h.check("K2 To = người T3 HIỆU LỰC (chủ T3 của control + người duyệt toàn cục), không có người T1/T2",
                _addrs(m1["To"]) == {OWNER, BOSS} == _addrs(m2["To"]), f"{m1['To']} | {m2['To']}")
        h.check("K2 Cc always_cc ở điểm gửi (người đã ở To không Cc lại)",
                _addrs(m1["Cc"]) == {LEAD2} == _addrs(m2["Cc"]), f"{m1['Cc']} | {m2['Cc']}")
        h.check("K2 thư 1/2: KHÔNG có mã, có mã băm 12 ký tự + người duyệt hiệu lực + 'chưa kích hoạt lần nào'",
                tok and tok not in t1 and "KICHHOAT ZZ" not in t1 and hs["engine_sha"][:12] in t1
                and hs["approvers_sha"][:12] in t1 and "Bậc T3 (gồm người duyệt toàn cục): ZzBoss, ZzOwner" in t1
                and "Luôn nhận Cc: ZzBoss, ZzLead2" in t1 and "chưa kích hoạt lần nào" in t1
                and "người đề nghị ZzOwner" in t1, t1[:900])
        h.check("K2 thân thư 1/2 không chứa địa chỉ email", not _EMAIL_RE.search(t1), t1[:300])
        h.check("K2 thư 2/2 có dòng KICHHOAT <MÃ> <mã> + hạn", bool(tok) and f"KICHHOAT {CODE} {tok}" in t2
                and "hết hạn lúc" in t2, t2)
        diff_l, req_l = _act_lines(s1, A.ACTIVATION_DIFF_KIND), _act_lines(s1, A.ACTIVATION_REQUEST_KIND)
        req = (req_l[-1].get("detail") or {}).get("activation_request") if req_l else {}
        h.check("K2 sổ: một dòng ACTIVATION_DIFF + một dòng ACTIVATION_REQUEST (4 mã + nonce + hạn 24 giờ)",
                len(diff_l) == 1 and len(req_l) == 1 and req.get("hashes") == hs
                and re.fullmatch(r"[0-9a-f]{32}", str(req.get("nonce") or ""))
                and req.get("expires_at") == (E.NOW + timedelta(hours=24)).isoformat(timespec="seconds"),
                json.dumps(req)[:400])
        h.check("K2 dòng sổ không có email, không có mã; có ảnh chụp người (handle)",
                not _EMAIL_RE.search(json.dumps(diff_l + req_l)) and tok not in json.dumps(diff_l + req_l)
                and (req.get("people") or {}).get("T3") == ["ZzBoss", "ZzOwner"], json.dumps(req.get("people")))
        threads = A.thread_ids_from_lines(s1.lines)
        h.check("K2 luồng của cả hai thư vào danh sách luồng bot (trả lời KICHHOAT được nhận)",
                {box.sent[0]["threadId"], box.sent[1]["threadId"]} <= threads, str(threads))
        scope = A.product_scope(T.ApprovalVerb.KICHHOAT, CODE, expires_at=req.get("expires_at"),
                                hashes=req.get("hashes"), nonce=req.get("nonce"))
        h.check("K2 mã trong thư khớp phạm vi KICHHOAT ghi trên sổ (HMAC khoá approval)",
                A.verify_token(tok, scope, fakes.FAKE_SECRET_KEYS["approval"]))
        h.check("K2 _activation_request(current=…) trả đúng đề nghị; mã KHOÁ khác → None",
                R._activation_request(s1.lines, current=hs) == req
                and R._activation_request(s1.lines, current={**hs, "control_sha": "0" * 64}) is None
                and R._activation_request(s1.lines, current={**hs, "approvers_sha": "0" * 64}) is None
                and R._activation_request(s1.lines) == req)
        h.check("K2 D5: chỉ engine / policy khác → VẪN đúng đề nghị (mã kiểm toán không thuộc khoá)",
                R._activation_request(s1.lines, current={**hs, "engine_sha": "0" * 64, "policy_sha": "1" * 64}) == req)
        h.check("K2 D5: phạm vi mã KICHHOAT chỉ gồm mã khoá (control_sha, approvers_sha)",
                set(scope["hashes"]) == {"control_sha", "approvers_sha"}, str(scope.get("hashes")))
        h.check("K2 máy KHÔNG tự kích hoạt (không CONTROL_ACTIVATE, vẫn NOT_ACTIVATED)",
                not any(x.get("event") == "CONTROL_ACTIVATE" for x in s1.lines)
                and s1.activation.status is T.ActivationStatus.NOT_ACTIVATED)

        r2 = R.request_activation(s1, box)
        s2 = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(hours=2))
        r3 = R.request_activation(s2, box)
        h.check("K3 gọi lại (cùng phiên / phiên mới, mã còn hạn) → không gửi lại", not r2["sent"] and not r3["sent"]
                and len(box.sent) == 2 and "còn hạn" in r3["why"], f"{r2} {r3}")
        sp = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=3))
        out = R.cycle(sp, mailbox=box)
        h.check("K3 lượt POLL qua cycle: có bước đề nghị, không gửi lại",
                "activation_request" in out and not out["activation_request"]["sent"] and len(box.sent) == 2,
                str(out.get("activation_request")))


# ----------------------------------------------------------------------------- K4 KICHHOAT + đổi người
def _t_activate(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "act", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        hs = _declare(fr)
        s1 = E._session(T.RunSlot.ADHOC, E.NOW)
        box = _box(s1)
        R.request_activation(s1, box)
        tok, thread = _token(box), box.sent[1]["threadId"]
        box.add_reply(from_addr=LEAD2, text=f"KICHHOAT {CODE} {tok}", thread_id=thread,
                      received_at=E.NOW + timedelta(minutes=5))
        sp = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30))
        R.cycle(sp, mailbox=box)
        h.check("K4 KICHHOAT của người T2 (đúng luồng, đúng mã) → TIER_TOO_LOW, không kích hoạt",
                not any(x.get("event") == "CONTROL_ACTIVATE" for x in sp.lines)
                and any((x.get("detail") or {}).get("code") == "TIER_TOO_LOW" for x in sp.lines)
                and sp.activation.status is T.ActivationStatus.NOT_ACTIVATED)
        box.add_reply(from_addr=BOSS, text=f"KICHHOAT {CODE} {tok}", thread_id=thread,
                      received_at=E.NOW + timedelta(minutes=40))
        sp2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=60))
        out = R.cycle(sp2, mailbox=box)
        act = [x for x in sp2.lines if x.get("event") == "CONTROL_ACTIVATE"]
        h.check("K4 KICHHOAT của người duyệt toàn cục → CONTROL_ACTIVATE mang 4 mã + commit runner",
                len(act) == 1 and all(act[0].get(k) == v for k, v in hs.items())
                and (act[0].get("detail") or {}).get("commit") == E.COMMIT
                and (act[0].get("approval") or {}).get("by") == "ZzBoss", json.dumps(act)[:400])
        h.check("K4 sau KICHHOAT: ACTIVE, chế độ APPROVE, không đề nghị nữa (bước đề nghị sau đọc thư)",
                sp2.activation.status is T.ActivationStatus.ACTIVE and sp2.mode is T.Mode.APPROVE
                and not (out.get("activation_request") or {}).get("needed")
                and len([s for s in box.sent if "KICH" in str(s["msg"]["Subject"]) or "mã kích hoạt"
                         in str(s["msg"]["Subject"])]) == 2,
                f"{sp2.activation.status.value} {sp2.mode.value} {out.get('activation_request')}")
        box.add_reply(from_addr=OWNER, text=f"KICHHOAT {CODE} {tok}", thread_id=thread,
                      received_at=E.NOW + timedelta(minutes=70))
        sp3 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=90))
        R.cycle(sp3, mailbox=box)
        h.check("K4 dùng lại mã đã dùng → TOKEN_REUSED, không thêm CONTROL_ACTIVATE",
                len([x for x in sp3.lines if x.get("event") == "CONTROL_ACTIVATE"]) == 1
                and any((x.get("detail") or {}).get("code") == "TOKEN_REUSED" for x in sp3.lines))

        # D5: đổi always_cc (chỉ policy_sha — mã kiểm toán) → VẪN ACTIVE, không cần đề nghị
        fr.write_core_settings(_core(("ZzBoss", "ZzLead2", "ZzLead1")))
        s4 = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(days=1))
        need4, why4 = R.activation_readiness(s4)
        h.check("K4 D5: đổi always_cc → VẪN ACTIVE (policy_sha chỉ là mã kiểm toán), không cần đề nghị",
                s4.activation.status is T.ActivationStatus.ACTIVE and not need4
                and s4.hashes["policy_sha"] != hs["policy_sha"], f"{s4.activation.status.value} {why4}")
        h.check("K4 D5: drift kiểm toán = policy_sha", set(_C().activation_drift(s4.activation)) == {"policy_sha"},
                str(_C().activation_drift(s4.activation)))
        # đổi NGƯỜI DUYỆT toàn cục (thêm ZzOwner vào super_approvers) → approvers_sha (mã khoá) đổi → HASH_MISMATCH
        fr.write_core_settings(fakes.sample_core_settings(super_approvers=("ZzBoss", "ZzOwner"),
                                                          always_cc=("ZzBoss", "ZzLead2", "ZzLead1")))
        hs2 = _declare(fr)
        s5 = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(days=1))
        box2 = _box(s5)
        r5 = R.request_activation(s5, box2)
        t1 = _text(box2.sent[0]["msg"]) if box2.sent else ""
        h.check("K4 đổi super_approvers → HASH_MISMATCH (approvers_sha) → thư mới",
                r5["sent"] and len(box2.sent) == 2 and s5.activation.status is T.ActivationStatus.HASH_MISMATCH
                and s5.activation.mismatched == ["approvers_sha"], f"{r5} {s5.activation.mismatched}")
        h.check("K4 thư 1/2: mã khoá người duyệt ĐỔI, control giữ nguyên; policy ở phần thông tin; lần trước bởi ZzBoss",
                f"{hs['approvers_sha'][:12]} → {hs2['approvers_sha'][:12]} (ĐỔI)" in t1
                and f"giữ nguyên {hs2['control_sha'][:12]}" in t1 and "Mã kiểm toán" in t1
                and f"{hs['policy_sha'][:12]} → {hs2['policy_sha'][:12]} (ĐỔI)" in t1
                and t1.index("Mã KHOÁ") < t1.index("Mã kiểm toán") and "bởi ZzBoss" in t1, t1[:1200])
        h.check("K4 thư 1/2: thay đổi người = 'Người duyệt toàn cục: thêm ZzOwner' + 'Luôn nhận Cc: thêm ZzLead1'",
                "Người duyệt toàn cục: thêm ZzOwner" in t1 and "Luôn nhận Cc: thêm ZzLead1" in t1, t1[:1400])
        h.check("K4 thư mới Cc người always_cc mới", bool(box2.sent) and LEAD1 in _addrs(box2.sent[0]["msg"]["Cc"]),
                str(box2.sent[0]["msg"]["Cc"]) if box2.sent else "không có thư")


# ----------------------------------------------------------------------------- K5 đổi cấu hình sau thư
def _t_stale(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "stale", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        hs1 = _declare(fr)
        s1 = E._session(T.RunSlot.ADHOC, E.NOW)
        box = _box(s1)
        R.request_activation(s1, box)
        tok1, th1 = _token(box), box.sent[1]["threadId"]

        def bump(raw: dict) -> None:
            raw["season_events"] = list(raw.get("season_events") or []) + ["Kỳ thi giả mới"]
        hs2 = _declare(fr, mutate=bump)
        h.check("K5 sửa control → control_sha đổi", hs2["control_sha"] != hs1["control_sha"])
        # thư KICHHOAT mang mã CŨ tới trước khi runner gửi đề nghị mới: lượt POLL đọc thư TRƯỚC rồi mới đề nghị
        box.add_reply(from_addr=OWNER, text=f"KICHHOAT {CODE} {tok1}", thread_id=th1,
                      received_at=E.NOW + timedelta(hours=1, minutes=10))
        sp = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=1, minutes=30))
        out = R.cycle(sp, mailbox=box)
        h.check("K5 mã của bộ mã CŨ (còn hạn) → NO_ACTIVATION_REQUEST, không kích hoạt bộ mã cũ",
                not any(x.get("event") == "CONTROL_ACTIVATE" for x in sp.lines)
                and any((x.get("detail") or {}).get("code") == "NO_ACTIVATION_REQUEST" for x in sp.lines)
                and sp.activation.status is T.ActivationStatus.NOT_ACTIVATED,
                f"{sp.activation.status.value} " + str([(x.get('event'), (x.get('detail') or {}).get('code'),
                                                         x.get('note')) for x in sp.lines[-4:]])[:600])
        h.check("K5 cùng lượt: đề nghị MỚI cho bộ mã mới dù mã cũ còn hạn",
                (out.get("activation_request") or {}).get("sent") and len(box.sent) == 4
                and (R._activation_request(sp.lines) or {}).get("hashes") == hs2, str(out.get("activation_request")))
        tok2, th2 = _token(box), box.sent[3]["threadId"]
        box.add_reply(from_addr=OWNER, text=f"KICHHOAT {CODE} {tok1}", thread_id=th1,
                      received_at=E.NOW + timedelta(hours=1, minutes=35))
        sp1 = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=1, minutes=45))
        R.cycle(sp1, mailbox=box)
        h.check("K5 mã cũ sau khi đã có đề nghị mới → TOKEN_INVALID, không kích hoạt",
                not any(x.get("event") == "CONTROL_ACTIVATE" for x in sp1.lines)
                and any((x.get("detail") or {}).get("code") == "TOKEN_INVALID" for x in sp1.lines[len(sp.lines):]))
        box.add_reply(from_addr=OWNER, text=f"KICHHOAT {CODE} {tok2}", thread_id=th2,
                      received_at=E.NOW + timedelta(hours=1, minutes=50))
        sp2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=2))
        R.cycle(sp2, mailbox=box)
        h.check("K5 mã của bộ mã MỚI → ACTIVE với đúng bộ mã mới",
                sp2.activation.status is T.ActivationStatus.ACTIVE and sp2.ledger.activation
                and all(sp2.ledger.activation.get(k) == v for k, v in hs2.items()), sp2.activation.status.value)


# ----------------------------------------------------------------------------- K6 hết hạn + nhắc lại + đang dừng
def _t_expiry(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "exp", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        _declare(fr)
        s1 = E._session(T.RunSlot.ADHOC, E.NOW)
        h.check("K6 runner ghi được lệnh DỪNG tay", R.kill_cli(s1, "thử dừng", by="ZzOwner"))
        box = _box(s1)
        R.request_activation(s1, box)
        tok1, th1 = _token(box), box.sent[1]["threadId"]
        nonce1 = R._activation_request(s1.lines)["nonce"]
        h.check("K6 sản phẩm đang DỪNG → thư 1/2 ghi kích hoạt KHÔNG gỡ dừng",
                "KHÔNG gỡ dừng" in _text(box.sent[0]["msg"]), _text(box.sent[0]["msg"])[-300:])
        days = int(s1.policy.get("approval.renotify_days") or 0)
        s2 = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(hours=25))
        r2 = R.request_activation(s2, box)
        h.check(f"K6 mã hết hạn nhưng chưa đủ {days} ngày → không nhắc", days > 1 and not r2["sent"]
                and len(box.sent) == 2 and "renotify_days" in r2["why"], str(r2))
        s3 = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(days=days, hours=1))
        r3 = R.request_activation(s3, box)
        nonce3 = (R._activation_request(s3.lines, current=s3.hashes) or {}).get("nonce")
        h.check("K6 đủ renotify_days → thư nhắc (mã mới, nonce mới)", r3["sent"] and len(box.sent) == 4
                and nonce3 and nonce3 != nonce1 and _token(box) != tok1, str(r3))
        box.add_reply(from_addr=OWNER, text=f"KICHHOAT {CODE} {tok1}", thread_id=th1,
                      received_at=E.NOW + timedelta(days=days, hours=2))
        sp = E._session(T.RunSlot.POLL, E.NOW + timedelta(days=days, hours=2, minutes=30))
        R.cycle(sp, mailbox=box)
        h.check("K6 mã cũ (đã hết hạn, đã có thư nhắc) → không kích hoạt",
                not any(x.get("event") == "CONTROL_ACTIVATE" for x in sp.lines))
        box.add_reply(from_addr=OWNER, text=f"KICHHOAT {CODE} {_token(box)}", thread_id=box.sent[3]["threadId"],
                      received_at=E.NOW + timedelta(days=days, hours=3))
        sp2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(days=days, hours=3, minutes=30))
        R.cycle(sp2, mailbox=box)
        h.check("K6 mã thư nhắc → ACTIVE nhưng sản phẩm VẪN DỪNG (cần TIEPTUC)",
                sp2.activation.status is T.ActivationStatus.ACTIVE and sp2.kill.active and sp2.mode is T.Mode.OFF,
                f"{sp2.activation.status.value} kill={sp2.kill.active} {sp2.mode.value}")


# ----------------------------------------------------------------------------- K7 các đường chặn
class _FailSecond(fakes.FakeMailbox):
    def __init__(self, **kw: Any) -> None:
        super().__init__(**kw)
        self.calls = 0

    def send(self, msg: Any, *, thread_id: Optional[str] = None, private: bool = False) -> dict[str, Any]:
        self.calls += 1
        if self.calls == 2:
            raise T.MailboxError("Hộp thư bot (giả): gửi lỗi giữa chừng", origin="SystemExit")
        return super().send(msg, thread_id=thread_id, private=private)


def _t_blocked(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "blk", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        _declare(fr)
        sd = E._session(T.RunSlot.ADHOC, E.NOW, dry_run=True)
        bd = _box(sd)
        rd = R.request_activation(sd, bd)
        h.check("K7 chạy thử (dry_run) → cần đề nghị nhưng không gửi, không ghi", rd["needed"] and not rd["sent"]
                and not bd.sent, str(rd))
        sn = E._session(T.RunSlot.ADHOC, E.NOW)
        rn = R.request_activation(sn, None)
        h.check("K7 không có hộp thư bot → không gửi", rn["needed"] and not rn["sent"], str(rn))
        sw = E._session(T.RunSlot.ADHOC, E.NOW, worktree=(False, E.COMMIT))
        bw = _box(sw)
        rw = R.request_activation(sw, bw)
        h.check("K7 không đọc được git của worktree → không gửi (chưa biết file đường ghi có sửa dở không)",
                not rw["sent"] and not bw.sent and "worktree" in rw["why"], str(rw))
        sc = E._session(T.RunSlot.ADHOC, E.NOW)
        sc.control = dataclasses.replace(sc.control, core_reason="product_core.json thiếu (giả)")
        bc = _box(sc)
        rc = R.request_activation(sc, bc)
        h.check("K7 product_core hỏng → không gửi (kích hoạt xong vẫn chỉ SHADOW)",
                not rc["sent"] and not bc.sent and "product_core" in rc["why"], str(rc))
        st = E._session(T.RunSlot.ADHOC, E.NOW)
        st.control = dataclasses.replace(st.control, approver_tiers={"T1": ["ZzLead1"], "T2": ["ZzLead2"], "T3": []})
        bt = _box(st)
        rt = R.request_activation(st, bt)
        h.check("K7 không có người T3 nào → cảnh báo P2, không thư, không dòng sổ",
                not rt["sent"] and not bt.sent and not _act_lines(st, A.ACTIVATION_REQUEST_KIND)
                and any(a.get("code") == "ACTIVATION_REQUEST" and a.get("p") == "P2" for a in st.alerts), str(rt))
        sf = E._session(T.RunSlot.ADHOC, E.NOW)
        bf = _FailSecond(always_cc=R.always_cc_emails(sf))
        rf = R.request_activation(sf, bf)
        h.check("K7 thư 2/2 gửi lỗi → không ghi sổ, cảnh báo P2", not rf["sent"] and len(bf.sent) == 1
                and not _act_lines(sf, A.ACTIVATION_REQUEST_KIND) and not _act_lines(sf, A.ACTIVATION_DIFF_KIND)
                and any(a.get("code") == "ACTIVATION_REQUEST" for a in sf.alerts), str(rf))
        sg = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(minutes=5))
        bg = _box(sg)
        rg = R.request_activation(sg, bg)
        h.check("K7 lượt sau (hộp thư ổn) → gửi lại đủ hai thư + ghi sổ", rg["sent"] and len(bg.sent) == 2
                and len(_act_lines(sg, A.ACTIVATION_REQUEST_KIND)) == 1, str(rg))
    with fakes.fake_root(tmp / "down", control_mode="APPROVE", approvers=_approvers(), core_settings=_core()) as fr:
        _declare(fr)
        sp = E._session(T.RunSlot.POLL, E.NOW)
        down = fakes.FakeMailbox(fail="token hết hạn")
        try:
            out = R.cycle(sp, mailbox=down)
            ok = True
        except Exception as exc:  # noqa: BLE001
            out, ok = {"err": f"{type(exc).__name__}: {exc}"}, False
        h.check("K7 hộp thư bot hỏng: lượt POLL không ném, không đề nghị, không dòng đề nghị trên sổ",
                ok and not (out.get("activation_request") or {}).get("sent") and sp.mailbox_down
                and not _act_lines(sp, A.ACTIVATION_REQUEST_KIND), str(out)[:300])
        s_nr = E._session(T.RunSlot.ADHOC, E.NOW, is_runner=False)
        h.check("K7 máy không giữ khoá → UNVERIFIABLE, không cần/không thể đề nghị",
                R.activation_readiness(s_nr) == (False, []) and not R.request_activation(s_nr, _box(s_nr))["sent"])


# ----------------------------------------------------------------------------- hàm thuần
def _t_pure(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    old = {"T1": ["ZzLead1"], "T2": ["ZzLead2"], "T3": ["ZzOwner"], "super_approvers": [], "always_cc": []}
    new = {"T1": ["ZzLead1"], "T2": [], "T3": ["ZzBoss", "ZzOwner"], "super_approvers": ["ZzBoss"],
           "always_cc": ["ZzBoss"]}
    d = A.people_diff(old, new)
    h.check("people_diff: thêm/bớt theo từng bậc/vai; không đổi → []",
            "Bậc T2: bớt ZzLead2" in d and "Bậc T3 (gồm người duyệt toàn cục): thêm ZzBoss" in d
            and "Người duyệt toàn cục: thêm ZzBoss" in d and A.people_diff(new, new) == [], str(d))
    hs = {k: (c * 64) for k, c in zip(A.ACTIVATION_ALL_KEYS, "abcd")}
    h.check("D5: ACTIVATION_HASH_KEYS = mã khoá (control_sha, approvers_sha)",
            tuple(A.ACTIVATION_HASH_KEYS) == ("control_sha", "approvers_sha")
            and A.activation_hashes(hs) == {"control_sha": "a" * 64, "approvers_sha": "d" * 64})
    txt = A.activation_diff_text(CODE, computed=hs, previous={**hs, "engine_sha": "e" * 64, "commit": "f" * 40},
                                 people=new, previous_people=new, killed=False)
    h.check("activation_diff_text: chỉ engine ĐỔI (phần thông tin), khoá giữ nguyên, không đầy 64 ký tự",
            f"{'e' * 12} → {'c' * 12} (ĐỔI)" in txt and txt.count("giữ nguyên") == 3
            and txt.index("Mã KHOÁ") < txt.index("Mã kiểm toán") < txt.index(f"{'e' * 12} → {'c' * 12}")
            and "Thay đổi người so với lần kích hoạt trước: không đổi." in txt and not _HEX64.search(txt), txt)
    txt2 = A.activation_diff_text(CODE, computed=hs, previous={**hs, "approvers_sha": "9" * 64}, people=new,
                                  previous_people=new)
    h.check("activation_diff_text: mã người duyệt đổi mà danh sách không đổi → nêu quyền trong danh bạ của máy",
            "danh bạ người duyệt của máy" in txt2 and "runner" not in txt2, txt2)
    sc = A.product_scope(T.ApprovalVerb.KICHHOAT, CODE, expires_at="2026-11-07T00:00:00+00:00", hashes=hs, nonce="n" * 32)
    sc2 = A.product_scope(T.ApprovalVerb.KICHHOAT, CODE, expires_at="2026-11-07T00:00:00+00:00",
                          hashes={**hs, "engine_sha": "0" * 64, "policy_sha": "1" * 64}, nonce="n" * 32)
    key = fakes.FAKE_SECRET_KEYS["approval"]
    h.check("D5: mã KICHHOAT không đổi khi chỉ engine / policy đổi (phạm vi = mã khoá)",
            sc == sc2 and A.issue_token(sc, key) == A.issue_token(sc2, key))
    sc3 = A.product_scope(T.ApprovalVerb.KICHHOAT, CODE, expires_at="2026-11-07T00:00:00+00:00",
                          hashes={**hs, "control_sha": "0" * 64}, nonce="n" * 32)
    h.check("mã KICHHOAT đổi khi control đổi", A.issue_token(sc3, key) != A.issue_token(sc, key))
    txt3 = A.activation_diff_text(CODE, computed=hs, previous={**hs, "policy_sha": "9" * 64}, people=new,
                                  previous_people=None, killed=True)
    h.check("activation_diff_text: lần trước không có ảnh chụp người + đang dừng → nói rõ",
            "không có ảnh chụp người" in txt3 and "KHÔNG gỡ dừng" in txt3, txt3)


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("activation_request")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        for name, fn in (("hàm thuần", _t_pure), ("cấp đề nghị", _t_issue), ("KICHHOAT + đổi người", _t_activate),
                         ("cấu hình đổi sau thư", _t_stale), ("hết hạn + nhắc lại + đang dừng", _t_expiry),
                         ("các đường chặn", _t_blocked)):
            h.guarded(name, lambda fn=fn: fn(h, tmp))
    return h.result()
