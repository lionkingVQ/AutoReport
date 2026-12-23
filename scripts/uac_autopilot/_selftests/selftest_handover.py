"""Selftest nhóm `handover` — bàn giao sổ UAC giữa hai máy (D4, nhiều máy 14/11/2026). Chủ: config-ledger (ledger.py).

Hai "máy" = hai gốc giả (fakes.fake_root) với hai khoá HMAC sổ KHÁC nhau; bản sao (mirror) = thư mục tạm chép theo
ledger.mirror_files (đúng bố cục claims.download_mirror tạo ra). Không mạng, không git, không sổ khoá thật.

H1 mirror_files: mọi tháng sổ máy + sổ writer + bản xuất KB của sản phẩm; đường dẫn tương đối gốc repo; không gồm
   .secrets / khoá.
H2 nhập lần đầu (FRESH) trên máy B: dòng IMPORT mở đầu (máy cũ, sha256 + số dòng từng file, không email); mọi sự kiện
   giữ nguyên nội dung + ts; chuỗi ký lại bằng khoá máy B (kiểm được); GIỮ: KILL đang hiệu lực, kích hoạt
   (CONTROL_ACTIVATE), lịch sử thay đổi (cooldown / trần 28 ngày), STRUCT_CREATED, dòng TEST_*, mã đã dùng; phiếu chờ
   duyệt của máy cũ → EXPIRED; sổ writer chép sang.
H3 nhập lại cùng bản sao → UP_TO_DATE (không thêm dòng); máy cũ nhận lại sau khi máy B chạy → CATCH_UP (chỉ phần mới,
   phiếu của B hết hiệu lực trên A, sổ writer nối thêm dòng thiếu).
H4 SAFETY-2: bản sao do máy KHÁC (hoặc không rõ máy) đẩy mà sổ máy này có dòng riêng MỚI hơn → vẫn NHẬP phần thiếu
   (DIVERGED, IMPORT ghi local_newer) — KILL / kích hoạt của máy trước không bao giờ bị bỏ; chỉ bản sao của CHÍNH máy
   này mới LOCAL_NEWER (không ghi gì) — riêng khi bản sao đó đang DỪNG mà sổ cục bộ thiếu dòng KILL → ghi KILL cục bộ +
   ok=False; lệch nhưng cũ hơn → DIVERGED (nối thêm, báo).
H5 bản sao hỏng (prev_hash đứt, khác sản phẩm, có email, lệch manifest) / chuỗi cục bộ hỏng → REFUSED, không ghi gì;
   bản sao không có sổ → NO_MIRROR.
H6 import_from_claims (download tiêm được): tải lỗi → DOWNLOAD_FAILED; tải được → nhập. Sự kiện mới (IMPORT,
   ENGINE_UPDATE, POLICY_UPDATE, SELFCHECK_OK/FAIL) sổ nhận + audit_marks đọc; sự kiện lạ vẫn bị từ chối.
H8 GIT-CLAIMS-6: import_from_claims XOÁ thư mục tải mặc định trước khi tải (file tháng cũ của chủ trước không nằm lại);
   import_mirror chỉ đọc file manifest liệt kê (file tháng lạ trong thư mục bị bỏ qua). imported_seqs = đúng các dòng
   nhập (MAIL-ACTIVATION-1).

Chạy riêng:  python scripts/uac_autopilot/_selftests/selftest_handover.py
"""
from __future__ import annotations

import dataclasses
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import fakes as F  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

UTC = timezone.utc
CODE = F.FAKE_CODE
KA = F.FAKE_SECRET_KEYS["ledger"]                 # khoá sổ của máy A
KB = bytes(reversed(KA))                          # khoá sổ của máy B (khác)
T0 = datetime(2026, 11, 2, 3, 0, tzinfo=UTC)
NOW_B = datetime(2026, 11, 10, 3, 0, tzinfo=UTC)
HASHES = {"control_sha": "c" * 64, "policy_sha": "p" * 64, "engine_sha": "e" * 64, "approvers_sha": "a" * 64}
SRC_A = {"host": "PC-A", "user": "nguoi-a", "machine_id": "m-aaaa", "handle": "ZzOwner", "email": "x@vi.du"}


def _run(now: datetime) -> T.RunContext:
    return T.RunContext(run_id=f"{CODE}-{now:%Y%m%dT%H%M%S}-MAIN", product=CODE, slot=T.RunSlot.MAIN, now=now,
                        as_of=now.date(), is_runner=True, dry_run=False)


def _action(aid: str, *, cid: str = "501", before: Any = 250.0, after: Any = 275.0,
            state: str = "PROPOSED") -> T.Action:
    field = "daily_budget"
    d = T.direction_of(field, before, after)
    p = T.Proposal(product=CODE, customer_id=F.FAKE_ACCOUNT, campaign_id=cid, app_id=F.FAKE_APP, cell=F.CELL_M1,
                   rule_id=T.RuleId.R4_SCALE_BUDGET, field=T.Field(field), before=before, after=after,
                   step_pct=T.step_pct(field, before, after), direction=d, currency=F.FAKE_CURRENCY, evidence={},
                   expectation=None, rollback_condition=None, review_date=None, campaign_name=f"camp {cid}",
                   is_increase=d is T.Direction.UP)
    return T.Action(action_id=aid, proposal=p, classification=T.Classification(T.ActionClass.T1, ["thử"]),
                    state=T.ActionState(state), run_id="r", created_at=T0.isoformat(),
                    expires_at=(T0 + timedelta(days=30)).isoformat())


