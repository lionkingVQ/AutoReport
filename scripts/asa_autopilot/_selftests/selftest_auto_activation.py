"""Selftest nhóm auto_activation — máy GIỮ KHOÁ tự kích hoạt, không qua thư cấp mã KICHHOAT (LuongTD 16/11/2026).

Quyền ghi thật = chìa ghi trên máy + khoá sản phẩm (ASA, MÃ); rule chống chạy trùng nhiều máy giữ nguyên. Policy
`activation.auto_by_holder` (file thật BẬT; gốc giả của selftest TẮT) bật đường này. Offline: gốc giả, sổ khoá GIẢ,
client ASA giả, hộp thư giả.

AA1  cờ tắt (gốc giả mặc định) → cycle KHÔNG tự kích hoạt: SHADOW, thư cấp mã KICHHOAT vẫn đi (đường thư nguyên vẹn).
AA2  cờ bật + máy giữ khoá + WRITE_OK + worktree sạch → MỘT dòng ACTIVATE (handle holder-auto, source holder_auto, đủ 4
     mã) → LIVE ngay trong lượt, KHÔNG thư KICHHOAT nào; lượt sau không ghi thêm.
AA3  chặn: máy không giữ khoá · chưa có chìa ghi (không WRITE_OK) · worktree sửa dở (nêu file) · sản phẩm đang DỪNG
     (không gỡ dừng) · cờ sai kiểu · control đổi (tự kích hoạt lại, ghi mã trước).
AA4  luật cấu hình: file thật có khối activation.auto_by_holder = true; hàm lõi auto_gate khớp.
"""
from __future__ import annotations

import copy
import json
from datetime import timedelta
from pathlib import Path
from typing import Any

from asa_autopilot import fakes
from asa_autopilot import model as M
from asa_autopilot._selftests import CLAIMS, Harness

CODE = fakes.FAKE_CODE


def _E():
    from asa_autopilot._selftests import selftest_e2e as E
    return E


def _P():
    from asa_autopilot._selftests import selftest_people as P
    return P


def _enable(fr: Any, value: Any = True) -> None:
    pol = fr.load_policy()
    pol.setdefault("_default", {}).setdefault("activation", {})["auto_by_holder"] = value
    fr.write_policy(pol)


def _ledger_acts(fr: Any) -> list:
    out = []
    for p in sorted((fr.root / "products" / CODE / "Audited" / "asa-autopilot" / "ledger").glob("*.jsonl")):
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                d = json.loads(ln)
                if d.get("event") == "ACTIVATE":
                    out.append(d)
    return out


def _cycle(fr: Any, *, worktree_ok: Any = True, client: Any = None, now: Any = None, force: bool = False) -> dict:
    from asa_autopilot import run as RUN
    from asa_autopilot.fake_client import FakeAsaClient
    E = _E()
    now = now or E.NOW
    client = client or FakeAsaClient.from_facts(RUN.build_run(CODE, now=now).facts)
    return RUN.cycle(CODE, now=now, client=client, sleep=E._noop, worktree_ok=worktree_ok, pull=False, narrate=False,
                     force=force)


def _kich_hoat_mails(box: Any) -> list:
    return [m for m in box.sent if "KICH-HOAT" in m["subject"]]


