"""Selftest nhóm auto_activation — máy GIỮ KHOÁ tự kích hoạt, không qua thư KICHHOAT (LuongTD 16/11/2026).

Quyền ghi thật = chìa ghi trên máy + khoá sản phẩm; rule chống chạy trùng nhiều máy giữ nguyên. Policy
`activation.auto_by_holder` (mẫu selftest để TẮT, file thật BẬT) bật đường này.

A1  cờ tắt (mặc định mẫu) → không tự kích hoạt, vẫn NOT_ACTIVATED (đường thư KICHHOAT nguyên vẹn).
A2  cờ bật + máy giữ khoá + WRITE_OK + worktree sạch → MỘT dòng CONTROL_ACTIVATE (actor system:holder-auto, đủ 4 mã,
    detail.via holder_auto) → ACTIVE, chế độ tính lại ngay; gọi lại → không ghi thêm.
A3  chặn: máy không giữ khoá · năng lực ghi khác WRITE_OK · sản phẩm đang DỪNG (không gỡ dừng) · worktree sửa dở
    (nêu tên file) · cờ sai kiểu → KHÔNG kích hoạt, KHÔNG dòng sổ.
A4  control đổi sau khi đã kích hoạt (HASH_MISMATCH) → tự kích hoạt lại cho bộ mã mới, detail.previous ghi mã trước.
A5  qua cycle (lượt POLL): tự kích hoạt TRƯỚC thư đề nghị → KHÔNG gửi thư KICHHOAT nào; không hộp thư vẫn kích hoạt được.
A6  đang DỪNG: tự kích hoạt không gỡ dừng — chế độ vẫn OFF.
A7  luật cấu hình: khối sản phẩm chỉ được TẮT (false_only); file mẫu hợp lệ.
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
NOW_KEYS = ("control_sha", "policy_sha", "engine_sha", "approvers_sha")


def _E():
    from uac_autopilot._selftests import selftest_e2e as E
    return E


def _R():
    from uac_autopilot import run as R
    return R


def _policy(on: Any = True) -> dict[str, Any]:
    p = copy.deepcopy(fakes.SAMPLE_POLICY)
    p["_default"]["activation"] = {"auto_by_holder": on}
    return p


def _activates(sess: Any) -> list[dict[str, Any]]:
    return [x for x in sess.lines if x.get("event") == "CONTROL_ACTIVATE"]


def _ready(sess: Any) -> Any:
    """Phiên giả như CLI: máy giữ khoá đã mở chìa ghi (WRITE_OK)."""
    from uac_autopilot import executor
    sess.write_capability = executor.WRITE_OK
    return sess


def _t_basic(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "off", control_mode="APPROVE"):
        s = _ready(E._session(T.RunSlot.ADHOC, E.NOW))
        r = R.auto_activate(s)
        h.check("A1 cờ tắt (mẫu) → không tự kích hoạt, NOT_ACTIVATED, không dòng sổ",
                not r["enabled"] and not r["done"] and not _activates(s)
                and s.activation.status is T.ActivationStatus.NOT_ACTIVATED, str(r))
    with fakes.fake_root(tmp / "on", control_mode="APPROVE", policy=_policy(True)):
        s = _ready(E._session(T.RunSlot.ADHOC, E.NOW))
        hs = dict(s.hashes)
        h.check("A2 trước: NOT_ACTIVATED, chế độ SHADOW", s.activation.status is T.ActivationStatus.NOT_ACTIVATED
                and s.mode is T.Mode.SHADOW, f"{s.activation.status.value} {s.mode.value}")
        r = R.auto_activate(s)
        acts = _activates(s)
        a = acts[-1] if acts else {}
        d = a.get("detail") or {}
        h.check("A2 cờ bật + giữ khoá + WRITE_OK → ghi MỘT dòng CONTROL_ACTIVATE", r["done"] and len(acts) == 1, str(r))
        h.check("A2 dòng kích hoạt: actor system:holder-auto, đủ 4 mã khớp mã tính được, via holder_auto",
                a.get("actor") == "system:holder-auto" and all(a.get(k) == hs[k] and hs[k] for k in NOW_KEYS)
                and d.get("via") == "holder_auto" and d.get("by") == "holder-auto",
                f"{a.get('actor')} {d.get('via')}")
        h.check("A2 sau: ACTIVE, activated_by ghi rõ máy tự kích hoạt, chế độ tính lại ngay (APPROVE)",
                s.activation.status is T.ActivationStatus.ACTIVE and s.mode is T.Mode.APPROVE
                and "holder-auto" in str(s.ledger.activated_by), f"{s.activation.status.value} {s.mode.value} "
                                                                  f"{s.ledger.activated_by}")
        r2 = R.auto_activate(s)
        h.check("A2 gọi lại → không ghi thêm (đã ACTIVE)", not r2["done"] and len(_activates(s)) == 1
                and "không cần" in r2["why"], str(r2))
        h.check("A2 ghi chú báo cáo nêu tự kích hoạt", any("tự kích hoạt" in n for n in s.notes), str(s.notes)[:300])


def _t_blocked(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "blk", control_mode="APPROVE", policy=_policy(True)):
        sn = E._session(T.RunSlot.ADHOC, E.NOW, is_runner=False)
        sn.write_capability = "WRITE_OK"
        r = R.auto_activate(sn)
        h.check("A3 máy KHÔNG giữ khoá → không kích hoạt, không dòng sổ (chống chạy trùng nhiều máy)",
                not r["done"] and r["why"] and not _activates(sn) and not sn.can_write, str(r))
        sd = _ready(E._session(T.RunSlot.ADHOC, E.NOW, dry_run=True))
        r = R.auto_activate(sd)
        h.check("A3 chạy thử (dry_run, không ghi được sổ) → không kích hoạt",
                not r["done"] and "không giữ khoá" in r["why"] and not _activates(sd), str(r))
        sc = E._session(T.RunSlot.ADHOC, E.NOW)           # write_capability rỗng (chưa mở chìa)
        r = R.auto_activate(sc)
        h.check("A3 chưa có chìa ghi dùng được → không kích hoạt", not r["done"] and "chìa ghi" in r["why"]
                and not _activates(sc), str(r))
        sc.write_capability = "NO_WRITE_KEY"
        r = R.auto_activate(sc)
        h.check("A3 năng lực NO_WRITE_KEY → không kích hoạt", not r["done"] and not _activates(sc), str(r))
        sw = _ready(E._session(T.RunSlot.ADHOC, E.NOW, worktree=(False, E.COMMIT)))
        sw.worktree_dirty = ["products/ZZ/product-info/ua-campaign-specs/google_uac_control.json"]
        r = R.auto_activate(sw)
        h.check("A3 worktree sửa dở → không kích hoạt, nêu tên file", not r["done"] and "google_uac_control.json" in r["why"]
                and not _activates(sw), str(r))
    with fakes.fake_root(tmp / "bad", control_mode="APPROVE", policy=_policy("true")):
        s = _ready(E._session(T.RunSlot.ADHOC, E.NOW))
        r = R.auto_activate(s)
        h.check("A3 cờ sai kiểu ('true' chuỗi) → coi như tắt", not r["enabled"] and not r["done"] and not _activates(s),
                str(r))
    with fakes.fake_root(tmp / "kill", control_mode="APPROVE", policy=_policy(True)):
        s = _ready(E._session(T.RunSlot.ADHOC, E.NOW))
        h.check("A6 runner ghi được lệnh DỪNG tay", R.kill_cli(s, "thử dừng", by="ZzOwner"))
        s2 = _ready(E._session(T.RunSlot.ADHOC, E.NOW))
        r = R.auto_activate(s2)
        h.check("A6 đang DỪNG → KHÔNG tự kích hoạt (không gỡ dừng)", not r["done"] and "DỪNG" in r["why"]
                and not _activates(s2) and s2.mode is T.Mode.OFF, f"{r} {s2.mode.value}")


def _t_change(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "chg", control_mode="APPROVE", policy=_policy(True)) as fr:
        s = _ready(E._session(T.RunSlot.ADHOC, E.NOW))
        R.auto_activate(s)
        first = dict(s.hashes)
        fr.write_control(fakes.sample_control(mode="AUTO"))      # đổi control thật → mã khoá control_sha đổi
        s2 = _ready(E._session(T.RunSlot.ADHOC, E.NOW))
        h.check("A4 control đổi → HASH_MISMATCH, chế độ hạ về SHADOW", s2.activation.status is
                T.ActivationStatus.HASH_MISMATCH and s2.mode is T.Mode.SHADOW,
                f"{s2.activation.status.value} {s2.mode.value} {s2.activation.mismatched}")
        r = R.auto_activate(s2)
        acts = _activates(s2)
        d = (acts[-1].get("detail") or {}) if acts else {}
        h.check("A4 tự kích hoạt lại cho bộ mã mới → ACTIVE; detail.previous ghi mã trước (12 ký tự)",
                r["done"] and len(acts) == 2 and s2.activation.status is T.ActivationStatus.ACTIVE
                and (d.get("previous") or {}).get("control_sha") == first["control_sha"][:12]
                and acts[-1].get("control_sha") == s2.hashes["control_sha"] != first["control_sha"], str(r))


def _t_cycle(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "cyc", control_mode="APPROVE", policy=_policy(True), approvers=fakes.sample_approvers(),
                         core_settings=fakes.sample_core_settings()):
        sp = _ready(E._session(T.RunSlot.POLL, E.NOW))
        box = fakes.FakeMailbox(always_cc=R.always_cc_emails(sp))
        out = R.cycle(sp, mailbox=box)
        aa = out.get("auto_activation") or {}
        ar = out.get("activation_request") or {}
        h.check("A5 cycle (POLL): tự kích hoạt TRƯỚC thư đề nghị → ACTIVE, không gửi thư KICHHOAT nào",
                aa.get("done") and sp.activation.status is T.ActivationStatus.ACTIVE and not ar.get("sent")
                and not box.sent, f"{aa} {ar} sent={len(box.sent)}")
    with fakes.fake_root(tmp / "cyc2", control_mode="APPROVE", policy=_policy(True), approvers=fakes.sample_approvers(),
                         core_settings=fakes.sample_core_settings()):
        sp = _ready(E._session(T.RunSlot.POLL, E.NOW))
        out = R.cycle(sp, mailbox=None)
        h.check("A5 không có hộp thư vẫn tự kích hoạt (không phụ thuộc email)",
                (out.get("auto_activation") or {}).get("done") and sp.activation.status is T.ActivationStatus.ACTIVE,
                str(out.get("auto_activation")))
    with fakes.fake_root(tmp / "cyc3", control_mode="APPROVE", policy=_policy(False), approvers=fakes.sample_approvers(),
                         core_settings=fakes.sample_core_settings()):
        sp = _ready(E._session(T.RunSlot.POLL, E.NOW))
        box = fakes.FakeMailbox(always_cc=R.always_cc_emails(sp))
        out = R.cycle(sp, mailbox=box)
        h.check("A5 cờ tắt: cycle vẫn gửi thư đề nghị KICHHOAT như cũ (đường thư nguyên vẹn)",
                not (out.get("auto_activation") or {}).get("done") and (out.get("activation_request") or {}).get("sent")
                and len(box.sent) == 2 and sp.activation.status is T.ActivationStatus.NOT_ACTIVATED,
                f"{out.get('auto_activation')} {out.get('activation_request')}")


def _t_rules(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    raw = copy.deepcopy(_policy(True))
    h.check("A7 policy có khối activation hợp lệ", C.validate_policy(raw) == [], str(C.validate_policy(raw)[:3]))
    r1 = copy.deepcopy(raw)
    r1[CODE] = {"activation": {"auto_by_holder": False}}
    h.check("A7 khối sản phẩm được TẮT (false)", C.validate_policy(r1) == [], str(C.validate_policy(r1)[:3]))
    r2 = copy.deepcopy(_policy(False))
    r2[CODE] = {"activation": {"auto_by_holder": True}}
    h.check("A7 khối sản phẩm KHÔNG được bật khi policy chung tắt", C.validate_policy(r2) != [])
    h.check("A7 TIGHTEN_RULES: activation.auto_by_holder = false_only",
            C.TIGHTEN_RULES.get("activation.auto_by_holder") == "false_only")


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("auto_activation")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        for name, fn in (("cơ bản", _t_basic), ("các đường chặn + DỪNG", _t_blocked), ("control đổi", _t_change),
                         ("qua cycle", _t_cycle), ("luật cấu hình", _t_rules)):
            h.guarded(name, lambda fn=fn: fn(h, tmp))
    return h.result()