def _ent(ev: T.LedgerEvent, a: T.Action, now: datetime, **extra: Any) -> dict[str, Any]:
    from uac_autopilot import ledger as L
    return L.action_entry(ev, a, _run(now), HASHES, actor=f"{T.BOT_ACTOR_PREFIX}PC-A", **extra)


def _machine_a_history(L: Any, key: bytes) -> dict[str, str]:
    """Sổ của máy A: kích hoạt, một lệnh tăng ĐÃ chạy (cooldown / trần 28 ngày), một phiếu chờ duyệt, camp máy tạo +
    test, mã đã dùng, KILL đang hiệu lực."""
    from autopilot_core import testing as TS
    t = T0
    L.append(CODE, {"event": "CONTROL_ACTIVATE", "run_id": "r", "actor": "human:ZzOwner",
                    "approval": {"verb": "KICHHOAT", "by": "ZzOwner", "header_sha256": "h" * 64,
                                 "token_sha256": "9" * 64}, **HASHES, "detail": {"commit": "ab" * 20}},
             key=key, now=t)
    done = _action(f"GA-{CODE}-20261102-01")
    L.append_many(CODE, [_ent(T.LedgerEvent.PROPOSED, done, t + timedelta(minutes=1)),
                         _ent(T.LedgerEvent.EXECUTED, done, t + timedelta(minutes=2), state="EXECUTED",
                              readback={"ok": True, "value": 275.0})], key=key, now=t + timedelta(minutes=2))
    pend = _action(f"GA-{CODE}-20261103-01", cid="502", before=300.0, after=330.0, state="PENDING_APPROVAL")
    L.append(CODE, _ent(T.LedgerEvent.PROPOSED, pend, t + timedelta(days=1), state="PENDING_APPROVAL"), key=key,
             now=t + timedelta(days=1))
    tid = f"GA-{CODE}-20261101-9001"
    rec = F.struct_created_record(campaign_id="70002", purpose="test", test_id=tid, cell=F.CELL_M1,
                                  end_date="2026-11-22", daily_budget=400.0)
    L.append(CODE, {"event": "STRUCT_CREATED", "campaign_id": "70002", "detail": rec}, key=key,
             now=t + timedelta(days=1, hours=1))
    plan = {"test_id": tid, "split": "CAMP", "cell": F.CELL_M1, "market": "M1", "budget_daily": 400.0,
            "budget_total": 8400.0, "end_date": "2026-11-22"}
    L.append(CODE, {"event": "TEST_REQUEST", "detail": {"test_id": tid, "product": CODE, "network": "GG",
                                                        "market": "M1", "requester": "ZzLead1", "source": "email",
                                                        "request": {"theme": "quiz"}}},
             key=key, now=t + timedelta(days=1, hours=2))
    L.append(CODE, {"event": "TEST_PLAN", "detail": {"test_id": tid, "plan": plan, "plan_sha256": TS.plan_sha256(plan),
                                                     "confirm_expires_at": "2026-11-06T03:00:00+00:00"}},
             key=key, now=t + timedelta(days=1, hours=3))
    L.append(CODE, {"event": "KILL", "run_id": "r", "actor": "human:ZzLead1", "note": "DUNG qua email",
                    "detail": {"scope": CODE, "source": "email", "by": "ZzLead1"}}, key=key, now=t + timedelta(days=2))
    return {"done": done.action_id, "pending": pend.action_id, "test": tid}


def _writer_rows(n: int) -> list[dict[str, Any]]:
    return [{"event": "RESULT", "outcome": "APPLIED", "field": "daily_budget", "campaign_id": "501",
             "before": 250.0 + i, "after": 275.0 + i, "ts": (T0 + timedelta(minutes=2 + i)).isoformat()}
            for i in range(n)]


def _write_writer_log(L: Any, rows: list[dict[str, Any]]) -> Path:
    d = L.writer_log_dir(CODE)
    d.mkdir(parents=True, exist_ok=True)
    f = d / "2026-11.jsonl"
    f.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows), encoding="utf-8")
    return f


def _copy_mirror(L: Any, dest: Path) -> dict[str, Path]:
    """Chép mirror_files của máy hiện hành vào `dest` (giữ đường dẫn tương đối gốc repo — như download_mirror)."""
    files = L.mirror_files(CODE)
    if dest.exists():
        shutil.rmtree(dest)
    for rel, src in files.items():
        out = dest.joinpath(*rel.split("/"))
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, out)
    return files


def _again(base: Path) -> Any:
    """Bật lại gốc giả đã dựng (máy quay lại) — không dựng lại cây (giữ sổ)."""
    return F.activate_root(F.FakeRoot(root=Path(base), codes=(CODE, F.FAKE_OTHER_CODE)))


def _mirror_ledger_file(L: Any, mirror: Path) -> Path:
    files = sorted(mirror.rglob("ledger/*.jsonl"))
    return files[-1]