def _t_cycle(h: Harness) -> None:
    from asa_autopilot import run as RUN
    E, P = _E(), _P()
    box = fakes.FakeMailbox()
    saved_send = RUN.send_mail
    RUN.send_mail = box
    try:
        # ---- AA1: cờ tắt → đường thư nguyên vẹn
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr)
            E._prep(fr)
            out = _cycle(fr)
            aa = out.get("auto_activation") or {}
            h.check("AA1 cờ tắt → không tự kích hoạt: SHADOW, không dòng ACTIVATE, thư KICHHOAT vẫn đi",
                    not aa.get("done") and out["run"].bundle.mode == M.Mode.SHADOW and not _ledger_acts(fr)
                    and _kich_hoat_mails(box), f"{aa} {out['run'].bundle.mode} {box.subjects()}")
        # ---- AA2: cờ bật, đủ điều kiện
        box.sent.clear()
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr)
            E._prep(fr)
            _enable(fr, True)
            out = _cycle(fr)
            aa = out.get("auto_activation") or {}
            acts = _ledger_acts(fr)
            run = out["run"]
            h.check("AA2 cờ bật + giữ khoá + WRITE_OK + worktree sạch → ghi MỘT dòng ACTIVATE", aa.get("done")
                    and len(acts) == 1, f"{aa} acts={len(acts)}")
            a = acts[-1] if acts else {}
            h.check("AA2 dòng ACTIVATE: handle holder-auto, source holder_auto, đủ 4 mã khớp bundle",
                    a.get("handle") == "holder-auto" and a.get("source") == "holder_auto"
                    and all((a.get("hashes") or {}).get(k) == run.bundle.hashes.get(k) and run.bundle.hashes.get(k)
                            for k in ("control", "policy", "engine", "approvers")), json.dumps(a)[:300])
            h.check("AA2 LIVE ngay trong lượt (activated), KHÔNG gửi thư cấp mã KICHHOAT nào",
                    run.bundle.activated and run.bundle.mode == M.Mode.LIVE and not _kich_hoat_mails(box),
                    f"{run.bundle.activated} {run.bundle.mode} {box.subjects()}")
            h.check("AA2 báo cáo ghi chú máy tự kích hoạt", any("tự kích hoạt" in n for n in run.notes), str(run.notes)[:300])
            out2 = _cycle(fr, now=E.NOW + timedelta(minutes=30), force=True)
            h.check("AA2 lượt sau: không ghi thêm dòng ACTIVATE (đã kích hoạt)", len(_ledger_acts(fr)) == 1
                    and out2.get("auto_activation") is not None and not out2["auto_activation"].get("done"),
                    str(out2.get("auto_activation")))
            # ---- AA3e: control đổi → mã khoá lệch → tự kích hoạt lại, ghi mã trước
            ctl = json.loads(fr.control_path().read_text(encoding="utf-8"))
            ctl["kpi_cpi"] = float(ctl.get("kpi_cpi") or 2.4) + 0.01        # đổi control thật → mã khoá control đổi
            fr.write_control(ctl)
            out3 = _cycle(fr, now=E.NOW + timedelta(minutes=60), force=True)
            acts3 = _ledger_acts(fr)
            h.check("AA3 control đổi → tự kích hoạt LẠI cho bộ mã mới; dòng mới ghi mã trước (12 ký tự)",
                    (out3.get("auto_activation") or {}).get("done") and len(acts3) == 2
                    and acts3[-1].get("hashes", {}).get("control") != acts3[0].get("hashes", {}).get("control")
                    and (acts3[-1].get("previous") or {}).get("control") == acts3[0]["hashes"]["control"][:12],
                    f"{out3.get('auto_activation')} n={len(acts3)}")
        # ---- AA3a: máy KHÔNG giữ khoá
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr, runner_here=False)
            E._prep(fr)
            _enable(fr, True)
            box.sent.clear()
            out = _cycle(fr)
            h.check("AA3 máy KHÔNG giữ khoá → không ghi sổ, không kích hoạt (chống chạy trùng nhiều máy)",
                    not _ledger_acts(fr) and not (out.get("auto_activation") or {}).get("done"),
                    str(out.get("auto_activation")))
        # ---- AA3b: worktree sửa dở
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr)
            E._prep(fr)
            _enable(fr, True)
            out_run = RUN.build_run(CODE, now=E.NOW, runner=True)
            res = RUN.auto_activate(CODE, out_run, keys=RUN.load_keys(), ledger_dir=RUN.paths.ledger_dir(CODE),
                                    now=E.NOW, wcap={"status": RUN.WRITE_OK}, hold=type("H", (), {"ok": True})(),
                                    wt={"ok": False, "dirty": ["scripts/asa_autopilot/policy.py"]})
            h.check("AA3 worktree sửa dở → không kích hoạt, nêu tên file", not res["done"]
                    and "policy.py" in res["why"] and not _ledger_acts(fr), str(res))
            res = RUN.auto_activate(CODE, out_run, keys=RUN.load_keys(), ledger_dir=RUN.paths.ledger_dir(CODE),
                                    now=E.NOW, wcap={"status": "NO_WRITE_KEY"}, hold=type("H", (), {"ok": True})(),
                                    wt={"ok": True, "dirty": []})
            h.check("AA3 chưa có chìa ghi (NO_WRITE_KEY) → không kích hoạt", not res["done"] and "chìa ghi" in res["why"]
                    and not _ledger_acts(fr), str(res))
            res = RUN.auto_activate(CODE, out_run, keys=RUN.load_keys(), ledger_dir=RUN.paths.ledger_dir(CODE),
                                    now=E.NOW, wcap=None, hold=type("H", (), {"ok": True})(), wt={"ok": True, "dirty": []})
            h.check("AA3 không có năng lực ghi (wcap None) → không kích hoạt", not res["done"] and not _ledger_acts(fr),
                    str(res))
            res = RUN.auto_activate(CODE, out_run, keys=RUN.load_keys(), ledger_dir=RUN.paths.ledger_dir(CODE),
                                    now=E.NOW, wcap={"status": RUN.WRITE_OK}, hold=type("H", (), {"ok": False})(),
                                    wt={"ok": True, "dirty": []})
            h.check("AA3 hold không ok (không giữ khoá) → không kích hoạt", not res["done"] and "không giữ khoá" in res["why"]
                    and not _ledger_acts(fr), str(res))
        # ---- AA3c: cờ sai kiểu
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr)
            E._prep(fr)
            _enable(fr, "true")
            out = _cycle(fr)
            aa = out.get("auto_activation") or {}
            h.check("AA3 cờ sai kiểu ('true' chuỗi) → coi như tắt", not aa.get("enabled") and not aa.get("done")
                    and not _ledger_acts(fr), str(aa))
        # ---- AA3d: đang DỪNG
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr)
            E._prep(fr)
            _enable(fr, True)
            from asa_autopilot import paths
            from asa_autopilot.core import ledger as L
            keys = RUN.load_keys()
            RUN.append(Path(paths.ledger_dir(CODE)), keys, [L.entry(M.LedgerEvent.KILL, product=CODE, source="selftest",
                                                                    reason="thử dừng")], E.NOW)
            out = _cycle(fr)
            aa = out.get("auto_activation") or {}
            h.check("AA3 đang DỪNG → KHÔNG tự kích hoạt (không gỡ dừng), chế độ OFF",
                    not aa.get("done") and "DỪNG" in str(aa.get("why")) and not _ledger_acts(fr)
                    and out["run"].bundle.mode == M.Mode.OFF, f"{aa} {out['run'].bundle.mode}")
    finally:
        RUN.send_mail = saved_send


def _t_config(h: Harness) -> None:
    from autopilot_core import activation as CA
    real = json.loads((fakes.REAL_ROOT / "config" / M.POLICY_FILE).read_text(encoding="utf-8"))
    h.check("AA4 file policy thật khai activation.auto_by_holder = true (đúng kiểu bool)",
            CA.auto_by_holder((real.get("_default") or {}).get("activation")), str((real.get("_default") or {}).get("activation")))
    h.check("AA4 hàm lõi: cờ sai kiểu / thiếu → tắt", not CA.auto_by_holder({"auto_by_holder": "true"})
            and not CA.auto_by_holder(None))


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("auto_activation")
    for name, fn in (("cycle + các đường chặn", _t_cycle), ("cấu hình", _t_config)):
        try:
            fn(h)
        except Exception as e:  # noqa: BLE001
            import traceback
            h.check(f"nhóm '{name}' không được ném lỗi", False, f"{type(e).__name__}: {e}\n{traceback.format_exc()[-600:]}")
    return h.result()
