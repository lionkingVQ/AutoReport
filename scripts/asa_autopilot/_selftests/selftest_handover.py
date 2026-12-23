"""Selftest nhóm handover — nhiều máy cho ASA Autopilot (14/11/2026, D3/D4/D5/D7), offline, sản phẩm giả ZZ.

H1  bản kê đẩy mirror (handover.mirror_files): sổ rỗng → [] (không xoá bản sao máy trước); có sổ → file tháng của sổ +
    ledger/_handover.json (tất định) + KILL + sổ writer; không file bí mật nào.
H2  nhập vào sổ trống: dòng IMPORT mở đầu, nội dung + ts từng dòng giữ nguyên, đúng tên file tháng, ký lại bằng khoá máy
    mới (verify đạt, khoá máy cũ thì không), kích hoạt / cooldown (lịch sử lệnh) / người sửa / STRUCT_CREATED / test giữ
    nguyên, phiếu chờ duyệt → EXPIRED, mã cấp KICHHOAT của máy cũ → revoked_issues, sổ writer nhập.
H3  nhập lại cùng bản → noop · sổ cục bộ mới hơn → không ghi đè · sổ cục bộ cũ hơn → cất (không xoá) rồi nhập; sổ cũ
    đang DỪNG mà nguồn không chứa → KILL thắng.
H4  KILL thắng: sổ nguồn đang DỪNG → sau nhập vẫn DỪNG (bundle OFF); file KILL của bản sao → chép; chuỗi nguồn hỏng /
    lệch sha256 / sai sản phẩm → không nhập (nguồn đang DỪNG → tạo file KILL).
H5  config.load_bundle (D3/D5/D7): danh tính máy không vào mã băm; khoá kích hoạt = control + người duyệt (đổi code /
    policy vẫn kích hoạt); bot_user_ids hiệu lực = control ∪ cache /me ∪ bot máy cũ; trần org chia theo số máy giữ khoá.
H6  reconcile: lệnh của bot máy cũ không khớp sổ → former_bot (không phải người sửa, không DỪNG); sau lúc nhập → cờ
    after_handover; bot máy này lệch vẫn bot_without_ledger.
H7  G05 đường ghi (config.write_path_state): docs / dữ liệu không bẩn; mã engine / cấu hình autopilot / control bẩn.
H8  vòng thật qua claims (remote bare TẠM, hai bản clone): máy A claim + đẩy mirror → release; máy B claim → receive →
    sổ B có IMPORT, KILL/kích hoạt giữ nguyên. Không bao giờ chạm origin thật.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import pandas as pd  # noqa: E402

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
UTC = timezone.utc
NOW = datetime(2026, 11, 14, 3, 0, tzinfo=UTC)
T1 = datetime(2026, 9, 20, 2, 0, tzinfo=UTC)
T2 = datetime(2026, 10, 5, 2, 0, tzinfo=UTC)
T3 = datetime(2026, 10, 20, 2, 0, tzinfo=UTC)
KEY_OLD = bytes.fromhex("11" * 32)          # khoá sổ của "máy cũ" (giả)
OLD_BOT, OWN_BOT = "700001", "700002"
NONCE = "a1b2c3d4e5f60708"


def _L():
    from asa_autopilot.core import ledger as L
    return L


def _rel_dirs():
    from asa_autopilot import paths
    root = Path(paths.repo_root()).resolve()
    return (Path(paths.ledger_dir(CODE)).resolve().relative_to(root), Path(paths.writer_log_dir(CODE)).resolve()
            .relative_to(root), Path(paths.kill_file(CODE)).resolve().relative_to(root))


def _action(aid: str, state: str, **kw) -> dict:
    d = {"action_id": aid, "product": CODE, "rule_id": "R3_REPAIR", "entity_key": "C:1/A:2/K:3",
         "entity": {"kind": "KEYWORD", "campaign_id": "1", "adgroup_id": "2", "keyword_id": "3"}, "field": "bid",
         "op": "SET", "before": 1.0, "after": 0.9, "direction": "DOWN", "state": state}
    d.update(kw)
    return d


def _build_source(stage: Path, hashes: dict, *, kill_at_end: bool = False, writer: bool = True) -> Path:
    """Sổ "máy cũ" (khoá KEY_OLD) trong `stage` theo đúng bố cục bản sao (đường dẫn tương đối gốc repo)."""
    L = _L()
    rl, rw, _rk = _rel_dirs()
    ldir = stage / rl
    E = L.entry
    L.append(ldir, [E("KILL", product=CODE, reason="thử dừng", source="selftest"),
                    E("RESUME", product=CODE, reason="thử chạy tiếp", source="selftest"),
                    E("PROPOSED", product=CODE, action=_action("AS-ZZ-20260920-01", "PENDING_APPROVAL",
                                                               direction="UP", after=1.2))], key=KEY_OLD, now=T1)
    L.append(ldir, [E("ACTIVATE", product=CODE, hashes=dict(hashes), handle="ZzOwner", source="selftest"),
                    E("PROPOSED", product=CODE, action=_action("AS-ZZ-20261005-01", "PROPOSED")),
                    E("INTENT", product=CODE, action_id="AS-ZZ-20261005-01"),
                    E("EXECUTED", product=CODE, action_id="AS-ZZ-20261005-01", executed_at=T2.isoformat()),
                    E("HUMAN_EDIT", product=CODE, entity_key="C:1/A:2/K:4", field="bid", old=1.0, new=1.5,
                      changed_at=(T2 - timedelta(days=1)).isoformat(), modified_by="555"),
                    E("STRUCT_CREATED", product=CODE, network="ASA", cell="M1|GENERIC", campaign_id="88",
                      kind="CAMPAIGN", intent_key="ik-1", generation=1)], key=KEY_OLD, now=T2)
    tail = [E("NOTIFIED", product=CODE, kind="KICHHOAT", scope={"verb": "KICHHOAT", "nonce": NONCE},
              issue_id=NONCE),
            E("TEST_REQUEST", product=CODE, test_id="T-ZZ-1", network="ASA", market="M1", requester="ZzLead",
              source="mail", request="thử"),
            E("TEST_PLAN", product=CODE, test_id="T-ZZ-1", plan={}, plan_sha256="0" * 64,
              confirm_expires_at=(T3 + timedelta(days=2)).isoformat())]
    if kill_at_end:
        tail.append(E("KILL", product=CODE, reason="máy cũ đang DỪNG", source="selftest"))
    L.append(ldir, tail, key=KEY_OLD, now=T3)
    (ldir / "_handover.json").write_text(json.dumps({"schema": 1, "machine_id": "may-cu", "bot_user_ids": [OLD_BOT]}),
                                         encoding="utf-8")
    if writer:
        wdir = stage / rw
        wdir.mkdir(parents=True, exist_ok=True)
        (wdir / "2026-10.jsonl").write_text(
            json.dumps({"ts": T2.isoformat(), "event": "RESULT", "mode": "apply", "outcome": "APPLIED", "n": 1}) + "\n"
            + json.dumps({"ts": T3.isoformat(), "event": "RESULT", "mode": "apply", "outcome": "APPLIED", "n": 2})
            + "\n", encoding="utf-8")
    return ldir


def _key() -> bytes:
    return fakes.FAKE_SECRET_KEYS["ledger"]


def _strip(rec: dict) -> dict:
    return {k: v for k, v in rec.items() if k not in ("seq", "prev_hash", "hash")}


# ----------------------------------------------------------------------------------------------- H1 + H2
def _t_mirror_and_import(h: Harness, tmp: Path) -> None:
    from asa_autopilot import config, handover as HO, paths
    L = _L()
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        h.check("H1 sổ máy rỗng → mirror_files [] (không thay bản sao của máy trước bằng bản trống)",
                HO.mirror_files(CODE, machine_id="m-b") == [])
        b0 = config.load_bundle(CODE, now=NOW)
        stage = tmp / "stage1"
        src_dir = _build_source(stage, b0.hashes)
        src_items = []
        for p in sorted(src_dir.glob("*.jsonl")):
            src_items += [(p.name, r) for r in L._parse_file(p)]  # noqa: SLF001
        res = HO.import_mirror(CODE, stage, key=_key(), now=NOW, commit="c0ffee", my_machine_id="m-b",
                               source={"machine_id": "may-cu", "host": "MAY-CU", "handle": "ZzA"})
        h.check("H2 nhập sổ trống → imported", res.ok and res.action == "imported" and res.lines_imported ==
                len(src_items), res.message)
        ldir = paths.ledger_dir(CODE)
        lines = L.read(ldir)
        h.check("H2 sổ mới qua kiểm chuỗi bằng khoá MÁY NÀY", L.verify(lines, _key())[0], L.verify(lines, _key())[2])
        h.check("H2 khoá máy cũ không còn kiểm được sổ mới (đã ký lại)", not L.verify(lines, KEY_OLD)[0])
        imp = lines[0]
        h.check("H2 dòng đầu = IMPORT {source, commit, sha256 + số dòng từng file, đầu chuỗi nguồn, userId bot cũ}",
                imp.get("event") == "IMPORT" and imp["source"].get("machine_id") == "may-cu"
                and imp["commit"] == "c0ffee" and imp["ledger_head"]["seq"] == len(src_items)
                and imp["bot_user_ids"] == [OLD_BOT] and imp["hmac_verified"] is False
                and all(v.get("sha256") and v.get("lines") for v in imp["files"].values()),
                json.dumps(imp, ensure_ascii=False, default=str)[:400])
        h.check("H2 nội dung + ts từng dòng giữ nguyên (chỉ seq/prev_hash/hash đổi), đúng thứ tự",
                [_strip(r) for r in lines[1:1 + len(src_items)]] == [_strip(r) for _f, r in src_items])
        names = {p.name for p in ldir.glob("*.jsonl")}
        src_names = {f for f, _r in src_items}
        h.check("H2 giữ đúng tên file tháng (IMPORT ở file tháng sớm nhất; dòng EXPIRED / COMMAND sau nhập ở tháng hiện tại)",
                src_names <= names and names - src_names == {"2026-11.jsonl"}
                and [r["event"] for r in L._parse_file(ldir / "2026-11.jsonl")] == ["EXPIRED", "COMMAND"]  # noqa: SLF001
                and L._parse_file(ldir / "2026-09.jsonl")[0]["event"] == "IMPORT", str(sorted(names)))  # noqa: SLF001
        st = L.derive_state(lines, now=NOW)
        b = config.load_bundle(CODE, now=NOW, ledger_state=st, ledger_lines=lines)
        h.check("H2 kích hoạt máy cũ giữ nguyên (cùng control + người duyệt) → activated", b.activated, b.mode.value)
        h.check("H2 không DỪNG (KILL rồi RESUME của máy cũ giữ nguyên thứ tự)", not st.killed
                and [k["event"] for k in st.kills] == ["KILL", "RESUME"])
        a_ex = st.actions.get("AS-ZZ-20261005-01") or {}
        h.check("H2 lịch sử lệnh đã áp (cooldown / trần luỹ kế) giữ nguyên executed_at",
                a_ex.get("state") == "EXECUTED" and a_ex.get("executed_at") == T2.isoformat(), str(a_ex)[:200])
        h.check("H2 người sửa tay (HUMAN_EDIT) + STRUCT_CREATED + TEST_* giữ nguyên",
                len(st.human_edits) == 1 and any(ln.get("event") == "STRUCT_CREATED" for ln in lines)
                and sum(1 for ln in lines if str(ln.get("event")).startswith("TEST_")) == 2)
        pend = st.actions.get("AS-ZZ-20260920-01") or {}
        h.check("H2 phiếu chờ duyệt của máy cũ → EXPIRED (mã ký khoá máy cũ hết hiệu lực)",
                pend.get("state") == "EXPIRED" and res.expired == ["AS-ZZ-20260920-01"]
                and "AS-ZZ-20260920-01" not in st.approvals, str(pend.get("state")))
        h.check("H2 mã cấp KICHHOAT của máy cũ → revoked_issues + dòng COMMAND ok/issue_id (run._used_issues coi như "
                "đã dùng → cấp mã mới)",
                res.revoked_issues == [NONCE] and HO.revoked_issue_ids(lines) == {NONCE}
                and NONCE in {c.get("issue_id") for c in st.commands if c.get("ok")}
                and all(c.get("verb") == HO.REVOKE_VERB for c in st.commands))
        h.check("H2 phiếu test đã HẾT HẠN xác nhận lúc nhập (EXPIRED) → không huỷ thêm, không dòng TEST_ABORT "
                "(phiếu còn hạn: nhóm multimachine2 MA3)", res.pending_tests == [] and res.aborted_tests == []
                and not any(x.get("event") == "TEST_ABORT" for x in lines), str(res.aborted_tests))
        wl = paths.writer_log_dir(CODE) / "2026-10.jsonl"
        h.check("H2 sổ writer nhập (2 dòng)", wl.exists() and len(wl.read_text(encoding="utf-8").splitlines()) == 2
                and res.writer_log == {"2026-10.jsonl": 2})
        info = HO.import_info(lines)
        h.check("H2 import_info: former bot + lúc nhập", info["imported"] and info["former_bot_user_ids"] == [OLD_BOT]
                and info["at"] == imp["ts"] and HO.import_info_from_dir(ldir) == info)
        # H3 nhập lại cùng bản → noop
        res2 = HO.import_mirror(CODE, stage, key=_key(), now=NOW + timedelta(hours=1))
        h.check("H3 nhập lại cùng bản sao → noop, sổ không đổi", res2.ok and res2.action == "noop"
                and L.read(ldir) == lines, res2.message)
        own = tmp / "stage_own"
        rl, _rw, _rk = _rel_dirs()
        (own / rl).mkdir(parents=True)
        for p in ldir.glob("*.jsonl"):
            shutil.copyfile(p, own / rl / p.name)
        res3 = HO.import_mirror(CODE, own, key=_key(), now=NOW + timedelta(hours=2))
        h.check("H3 máy nhận lại bản sao do CHÍNH nó đẩy (cùng đầu chuỗi) → noop", res3.ok and res3.action == "noop"
                and L.read(ldir) == lines, res3.message)
        # H1 bản kê đẩy sau khi đã có sổ
        files = HO.mirror_files(CODE, machine_id="m-b", bot_user_ids=[OWN_BOT, "x-không-hợp-lệ"])
        rels = [Path(p).resolve().relative_to(Path(paths.repo_root()).resolve()).as_posix() for p in files]
        man = json.loads((ldir / "_handover.json").read_text(encoding="utf-8"))
        h.check("H1 mirror_files: file tháng của sổ + _handover.json + sổ writer; không file bí mật",
                any(r.endswith("ledger/2026-09.jsonl") for r in rels) and any(r.endswith("ledger/_handover.json")
                                                                               for r in rels)
                and any(r.endswith("writer_log/2026-10.jsonl") for r in rels)
                and not any(".secrets" in r or r.endswith(".key") or "credential" in r for r in rels), str(rels))
        h.check("H1 _handover.json: machine_id + userId bot hợp lệ + đầu chuỗi", man["machine_id"] == "m-b"
                and man["bot_user_ids"] == [OWN_BOT] and man["ledger_head"]["hash"] == lines[-1]["hash"], str(man))
        body = (ldir / "_handover.json").read_text(encoding="utf-8")
        HO.mirror_files(CODE, machine_id="m-b", bot_user_ids=[OWN_BOT])
        h.check("H1 _handover.json tất định (gọi lại không đổi nội dung)",
                (ldir / "_handover.json").read_text(encoding="utf-8") == body)
        kf = paths.kill_file(CODE)
        kf.write_text("dừng khẩn thử\n", encoding="utf-8")
        h.check("H1 file KILL có mặt → nằm trong bản kê", kf in HO.mirror_files(CODE, machine_id="m-b"))
        kf.unlink()


# ----------------------------------------------------------------------------------------------- H3 + H4
def _t_local_and_kill(h: Harness, tmp: Path) -> None:
    from asa_autopilot import config, handover as HO, paths
    L = _L()
    # sổ cục bộ MỚI hơn → không ghi đè
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)):
        b0 = config.load_bundle(CODE, now=NOW)
        stage = tmp / "stage2"
        _build_source(stage, b0.hashes)
        ldir = paths.ledger_dir(CODE, ensure=True)
        L.append(ldir, [L.entry("RUN_DONE", product=CODE, slot="MAIN", day="2026-11-13")], key=_key(), now=NOW)
        before = L.read(ldir)
        res = HO.import_mirror(CODE, stage, key=_key(), now=NOW)
        h.check("H3 sổ cục bộ MỚI hơn bản sao → local_newer, KHÔNG ghi đè", res.ok and res.action == "local_newer"
                and L.read(ldir) == before, res.message)
    # sổ cục bộ CŨ hơn, không nằm trong sổ nguồn, đang DỪNG → cất + nhập + KILL thắng
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)):
        b0 = config.load_bundle(CODE, now=NOW)
        stage = tmp / "stage3"
        _build_source(stage, b0.hashes)
        ldir = paths.ledger_dir(CODE, ensure=True)
        L.append(ldir, [L.entry("KILL", product=CODE, reason="máy này từng DỪNG", source="selftest")], key=_key(),
                 now=T1 - timedelta(days=30))
        res = HO.import_mirror(CODE, stage, key=_key(), now=NOW)
        arch = [p for p in ldir.iterdir() if p.is_dir() and p.name.startswith(HO.SUPERSEDED_PREFIX)]
        st = L.derive_state(L.read(ldir), now=NOW)
        h.check("H3 sổ cục bộ CŨ hơn → cất vào ledger/_superseded_*/ (không xoá) rồi nhập",
                res.ok and res.action == "imported" and len(arch) == 1 and (arch[0] / "2026-08.jsonl").exists()
                and res.archived.endswith(arch[0].name), res.message)
        h.check("H3 sổ cũ đang DỪNG mà sổ nguồn không chứa → thêm KILL (KILL thắng) + cảnh báo",
                st.killed and res.killed and res.warnings, f"{st.kill_reason} {res.warnings}")
        h.check("H3 sổ sau nhập + KILL vẫn qua kiểm chuỗi khoá máy này", L.verify(L.read(ldir), _key())[0])
    # sổ nguồn đang DỪNG + file KILL của bản sao
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)):
        b0 = config.load_bundle(CODE, now=NOW)
        stage = tmp / "stage4"
        _build_source(stage, b0.hashes, kill_at_end=True)
        _rl, _rw, rk = _rel_dirs()
        (stage / rk).write_text("dừng khẩn của máy cũ\n", encoding="utf-8")
        res = HO.import_mirror(CODE, stage, key=_key(), now=NOW)
        st = L.derive_state(L.read(paths.ledger_dir(CODE)), now=NOW)
        b = config.load_bundle(CODE, now=NOW, ledger_state=st)
        h.check("H4 KILL thắng: sổ nguồn đang DỪNG → sau nhập vẫn DỪNG; file KILL chép; bundle OFF",
                res.ok and st.killed and res.kill_file_copied and paths.kill_file(CODE).exists()
                and b.mode == M.Mode.OFF, f"{res.message} {b.mode.value}")
    # chuỗi nguồn hỏng (nguồn đang DỪNG) → không nhập, tạo file KILL
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)):
        b0 = config.load_bundle(CODE, now=NOW)
        stage = tmp / "stage5"
        sd = _build_source(stage, b0.hashes, kill_at_end=True)
        p = sd / "2026-10.jsonl"
        rows = p.read_text(encoding="utf-8").splitlines()
        rec = json.loads(rows[1])
        rec["prev_hash"] = "f" * 64
        rows[1] = json.dumps(rec, sort_keys=True, ensure_ascii=False)
        p.write_text("\n".join(rows) + "\n", encoding="utf-8")
        res = HO.import_mirror(CODE, stage, key=_key(), now=NOW)
        h.check("H4 chuỗi nguồn không liền mạch → KHÔNG nhập (sổ máy này trống)", not res.ok and res.action == "error"
                and not L.read(paths.ledger_dir(CODE)) and "không liền mạch" in res.message, res.message)
        h.check("H4 … và sổ nguồn đang DỪNG → tạo file KILL cục bộ (KILL thắng)",
                res.kill_file_created and paths.kill_file(CODE).exists())
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)):
        b0 = config.load_bundle(CODE, now=NOW)
        stage = tmp / "stage6"
        _build_source(stage, b0.hashes)
        rl, _rw, _rk = _rel_dirs()
        bad_man = {"files": {(rl / "2026-09.jsonl").as_posix(): {"sha256": "0" * 64}}}
        res = HO.import_mirror(CODE, stage, key=_key(), now=NOW, manifest=bad_man)
        h.check("H4 bản sao lệch sha256 so với file khoá → không nhập", not res.ok and "sha256" in res.message
                and not L.read(paths.ledger_dir(CODE)), res.message)
        ok, why = HO.verify_structure([{**ln, "product": "YY"} if i == 0 else ln
                                       for i, ln in enumerate(L.read(stage / rl))], CODE)
        h.check("H4 dòng của sản phẩm khác → chuỗi bị từ chối", not ok and "YY" in why, why)
        res = HO.import_mirror(CODE, stage, key=b"", now=NOW)
        h.check("H4 thiếu khoá sổ của máy này → lỗi rõ ràng, không ghi", not res.ok and "khoá" in res.message)
        # receive() với bộ tải tiêm: bản sao trống → nothing; có bản sao → nhập
        empty = SimpleNamespace(ok=True, files=[], message="không có bản sao sổ cho ASA ZZ")
        r0 = HO.receive(CODE, key=_key(), now=NOW, download=lambda *a, **k: empty)
        h.check("H4 receive: chưa có bản sao → nothing (ok)", r0.ok and r0.action == "nothing", r0.message)

        def dl(net, code, dest, **kw):
            shutil.copytree(stage, dest, dirs_exist_ok=True)
            return SimpleNamespace(ok=True, files=["x"], message="", manifest=None, commit="beef",
                                   source={"machine_id": "may-cu", "host": "MAY-CU"})
        r1 = HO.receive(CODE, key=_key(), now=NOW, download=dl, my_machine_id="m-b")
        h.check("H4 receive: tải vào .autopilot-runtime/handover/ASA/ZZ rồi nhập", r1.ok and r1.action == "imported"
                and HO.stage_dir(CODE).is_dir() and L.read(paths.ledger_dir(CODE))[0]["commit"] == "beef", r1.message)


# ----------------------------------------------------------------------------------------------- H5
def _t_bundle(h: Harness, tmp: Path) -> None:
    from asa_autopilot import account_state as AS, config, handover as HO, paths
    from autopilot_core import activation as CA
    L = _L()
    h.check("H5 config.LOCK_KEYS = activation.LOCK_KEYS", tuple(config.LOCK_KEYS) == tuple(CA.LOCK_KEYS))
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        b0 = config.load_bundle(CODE, now=NOW)
        ldir = paths.ledger_dir(CODE, ensure=True)
        L.append(ldir, [L.entry("ACTIVATE", product=CODE, hashes=dict(b0.hashes), handle="ZzOwner", source="t")],
                 key=_key(), now=NOW - timedelta(days=1))
        st = L.derive_state(L.read(ldir), now=NOW)
        b1 = config.load_bundle(CODE, now=NOW, ledger_state=st)
        h.check("H5 tiền đề: ACTIVATE với mã hiện hành → activated", b1.activated)
        # R6: đổi policy (khoá kiểm toán) → mã policy đổi, VẪN kích hoạt
        pol = fr.load_policy()
        pol["_default"]["rules"]["R5_scale"]["bid_step"] = 0.09
        fr.write_policy(pol)
        b2 = config.load_bundle(CODE, now=NOW, ledger_state=st)
        h.check("H5 (D5/R6) đổi policy → mã policy đổi, mã khoá không đổi, VẪN kích hoạt",
                b2.hashes["policy"] != b1.hashes["policy"] and config.lock_hashes(b2) == config.lock_hashes(b1)
                and b2.activated and config.lock_matches(b1.hashes, b2))
        orig = config.engine_paths
        extra = tmp / "engine_moi.py"
        extra.write_text("x = 1\n", encoding="utf-8")
        config.engine_paths = lambda: orig() + [extra]
        try:
            b3 = config.load_bundle(CODE, now=NOW, ledger_state=st)
        finally:
            config.engine_paths = orig
        h.check("H5 (D5/R6) đổi code engine → mã engine đổi, VẪN kích hoạt (không rơi SHADOW chờ KICHHOAT)",
                b3.hashes["engine"] != b1.hashes["engine"] and b3.activated)
        ctl = json.loads(fr.control_path().read_text(encoding="utf-8"))
        ctl["kpi_cpi"] = 2.5
        fr.write_control(ctl)
        b4 = config.load_bundle(CODE, now=NOW, ledger_state=st)
        h.check("H5 đổi control (KPI) → mã khoá control đổi → hết kích hoạt (SHADOW tới KICHHOAT)",
                not b4.activated and b4.mode == M.Mode.SHADOW and not config.lock_matches(b1.hashes, b4))
        ctl["kpi_cpi"] = 2.4
        fr.write_control(ctl)
        # D3: machine.json / danh tính máy không vào mã băm
        from autopilot_core import machine as MC
        MC.ensure_machine_config("ZzOwner", "zz-bot", root=Path(fr.root))
        b5 = config.load_bundle(CODE, now=NOW, ledger_state=st)
        h.check("H5 (D3) cài máy (machine.json) không đổi mã băm nào", b5.hashes == b2.hashes
                and "runner" not in b5.policy["global"])
        # D7 bot hiệu lực
        config.record_bot_user_ids(fakes.FAKE_ORG, [OWN_BOT, OWN_BOT], now=NOW)
        h.check("H5 cache /me: ghi + đọc lại (khử trùng)", config.cached_bot_user_ids(fakes.FAKE_ORG) == [OWN_BOT])
        try:
            config.record_bot_user_ids(fakes.FAKE_ORG, ["abc"])
            h.check("H5 cache /me: userId không phải số → ValueError", False)
        except ValueError:
            h.check("H5 cache /me: userId không phải số → ValueError", True)
        lines = [{"event": "IMPORT", "ts": "2026-11-01T00:00:00+00:00", "bot_user_ids": [OLD_BOT],
                  "source": {"machine_id": "may-cu"}}]
        b6 = config.load_bundle(CODE, now=NOW, ledger_state=st, ledger_lines=lines)
        g = b6.policy["global"]
        h.check("H5 (D7) bot_user_ids hiệu lực = cache /me ∪ bot máy giữ khoá trước; handover tiêm vào policy.global",
                set(g["bot_user_ids"]) == {OWN_BOT, OLD_BOT} and g["handover"]["former_bot_user_ids"] == [OLD_BOT]
                and g["handover"]["own_bot_user_ids"] == [OWN_BOT] and g["handover"]["at"] == lines[0]["ts"],
                str(g.get("handover")))
        h.check("H5 tiêm sau khi băm: mã băm không đổi vì cache /me / dòng IMPORT", b6.hashes == b5.hashes)
        # D7 trần org chia theo số máy
        b7 = config.load_bundle(CODE, now=NOW, ledger_state=st, org_holders={"m1", "m2", "m3"})
        g7 = b7.policy["global"]
        h.check("H5 (D7) 3 máy giữ khoá cùng org → max_writes_per_org_day 120 → 40, chừa phanh 20 → 6",
                g7["max_writes_per_org_day"] == 40 and g7["api_quota_reserve_for_safety"] == 6
                and g7["org_write_cap"]["machines"] == 3, str(g7.get("org_write_cap")))
        b8 = config.load_bundle(CODE, now=NOW, ledger_state=st)
        h.check("H5 (D7) không đọc được sổ khoá / không ai giữ → trần nguyên (chia 1)",
                b8.policy["global"]["max_writes_per_org_day"] == 120
                and b8.policy["global"]["api_quota_reserve_for_safety"] == 20)
        c = AS.org_cap(fakes.FAKE_ORG, cap=120, reserve=20, holders=200)
        h.check("H5 org_cap: nhiều máy hơn trần → max(1, …) = 1, chừa phanh 0",
                c["effective"] == 1 and c["reserve_effective"] == 0)
        c = AS.org_cap(fakes.FAKE_ORG, cap=120, reserve=20, holders=lambda org: {"a", "b"})
        h.check("H5 org_cap: hàm tiêm → 2 máy → 60 / 10", c["effective"] == 60 and c["reserve_effective"] == 10)
        h.check("H5 org_products: sản phẩm cùng asa_org_id (registry)",
                AS.org_products(fakes.FAKE_ORG) == sorted([CODE, fakes.FAKE_SIBLING]))
        h.check("H5 org_holders: gốc giả không có sổ khoá → set() (không lỗi)", AS.org_holders(fakes.FAKE_ORG) == set())
        h.check("H5 mailbox_conflict chỉ là thông tin (không có xung đột → None)", config.mailbox_conflict(CODE) is None)
        h.check("H5 import_info rỗng", HO.import_info([])["imported"] is False)


# ----------------------------------------------------------------------------------------------- H6
def _chg(t: datetime, eid: str, who: str, new: str, *, bot: bool) -> dict:
    return {"ts": t, "date": t.date(), "entity_type": "Keyword", "entity_key": f"C:1/A:2/K:{eid}", "campaign_id": "1",
            "adgroup_id": "2", "entity_id": eid, "field": "bid", "field_raw": "bidAmount.amount", "old_value": "1.0",
            "new_value": new, "user_type": "API", "modified_by": who, "is_bot": bot}


def _t_reconcile(h: Harness) -> None:
    from asa_autopilot import reconcile as RC
    at = datetime(2026, 11, 1, 0, 0, tzinfo=UTC)
    bundle = SimpleNamespace(timezone="UTC", control={"bot_user_ids": []},
                             policy={"global": {"handover": {"at": at.isoformat(), "own_bot_user_ids": [OWN_BOT],
                                                             "former_bot_user_ids": [OLD_BOT]}}})
    ls = SimpleNamespace(actions={}, human_edits=[])
    ch = pd.DataFrame([_chg(at - timedelta(days=2), "31", OLD_BOT, "1.3", bot=True),
                       _chg(at + timedelta(days=1), "32", OLD_BOT, "1.4", bot=True),
                       _chg(at + timedelta(days=1), "33", OWN_BOT, "1.5", bot=True),
                       _chg(at + timedelta(days=1), "34", "555", "1.6", bot=False),
                       _chg(at + timedelta(hours=1), "35", OLD_BOT, "1.7", bot=True)])
    res = RC.reconcile(SimpleNamespace(changes=ch, coverage={}), ls, bundle)
    fb = {x["entity_id"]: x for x in res["former_bot"]}
    bw = {x["entity_id"]: x for x in res["bot_without_ledger"]}
    h.check("H6 lệnh bot máy cũ không khớp sổ (trước lúc nhập) → former_bot, KHÔNG phải người sửa / lệch",
            "31" in fb and not fb["31"]["after_handover"]
            and not any(x["entity_id"] == "31" for x in res["human_edits"] + res["bot_without_ledger"]),
            json.dumps(res, default=str, ensure_ascii=False)[:500])
    h.check("H6 lệnh bot máy cũ trong khoảng ân hạn sau lúc nhập (+1 giờ < 2 giờ) → former_bot + after_handover (P1)",
            "35" in fb and fb["35"]["after_handover"] and "35" not in bw)
    h.check("H6 (SAFETY-9) lệnh bot máy cũ SAU lúc nhập + ân hạn (+1 ngày) không khớp sổ → KHÔNG còn former_bot: "
            "bot_without_ledger (former_late, 'máy cũ còn ghi') ⇒ ok False ⇒ DỪNG; không thành người sửa tay",
            "32" not in fb and "32" in bw and bw["32"].get("former_late") is True and "còn ghi" in bw["32"]["reason"]
            and not any(x.get("entity_id") == "32" for x in res["human_edits"]), json.dumps(bw, default=str)[:400])
    h.check("H6 bot MÁY NÀY lệch sổ → vẫn bot_without_ledger (ok False); người sửa thật vẫn human_edits",
            set(bw) == {"32", "33"} and not bw["33"].get("former_late") and res["ok"] is False
            and [x["entity_id"] for x in res["human_edits"]] == ["34"])
    res2 = RC.reconcile(SimpleNamespace(changes=ch[ch["entity_id"].isin(["31", "34", "35"])], coverage={}), ls,
                        bundle)
    h.check("H6 chỉ có lệnh bot máy cũ TRƯỚC lúc nhập (+ân hạn) + người → ok True (bàn giao không làm DỪNG oan)",
            res2["ok"] is True)
    res2b = RC.reconcile(SimpleNamespace(changes=ch[ch["entity_id"].isin(["31", "32", "34"])], coverage={}), ls,
                         bundle)
    h.check("H6 (SAFETY-9) chỉ thêm MỘT lệnh bot máy cũ sau lúc nhập + ân hạn → ok False (DỪNG — máy cũ còn ghi)",
            res2b["ok"] is False and [x["entity_id"] for x in res2b["bot_without_ledger"]] == ["32"])
    nots = SimpleNamespace(timezone="UTC", control={"bot_user_ids": []},
                           policy={"global": {"handover": {"at": at.isoformat(), "own_bot_user_ids": [OWN_BOT],
                                                           "former_bot_user_ids": [OLD_BOT]}}})
    ch_nots = pd.DataFrame([{**_chg(at, "36", OLD_BOT, "1.8", bot=True), "ts": None, "date": None}])
    res2c = RC.reconcile(SimpleNamespace(changes=ch_nots, coverage={}), ls, nots)
    h.check("H6 (SAFETY-9) lệnh bot máy cũ KHÔNG có thời điểm → không tha (fail-closed: lệch)",
            res2c["former_bot"] == [] and res2c["ok"] is False, json.dumps(res2c, default=str)[:300])
    shared = SimpleNamespace(timezone="UTC", control={"bot_user_ids": [OLD_BOT]},
                             policy={"global": {"handover": {"at": at.isoformat(), "own_bot_user_ids": [OLD_BOT],
                                                             "former_bot_user_ids": [OLD_BOT]}}})
    res3 = RC.reconcile(SimpleNamespace(changes=ch[ch["entity_id"].isin(["31", "32"])], coverage={}), ls, shared)
    h.check("H6 chìa ghi dùng chung một user API (cùng userId hai máy): trước lúc nhập = máy cũ, sau = máy này (lệch)",
            [x["entity_id"] for x in res3["former_bot"]] == ["31"]
            and [x["entity_id"] for x in res3["bot_without_ledger"]] == ["32"])
    plain = SimpleNamespace(timezone="UTC")
    res4 = RC.reconcile(SimpleNamespace(changes=ch[ch["entity_id"] == "31"], coverage={}), ls, plain)
    h.check("H6 không có bàn giao → như cũ (bot lệch sổ = bot_without_ledger)",
            res4["former_bot"] == [] and len(res4["bot_without_ledger"]) == 1)


# ----------------------------------------------------------------------------------------------- H7
def _t_write_paths(h: Harness) -> None:
    from asa_autopilot import config
    with fakes.fake_root():
        ok = config.write_path_state(CODE, dirty=["docs/asa-autopilot.md", ".claude/rules/asa-autopilot.md",
                                                  "products/ZZ/Raw Data/UA/x.csv", "products/ZZ/Reports/UA/r.md",
                                                  "products/ZZ/knowledge-base/actions/asa-autopilot/a.jsonl",
                                                  "scripts/asa_autopilot/__pycache__/run.cpython-312.pyc",
                                                  "config/team-roster.md", "scripts/meta_pull.py",
                                                  "scripts/asa_autopilot/.DS_Store", "scripts/autopilot_core/._run.py",
                                                  "config/.AppleDouble/x"])
        h.check("H7 docs / dữ liệu / báo cáo / KB / .claude / script khác → KHÔNG bẩn", ok["ok"] and not ok["dirty"],
                str(ok))
        bad = config.write_path_state(CODE, dirty=["scripts/asa_autopilot/policy.py", "scripts/autopilot_core/new.py",
                                                   "scripts/uac_autopilot/run.py", "scripts/asa_update.py",
                                                   "scripts/send_email.py", "scripts/lib/overhead.py",
                                                   "config/asa_autopilot.json", "config/autopilot_core.json",
                                                   "config/autopilot_people.json", "config/projects.json",
                                                   "products/ZZ/product-info/ua-campaign-specs/asa_autopilot_control.json",
                                                   "products/YY/product-info/ua-campaign-specs/asa_autopilot_control.json"])
        h.check("H7 mã engine / writer / cấu hình autopilot / projects.json / control của sản phẩm → bẩn (nêu tên)",
                not bad["ok"] and len(bad["dirty"]) == 11 and not any("/YY/" in x for x in bad["dirty"]), str(bad))
        h.check("H7 product_core.json của sản phẩm → bẩn (thuộc mã khoá control)",
                not config.write_path_state(CODE, dirty=["products/ZZ/product-info/ua-campaign-specs/"
                                                         "product_core.json"])["ok"])
        err = config.write_path_state(CODE, repo=Path(fakes.REAL_ROOT).parent / "khong-ton-tai-zz")
        h.check("H7 git status đọc lỗi → ok False + lý do (fail-closed: chỉ phanh/giảm)",
                not err["ok"] and err["error"], str(err))


# ----------------------------------------------------------------------------------------------- H8 (claims thật, remote tạm)
def _git(cwd: Path, *args: str) -> str:
    from autopilot_core import claims as CL
    cp = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, env=CL.git_env(), timeout=120)
    if cp.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} → {cp.returncode}: {(cp.stdout + cp.stderr)[-300:]!r}")
    return (cp.stdout or b"").decode("utf-8", "replace").strip()


def _t_claims_roundtrip(h: Harness, tmp: Path) -> None:
    from asa_autopilot import config, handover as HO, paths
    from autopilot_core import claims as CL, machine as MC
    L = _L()
    if shutil.which("git") is None:
        h.check("H8 cần git (máy không có git — bỏ qua phép thử vòng claims)", False)
        return
    base = tmp / "h8"
    remote, seed, nohooks = base / "remote.git", base / "seed", base / "nohooks"
    for d in (base, nohooks):
        d.mkdir(parents=True, exist_ok=True)
    _git(base, "init", "-q", "--bare", "-b", "main", str(remote))
    _git(base, "init", "-q", "-b", "main", str(seed))
    for k, v in (("user.name", "seed"), ("user.email", "seed@example.test"), ("commit.gpgsign", "false"),
                 ("core.hooksPath", str(nohooks))):
        _git(seed, "config", k, v)
    (seed / "config").mkdir()
    (seed / "config" / "autopilot_core.json").write_text(json.dumps({
        "kill_switch": False, "kill_networks": [], "runner": {"secrets_root": ".secrets", "schedule_tz": "UTC"},
        "claims": {"remote": "origin", "branch": "autopilot-claims", "lease_hours": 48, "heartbeat_hours": 6,
                   "retries": 5}}), encoding="utf-8")
    (seed / "config" / "branch_policy.json").write_text(json.dumps({"machine_state_branches": ["autopilot-claims"]}),
                                                        encoding="utf-8")
    (seed / ".gitignore").write_text(".autopilot-runtime/\nproducts/\n.secrets/\n", encoding="utf-8")
    _git(seed, "add", "-A")
    _git(seed, "commit", "-q", "-m", "seed")
    _git(seed, "remote", "add", "origin", str(remote))
    _git(seed, "push", "-q", "origin", "main")

    def clone(name: str) -> Path:
        d = base / name
        _git(base, "clone", "-q", "-b", "main", str(remote), str(d))
        for k, v in (("user.name", name), ("user.email", f"{name}@example.test"), ("commit.gpgsign", "false"),
                     ("core.hooksPath", str(nohooks))):
            _git(d, "config", k, v)
        return d
    A, B = clone("A"), clone("B")
    key_a = bytes.fromhex("22" * 32)
    with fakes.fake_root(base=A, control=fakes.sample_control(kpi=2.4, budget=1960.0)):
        MC.ensure_machine_config("ZzLead", "zz-a", mailbox_address="zz-a@example.test", root=A)
        b0 = config.load_bundle(CODE, now=NOW)
        hashes = dict(b0.hashes)
        ldir = paths.ledger_dir(CODE, ensure=True)
        L.append(ldir, [L.entry("ACTIVATE", product=CODE, hashes=hashes, handle="ZzOwner", source="t"),
                        L.entry("KILL", product=CODE, reason="DUNG từ thư (máy A)", source="mail")], key=key_a,
                 now=NOW - timedelta(days=3))
        r = CL.claim("ASA", CODE, root=A, now=NOW - timedelta(days=2),
                     mirror_files=HO.mirror_files(CODE, bot_user_ids=[OLD_BOT]))
        h.check("H8 máy A nhận khoá ASA ZZ + đẩy bản sao sổ", r.ok and any("ledger/" in m for m in r.mirror),
                f"{r.action} {r.message} {r.mirror_errors}")
        rel = CL.release("ASA", CODE, reason="gỡ máy A (selftest)", root=A, now=NOW - timedelta(days=1),
                         mirror_files=HO.mirror_files(CODE, bot_user_ids=[OLD_BOT]))
        h.check("H8 máy A gỡ → nhả khoá (đẩy bản sao cuối)", rel.ok and rel.action == "released", rel.message)
    with fakes.fake_root(base=B, control=fakes.sample_control(kpi=2.4, budget=1960.0)):
        MC.ensure_machine_config("ZzOwner", "zz-b", mailbox_address="zz-b@example.test", root=B)
        rb = CL.claim("ASA", CODE, root=B, now=NOW)
        h.check("H8 máy B nhận khoá (A đã nhả); kết quả liệt kê bản sao sổ để nhập",
                rb.ok and any(m.endswith(".jsonl") for m in rb.mirror), f"{rb.action} {rb.message}")
        res = HO.receive(CODE, key=_key(), now=NOW, root=B)
        lines = L.read(paths.ledger_dir(CODE))
        st = L.derive_state(lines, now=NOW)
        b = config.load_bundle(CODE, now=NOW, ledger_state=st, ledger_lines=lines)
        h.check("H8 máy B nhập sổ của A: IMPORT nêu máy A + commit nhánh khoá, chuỗi ký khoá máy B",
                res.ok and res.action == "imported" and lines and lines[0]["event"] == "IMPORT"
                and lines[0]["source"].get("machine_id") == MC.machine_id(A) and len(lines[0]["commit"]) == 40
                and L.verify(lines, _key())[0], res.message)
        h.check("H8 KILL của máy A giữ nguyên trên máy B (bundle OFF) — KILL thắng khi đổi máy",
                st.killed and b.mode == M.Mode.OFF and res.killed, b.mode.value)
        h.check("H8 bot máy A thành bot_user_ids hiệu lực của B (đối soát không coi là người sửa)",
                OLD_BOT in b.policy["global"]["bot_user_ids"]
                and b.policy["global"]["handover"]["former_bot_user_ids"] == [OLD_BOT])
        h.check("H8 không đụng nhánh làm việc của B (plumbing)", _git(B, "status", "--porcelain", "--untracked-files=no")
                == "" and _git(B, "symbolic-ref", "--short", "HEAD") == "main")


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("handover")
    for fn, args in ((_t_mirror_and_import, (h, tmp)), (_t_local_and_kill, (h, tmp)), (_t_bundle, (h, tmp)),
                     (_t_reconcile, (h,)), (_t_write_paths, (h,)), (_t_claims_roundtrip, (h, tmp))):
        try:
            fn(*args)
        except Exception:  # noqa: BLE001
            import traceback
            h.check(f"{fn.__name__} không ném lỗi", False, traceback.format_exc()[-1500:])
    return h.result()