# ----------------------------------------------------------------------------- H1 + H2 + H3
def _t_fresh_and_back(h: Harness, tmp: Path) -> None:
    from uac_autopilot import ledger as L
    mirror_a, mirror_b = tmp / "mirror_a", tmp / "mirror_b"
    with F.fake_root(tmp / "A"):
        ids = _machine_a_history(L, KA)
        _write_writer_log(L, _writer_rows(1))
        kb = L.export_sanitized(CODE, "2026-11", key=KA)
        files = _copy_mirror(L, mirror_a)
        rels = sorted(files)
        h.check("H1 mirror_files: sổ máy + sổ writer + bản xuất KB, đường dẫn tương đối gốc repo",
                any(r.endswith("uac-autopilot/ledger/2026-11.jsonl") for r in rels)
                and any(r.endswith("uac-autopilot/writer_log/2026-11.jsonl") for r in rels)
                and any(r.endswith(kb.name) for r in rels) and all(not r.startswith("/") for r in rels), str(rels))
        h.check("H1 mirror_files không gồm .secrets / khoá",
                not any(".secrets" in r or r.endswith(".key") for r in rels))
        a_lines = L.read(CODE)
        st_a = L.load_state(CODE, key=KA, now=NOW_B)
        h.check("H2 (chuẩn bị) sổ A: KILL hiệu lực + kích hoạt + phiếu chờ duyệt",
                st_a.kill.active and bool(st_a.activation)
                and st_a.actions[ids["pending"]].state is T.ActionState.PENDING_APPROVAL, str(st_a.kill))
    with F.fake_root(tmp / "B"):
        h.check("H2 máy B chưa có sổ", L.read(CODE) == [])
        res = L.import_mirror(CODE, mirror_a, key=KB, now=NOW_B, source=SRC_A, commit="cd" * 20,
                              claim_commit="ef" * 20)
        h.check("H2 nhập lần đầu → IMPORTED / FRESH, đủ số dòng", res["ok"] and res["status"] == "IMPORTED"
                and res["mode"] == "FRESH" and res["imported"] == len(a_lines), json.dumps(res)[:400])
        lines = L.read(CODE)
        head = lines[0]
        h.check("H2 dòng đầu = IMPORT (máy cũ, commit, sha256 + số dòng từng file), không email",
                head["event"] == "IMPORT" and head["detail"]["source"] == {k: SRC_A[k] for k in
                                                                            ("host", "user", "machine_id", "handle")}
                and head["detail"]["commit"] == "cd" * 20 and head["detail"]["mode"] == "FRESH"
                and head["detail"]["hmac_verified"] is False
                and all(len(v["sha256"]) == 64 and v["lines"] > 0 for v in head["detail"]["files"].values())
                and "@" not in json.dumps(head), json.dumps(head)[:500])
        ok, bad, why = L.verify_chain(lines, KB)
        h.check("H2 chuỗi ký lại bằng khoá máy B (kiểm được bằng KB, không bằng KA)",
                ok and not L.verify_chain(lines, KA)[0], f"{bad} {why}")
        copies = lines[1:1 + len(a_lines)]
        h.check("H2 giữ nguyên nội dung + ts từng sự kiện (chỉ seq/prev_hash/hash mới)",
                [L._fingerprint(x) for x in copies] == [L._fingerprint(x) for x in a_lines])
        st = L.load_state(CODE, key=KB, now=NOW_B)
        h.check("H2 giữ KILL đang hiệu lực (KILL thắng)", st.chain_ok and st.kill.active and res["kill_active"],
                str(st.kill))
        h.check("H2 giữ kích hoạt (CONTROL_ACTIVATE)", bool(st.activation)
                and st.activation.get("control_sha") == "c" * 64 and st.activated_by == "ZzOwner" and res["activated"])
        h.check("H2 giữ lịch sử thay đổi (ts gốc) → cooldown / trần 28 ngày tính đúng",
                any(c.action_id == ids["done"] and c.ts.startswith("2026-11-02") for c in st.changes),
                str([(c.action_id, c.ts) for c in st.changes]))
        h.check("H2 giữ STRUCT_CREATED + dòng TEST_* + mã đã dùng",
                len(st.struct_created) == 1 and len(st.test_lines) == 2 and "9" * 64 in st.used_tokens)
        h.check("H2 phiếu chờ duyệt của máy cũ → EXPIRED (mã ký khoá máy cũ hết hiệu lực)",
                res["expired"] == [ids["pending"]] and st.actions[ids["pending"]].state is T.ActionState.EXPIRED
                and st.actions[ids["done"]].state is T.ActionState.EXECUTED, str(res["expired"]))
        wl = L.writer_log_dir(CODE) / "2026-11.jsonl"
        h.check("H2 sổ writer chép sang (tháng chưa có)",
                wl.exists() and res["writer_log"]["copied"] == ["2026-11.jsonl"], str(res["writer_log"]))
        n1 = len(L.read(CODE))
        res2 = L.import_mirror(CODE, mirror_a, key=KB, now=NOW_B + timedelta(hours=1), source=SRC_A)
        h.check("H3 nhập lại cùng bản sao → UP_TO_DATE, không thêm dòng, sổ writer không đổi",
                res2["ok"] and res2["status"] == "UP_TO_DATE" and len(L.read(CODE)) == n1
                and res2["writer_log"]["unchanged"] == ["2026-11.jsonl"], json.dumps(res2)[:300])
        # máy B chạy tiếp: TIEPTUC (RESUME) + một phiếu mới + một dòng sổ writer, rồi đẩy bản sao (nhả khoá)
        L.append(CODE, {"event": "RESUME", "run_id": "r", "actor": "human:ZzOwner", "note": "TIEPTUC",
                        "detail": {"scope": CODE, "by": "ZzOwner"}}, key=KB, now=NOW_B + timedelta(hours=2))
        newp = _action(f"GA-{CODE}-20261110-01", cid="503", before=100.0, after=110.0, state="PENDING_APPROVAL")
        L.append(CODE, _ent(T.LedgerEvent.PROPOSED, newp, NOW_B + timedelta(hours=3), state="PENDING_APPROVAL"),
                 key=KB, now=NOW_B + timedelta(hours=3))
        _write_writer_log(L, _writer_rows(2))
        b_count = len(L.read(CODE))
        _copy_mirror(L, mirror_b)
    with _again(tmp / "A"):
        a_before = len(L.read(CODE))
        res3 = L.import_mirror(CODE, mirror_b, key=KA, now=NOW_B + timedelta(days=1),
                               source={"host": "PC-B", "machine_id": "m-bbbb"})
        st = L.load_state(CODE, key=KA, now=NOW_B + timedelta(days=1))
        new_lines = L.read(CODE)[a_before:]
        h.check("H3 máy A nhận lại sau B → CATCH_UP: chỉ nhập phần A chưa có (IMPORT của B, EXPIRED, RESUME, phiếu)",
                res3["ok"] and res3["status"] == "IMPORTED" and res3["mode"] == "CATCH_UP"
                and res3["imported"] == b_count - a_before and new_lines[0]["event"] == "IMPORT",
                json.dumps(res3)[:400])
        h.check("H3 KILL đã gỡ trên B (RESUME) → A cũng hết dừng; phiếu của B hết hiệu lực trên A",
                not st.kill.active and st.actions[f"GA-{CODE}-20261110-01"].state is T.ActionState.EXPIRED
                and st.chain_ok, str(st.kill))
        h.check("H3 sổ writer tháng đã có: NỐI THÊM dòng thiếu (không ghi đè)",
                res3["writer_log"]["appended"] == 1
                and len((L.writer_log_dir(CODE) / "2026-11.jsonl").read_text(encoding="utf-8").splitlines()) == 2,
                str(res3["writer_log"]))


# ----------------------------------------------------------------------------- H4 LOCAL_NEWER / DIVERGED
def _t_local_newer(h: Harness, tmp: Path) -> None:
    from uac_autopilot import ledger as L
    mirror = tmp / "mirror_n"
    with F.fake_root(tmp / "N1"):
        ids = _machine_a_history(L, KA)
        _copy_mirror(L, mirror)
    # SAFETY-2: máy B nhận khoá ngoài `install`, chạy MỘT lượt (dòng riêng MỚI hơn bản sao) rồi mới nhập
    for name, src, mine in (("máy khác", SRC_A, "m-bbbb"), ("không rõ máy", None, "m-bbbb"),
                            ("máy này chưa có machine_id", SRC_A, None)):
        with F.fake_root(tmp / f"N2_{len(name)}_{mine}"):
            L.append(CODE, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "dòng riêng của máy này",
                            "detail": {"p": "P2", "code": "X", "text": "riêng"}}, key=KB, now=NOW_B)
            res = L.import_mirror(CODE, mirror, key=KB, now=NOW_B + timedelta(hours=1), source=src,
                                  my_machine_id=mine)
            st = L.load_state(CODE, key=KB, now=NOW_B + timedelta(hours=1))
            lines = L.read(CODE)
            head = [x for x in lines if x["event"] == "IMPORT"]
            h.check(f"H4 SAFETY-2 bản sao của {name} + sổ máy này có dòng MỚI hơn → VẪN nhập (DIVERGED): KILL + kích "
                    "hoạt của máy trước giữ, phiếu chờ của máy cũ hết hiệu lực, dòng riêng không bị đụng",
                    res["ok"] and res["status"] == "IMPORTED" and res["mode"] == "DIVERGED"
                    and res["kill_active"] and st.kill.active and bool(st.activation) and st.chain_ok
                    and res["expired"] == [ids["pending"]] and lines[0]["note"] == "dòng riêng của máy này"
                    and head and head[0]["detail"]["local_newer"] is True, json.dumps(res)[:300])
    # bản sao của CHÍNH máy này (đẩy trước đó) + sổ cục bộ mới hơn → LOCAL_NEWER, không ghi gì
    mirror_own = tmp / "mirror_own"
    with F.fake_root(tmp / "N4"):
        L.append(CODE, {"event": "CONTROL_ACTIVATE", "run_id": "r", "actor": "human:ZzOwner",
                        "approval": {"verb": "KICHHOAT", "by": "ZzOwner", "header_sha256": "h" * 64,
                                     "token_sha256": "8" * 64}, **HASHES, "detail": {"commit": "ab" * 20}},
                 key=KB, now=T0)
        _copy_mirror(L, mirror_own)
        L.append(CODE, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "mới hơn",
                        "detail": {"p": "P2", "code": "X", "text": "mới"}}, key=KB, now=NOW_B)
    with F.fake_root(tmp / "N5"):
        L.append(CODE, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "mới hơn",
                        "detail": {"p": "P2", "code": "X", "text": "mới"}}, key=KB, now=NOW_B)
        before = L.read(CODE)
        res = L.import_mirror(CODE, mirror_own, key=KB, now=NOW_B + timedelta(hours=1),
                              source={"host": "PC-B", "machine_id": "m-bbbb"}, my_machine_id="m-bbbb")
        h.check("H4 bản sao của CHÍNH máy này + sổ máy mới hơn (không có KILL bị thiếu) → LOCAL_NEWER, không ghi gì",
                res["ok"] and res["status"] == "LOCAL_NEWER" and L.read(CODE) == before, json.dumps(res)[:300])
    with F.fake_root(tmp / "N6"):
        L.append(CODE, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "dòng riêng của máy này",
                        "detail": {"p": "P2", "code": "X", "text": "riêng"}}, key=KB, now=NOW_B)
        res = L.import_mirror(CODE, mirror, key=KB, now=NOW_B + timedelta(hours=1),
                              source={"host": "PC-A", "machine_id": "m-aaaa"}, my_machine_id="m-aaaa")
        st = L.load_state(CODE, key=KB, now=NOW_B + timedelta(hours=1))
        kills = [x for x in L.read(CODE) if x["event"] == "KILL"]
        h.check("H4 SAFETY-2 bản sao của chính máy đang DỪNG mà sổ cục bộ thiếu dòng KILL (không nhập được) → ghi KILL "
                "cục bộ (source import) + ok=False (bên cài dừng trước khi đăng ký lịch)",
                not res["ok"] and res["status"] == "LOCAL_NEWER" and res["kill_active"] and st.kill.active
                and len(kills) == 1 and kills[0]["detail"]["source"] == "import", json.dumps(res)[:300])
    with F.fake_root(tmp / "N3"):
        L.append(CODE, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "dòng cũ riêng",
                        "detail": {"p": "P2", "code": "X", "text": "cũ"}}, key=KB, now=T0 - timedelta(days=1))
        res = L.import_mirror(CODE, mirror, key=KB, now=NOW_B)
        st = L.load_state(CODE, key=KB, now=NOW_B)
        h.check("H4 lệch nhưng dòng riêng CŨ hơn bản sao → DIVERGED: nối thêm (không xoá dòng cũ), báo trong IMPORT",
                res["status"] == "IMPORTED" and res["mode"] == "DIVERGED" and st.chain_ok and st.kill.active
                and L.read(CODE)[0]["note"] == "dòng cũ riêng"
                and any(x["event"] == "IMPORT" and x["detail"]["mode"] == "DIVERGED" for x in L.read(CODE)),
                json.dumps(res)[:300])


# ----------------------------------------------------------------------------- H5 bản sao hỏng
def _t_refused(h: Harness, tmp: Path) -> None:
    from uac_autopilot import ledger as L
    mirror = tmp / "mirror_r"
    with F.fake_root(tmp / "R1"):
        _machine_a_history(L, KA)
        files = _copy_mirror(L, mirror)
        man = {"files": {r: {"sha256": "0" * 64} for r in files if "/ledger/" in r}}
    good = _mirror_ledger_file(L, mirror).read_text(encoding="utf-8")

    def variant(name: str, mutate: Any) -> Path:
        d = tmp / f"mv_{name}"
        if d.exists():
            shutil.rmtree(d)
        shutil.copytree(mirror, d)
        f = _mirror_ledger_file(L, d)
        rows = [json.loads(x) for x in good.splitlines() if x.strip()]
        mutate(rows)
        f.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        return d

    def cut(rows: list) -> None:
        del rows[2]

    def relink(rows: list) -> None:
        rows[2]["prev_hash"] = "1" * 64

    def other_product(rows: list) -> None:
        rows[1]["product"] = F.FAKE_OTHER_CODE

    def email(rows: list) -> None:
        rows[1]["note"] = "gửi tới ai@vi.du"

    def bad_event(rows: list) -> None:
        rows[1]["event"] = "XOA_CAMP"

    with F.fake_root(tmp / "R2"):
        for name, mut, why in (("cut", cut, "không liên tục"), ("relink", relink, "prev_hash"),
                               ("other", other_product, "sản phẩm"), ("email", email, "email"),
                               ("event", bad_event, "sự kiện lạ")):
            res = L.import_mirror(CODE, variant(name, mut), key=KB, now=NOW_B)
            h.check(f"H5 bản sao hỏng ({name}) → REFUSED nêu '{why}', không ghi gì",
                    not res["ok"] and res["status"] == "REFUSED" and why in res["message"] and L.read(CODE) == [],
                    res["message"])
        res = L.import_mirror(CODE, mirror, key=KB, now=NOW_B, manifest=man)
        h.check("H5 lệch sha256 so với manifest → REFUSED", res["status"] == "REFUSED" and "sha256" in res["message"]
                and L.read(CODE) == [], res["message"])
        empty = tmp / "mirror_empty"
        empty.mkdir(exist_ok=True)
        res = L.import_mirror(CODE, empty, key=KB, now=NOW_B)
        h.check("H5 bản sao không có sổ → NO_MIRROR (ok, không ghi)", res["ok"] and res["status"] == "NO_MIRROR"
                and L.read(CODE) == [], json.dumps(res)[:200])
        L.append(CODE, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "x",
                        "detail": {"p": "P2", "code": "X", "text": "x"}}, key=KB, now=T0 - timedelta(days=3))
        res = L.import_mirror(CODE, mirror, key=KA, now=NOW_B)
        h.check("H5 chuỗi sổ CỤC BỘ không kiểm được bằng khoá truyền vào → REFUSED, không ghi",
                res["status"] == "REFUSED" and "máy này" in res["message"] and len(L.read(CODE)) == 1, res["message"])


# ----------------------------------------------------------------------------- H6 tải qua claims + sự kiện mới
def _t_claims_and_events(h: Harness, tmp: Path) -> None:
    from uac_autopilot import ledger as L
    mirror = tmp / "mirror_c"
    with F.fake_root(tmp / "C1"):
        _machine_a_history(L, KA)
        _copy_mirror(L, mirror)
    with F.fake_root(tmp / "C2"):
        def fail_dl(net: str, code: str, dest: Path, *, fetch: bool = True) -> Any:
            return SimpleNamespace(ok=False, message="không tới được remote")
        r0 = L.import_from_claims(CODE, key=KB, now=NOW_B, download=fail_dl)
        h.check("H6 tải bản sao lỗi → DOWNLOAD_FAILED, không ghi", not r0["ok"] and r0["status"] == "DOWNLOAD_FAILED"
                and L.read(CODE) == [], json.dumps(r0)[:200])
        calls: list = []

        def ok_dl(net: str, code: str, dest: Path, *, fetch: bool = True) -> Any:
            calls.append((net, code, Path(dest), fetch))
            shutil.copytree(mirror, dest, dirs_exist_ok=True)
            return SimpleNamespace(ok=True, message="", source={"host": "PC-A", "machine_id": "m-aaaa"},
                                   manifest={"commit": "12" * 20, "files": {}}, commit="34" * 20)
        r1 = L.import_from_claims(CODE, key=KB, now=NOW_B, download=ok_dl)
        head = L.read(CODE)[0] if L.read(CODE) else {}
        h.check("H6 import_from_claims: tải (GG, MÃ) vào .autopilot-runtime/mirror/GG/<MÃ> rồi nhập (commit + nguồn)",
                r1["status"] == "IMPORTED" and calls and calls[0][:2] == ("GG", CODE)
                and calls[0][2].as_posix().endswith(f".autopilot-runtime/mirror/GG/{CODE}")
                and head.get("detail", {}).get("commit") == "12" * 20
                and head.get("detail", {}).get("claim_commit") == "34" * 20, json.dumps(r1)[:300])
        for ev in ("ENGINE_UPDATE", "POLICY_UPDATE", "SELFCHECK_OK", "SELFCHECK_FAIL"):
            L.append(CODE, {"event": ev, "run_id": "r", "actor": "system", "engine_sha": "e" * 64,
                            "policy_sha": "p" * 64, "detail": {"from": "1" * 64, "to": "e" * 64}}, key=KB,
                     now=NOW_B + timedelta(hours=1))
        h.raises("sự kiện lạ vẫn bị từ chối", T.LedgerError, L.append, CODE, {"event": "XOA_CAMP"}, key=KB,
                 now=NOW_B)
        lines = L.read(CODE)
        marks = L.audit_marks(lines)
        st = L.load_state(CODE, key=KB, now=NOW_B + timedelta(hours=2))
        h.check("H6 sự kiện kiểm toán mới ghi được, chuỗi ok, không đổi trạng thái action",
                st.chain_ok and all(L.known_event(e) for e in L.EXTRA_EVENTS)
                and marks.get("SELFCHECK_OK", {}).get("engine_sha") == "e" * 64
                and marks.get("ENGINE_UPDATE", {}).get("detail", {}).get("from") == "1" * 64
                and len(marks["IMPORT"]) == 1, str(marks)[:300])


def _t_reconcile_former_bot(h: Harness, tmp: Path) -> None:
    """H7 (D4): đối soát sau bàn giao — change_event qua API của bot MÁY CŨ khớp dòng ghi đã nhập → không phải người
    sửa, không DỪNG; không khớp → vẫn api_non_bot (DỪNG); bot máy này vẫn đối soát như cũ."""
    from uac_autopilot import reconcile as RC
    from uac_autopilot._selftests import selftest_approvals_exec as AX
    pol, ctl = AX._policy(), AX._control()
    old_bot, new_bot = "bot-may-cu@vi.du", F.FAKE_BOT
    t_exec = NOW_B - timedelta(hours=30)
    t_imp = NOW_B - timedelta(hours=20)
    executed = {"event": "EXECUTED", "product": CODE, "action_id": "GA-ZZ-20261109-01", "campaign_id": "501",
                "field": "daily_budget", "before": 1500.0, "after": 1650.0, "ts": t_exec.isoformat()}
    imp = {"event": "IMPORT", "product": CODE, "ts": t_imp.isoformat(), "detail": {"source": {"host": "PC-A"}}}

    def row(ts: datetime, user: str, amount: float, cid: str = "501") -> T.ChangeEventRow:
        return T.ChangeEventRow(ts=ts, customer_id=F.FAKE_ACCOUNT, campaign_id=cid, resource_type="CAMPAIGN_BUDGET",
                                operation="UPDATE", client_type="GOOGLE_ADS_API", user_hash=T.sha256_hex(user),
                                is_bot=user == new_bot, changed_fields="amount_micros", new_budget=amount)

    def rec(lines: list, evts: list) -> T.ReconcileResult:
        return RC.reconcile(CODE, lines, evts, bot_identities=[new_bot], control=ctl, policy=pol, now=NOW_B)

    ev_old = row(t_exec - timedelta(seconds=30), old_bot, 1650.0)
    r0 = rec([executed], [ev_old])
    h.check("H7 (đối chứng) chưa nhập sổ: bot máy cũ = API lạ → api_non_bot → DỪNG",
            r0.kill and any(m["kind"] == "api_non_bot" for m in r0.mismatches) and not r0.former_bot,
            str([m["kind"] for m in r0.mismatches]))
    r1 = rec([executed, imp], [ev_old])
    h.check("H7 sau IMPORT: change_event bot máy cũ khớp dòng EXECUTED đã nhập → former_bot, KHÔNG dừng, không "
            "'thực thi mà không có change_event'",
            not r1.kill and r1.ok and len(r1.former_bot) == 1 and r1.former_bot[0]["action_id"] == executed["action_id"]
            and not r1.former_bot[0]["after_handover"] and not r1.human_edits,
            str(r1.mismatches) + str(r1.former_bot))
    r2 = rec([executed, imp], [row(t_exec - timedelta(seconds=30), old_bot, 1999.0)])
    h.check("H7 sau IMPORT: API lạ KHÔNG khớp dòng đã nhập (giá trị khác) → vẫn api_non_bot → DỪNG",
            r2.kill and any(m["kind"] == "api_non_bot" for m in r2.mismatches) and not r2.former_bot,
            str([m["kind"] for m in r2.mismatches]))
    t_mine = NOW_B - timedelta(hours=2)
    mine = dict(executed, action_id="GA-ZZ-20261110-01", before=1650.0, after=1700.0, ts=t_mine.isoformat())
    r3 = rec([executed, imp, mine], [ev_old, row(t_mine + timedelta(minutes=1), old_bot, 1700.0)])
    h.check("H7 dòng ghi CỦA MÁY NÀY (sau IMPORT) không ghép với bot máy cũ → api_non_bot (chìa cũ còn ghi = DỪNG)",
            r3.kill and any(m["kind"] == "api_non_bot" for m in r3.mismatches) and len(r3.former_bot) == 1,
            str([m["kind"] for m in r3.mismatches]))
    r4 = rec([executed, imp, mine], [ev_old, row(t_mine + timedelta(minutes=1), new_bot, 1700.0)])
    h.check("H7 bot máy này khớp dòng của mình như cũ; bot máy cũ khớp dòng đã nhập → khớp hết, không dừng",
            not r4.kill and r4.ok and len(r4.former_bot) == 1, str(r4.mismatches))
    ent = RC.ledger_entries(r1, _run(NOW_B))
    h.check("H7 dòng RECONCILE ghi số thay đổi của bot máy cũ (detail.former_bot)",
            ent[0]["detail"].get("former_bot") == 1, str(ent[0]["detail"]))
    # SAFETY-8: thao tác XOÁ (ad / ad group) qua API bằng chìa của máy CŨ, trong cửa sổ quanh dòng đã nhập cùng camp/đòn
    # → KHÔNG BAO GIỜ ghép former_bot: DỪNG + P1 như bot máy này xoá
    ex_text = {"event": "EXECUTED", "product": CODE, "action_id": "GA-ZZ-20261109-02", "campaign_id": "501",
               "field": "text_assets", "before": None, "after": None, "ts": t_exec.isoformat()}
    rm = T.ChangeEventRow(ts=t_exec - timedelta(minutes=20), customer_id=F.FAKE_ACCOUNT, campaign_id="501",
                          resource_type="AD_GROUP_AD", operation="RE" + "MOVE", client_type="GOOGLE_ADS_API",
                          user_hash=T.sha256_hex(old_bot), is_bot=False, changed_fields="")
    r5 = rec([ex_text, imp], [rm])
    h.check("H7 SAFETY-8 bot máy CŨ xoá ad qua API (quanh dòng đã nhập cùng camp/đòn) → bot_remove: DỪNG + P1, KHÔNG "
            "former_bot",
            r5.kill and any(m["kind"] == "bot_remove" and m.get("p") == "P1" and m.get("kill") for m in r5.mismatches)
            and not r5.former_bot, str(r5.mismatches)[:300] + str(r5.former_bot))
    r6 = rec([ex_text, imp], [dataclasses.replace(rm, user_hash=T.sha256_hex(new_bot), is_bot=True)])
    h.check("H7 SAFETY-8 (đối chứng) bot máy này xoá → bot_remove DỪNG như cũ",
            r6.kill and any(m["kind"] == "bot_remove" for m in r6.mismatches), str(r6.mismatches)[:200])


# ----------------------------------------------------------------------------- H8 GIT-CLAIMS-6 + imported_seqs
def _t_stale_mirror(h: Harness, tmp: Path) -> None:
    from uac_autopilot import ledger as L
    mirror = tmp / "mirror_s"
    with F.fake_root(tmp / "S1"):
        _machine_a_history(L, KA)
        files = _copy_mirror(L, mirror)
    led_rel = next(r for r in files if "/ledger/" in r)
    stale_rel = led_rel.rsplit("/", 1)[0] + "/2026-09.jsonl"
    junk = json.dumps({"seq": 1, "ts": "2026-09-01T00:00:00+00:00", "event": "KILL", "product": CODE,
                       "prev_hash": "0" * 64, "hash": "1" * 64}) + "\n"
    with F.fake_root(tmp / "S2") as fr:
        dest = Path(fr.root) / ".autopilot-runtime" / "mirror" / "GG" / CODE
        stale = dest.joinpath(*stale_rel.split("/"))
        stale.parent.mkdir(parents=True, exist_ok=True)
        stale.write_text(junk, encoding="utf-8")        # tháng cũ của chủ trước còn nằm lại trong thư mục tải

        def dl(net: str, code: str, d: Path, *, fetch: bool = True) -> Any:
            shutil.copytree(mirror, d, dirs_exist_ok=True)
            return SimpleNamespace(ok=True, message="", source={"host": "PC-A", "machine_id": "m-aaaa"},
                                   manifest={"commit": "12" * 20, "at": "2026-11-09T00:00:00Z",
                                             "files": {r: {"sha256": ""} for r in files}}, commit="34" * 20)
        r1 = L.import_from_claims(CODE, key=KB, now=NOW_B, download=dl, my_machine_id="m-bbbb")
        head = L.read(CODE)[0] if L.read(CODE) else {}
        h.check("H8 GIT-CLAIMS-6: thư mục tải bản sao được XOÁ trước khi tải — tháng cũ của chủ trước không bị nhập "
                "lẫn (không REFUSED 'hỏng cấu trúc'), IMPORT ghi mirror_at",
                r1["ok"] and r1["status"] == "IMPORTED" and not stale.exists()
                and head.get("detail", {}).get("mirror_at") == "2026-11-09T00:00:00Z", json.dumps(r1)[:300])
    with F.fake_root(tmp / "S3"):
        d2 = tmp / "mirror_s_extra"
        shutil.copytree(mirror, d2, dirs_exist_ok=True)
        x = d2.joinpath(*stale_rel.split("/"))
        x.write_text(junk, encoding="utf-8")
        bad = L.import_mirror(CODE, d2, key=KB, now=NOW_B, source=SRC_A, my_machine_id="m-bbbb")
        r2 = L.import_mirror(CODE, d2, key=KB, now=NOW_B, source=SRC_A, my_machine_id="m-bbbb",
                             manifest={"files": {r: {} for r in files}})
        h.check("H8 (đối chứng) không có manifest liệt kê: file tháng lạ bị đọc lẫn → REFUSED",
                not bad["ok"] and bad["status"] == "REFUSED", json.dumps(bad)[:200])
        lines = L.read(CODE)
        seqs = L.imported_seqs(lines)
        h.check("H8 GIT-CLAIMS-6: import_mirror chỉ đọc file manifest liệt kê (file tháng lạ trong thư mục bỏ qua)",
                r2["ok"] and r2["status"] == "IMPORTED" and r2["imported"] == len(lines) - 1 - len(r2["expired"]),
                json.dumps(r2)[:300])
        h.check("H8 imported_seqs = đúng các dòng nhập ngay sau IMPORT (không gồm IMPORT, không gồm EXPIRED của máy này)",
                seqs == set(range(2, 2 + r2["imported"])), f"{sorted(seqs)} {r2['imported']}")


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("handover", verbose=os.environ.get("UAC_SELFTEST_VERBOSE") == "1")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with F.no_network():
        for name, fn in (("nhập lần đầu + quay lại", _t_fresh_and_back), ("sổ cục bộ mới hơn", _t_local_newer),
                         ("bản sao hỏng", _t_refused), ("tải qua sổ khoá + sự kiện mới", _t_claims_and_events),
                         ("đối soát bot máy cũ (D4)", _t_reconcile_former_bot),
                         ("bản sao cũ trong thư mục tải (GIT-CLAIMS-6)", _t_stale_mirror)):
            h.guarded(name, lambda fn=fn: fn(h, tmp))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    os.environ.setdefault("UAC_SELFTEST_VERBOSE", "1")
    with tempfile.TemporaryDirectory(prefix="uac_handover_") as d:
        r = run(Path(d))
    print(f"handover: {r.passed}/{r.total}")
    for x in r.failures:
        print("  ✗", x)
    sys.exit(0 if r.passed == r.total and r.total else 1)
