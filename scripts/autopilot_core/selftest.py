#!/usr/bin/env python3
"""selftest — lõi dùng chung autopilot_core (offline, không mạng, không đụng sổ/khoá thật).

    python scripts/autopilot_core/selftest.py

Phủ: ngữ pháp DUNG theo network + định tuyến lệnh thư · cấu hình chung (runner KHÔNG còn danh tính máy, khối claims,
công tắc dừng, fail-closed) · sổ lịch một máy (không trùng phút xuyên engine, kể cả giờ QUALITY đọc từ policy thật trên
đĩa) · khoá kéo chung · khuôn bản xuất
chung (phong bì, làm sạch, khung nhìn chung cho cả hai engine) · biên nhận máy canh · xác minh người gửi
(Authentication-Results trên cùng đọc theo RFC 8601: chèn qua ngoặc kép/chú thích, fail tường minh) · lõi không import engine ·
engine_sha của cả hai engine tính file lõi · khối người duyệt/Cc toàn cục approval_people (nạp, fail-closed, dạng băm).
Máy canh / loop tuần / lõi sản phẩm / khả thi KPI / LTV-CAC / đọc ý email / người duyệt chung có selftest riêng
(watchdog.py, loop_job.py, product_core.py, feasibility.py, value.py, nl_intent.py, people.py) và được gọi từ đây.
SPEC v3: lõi cấu trúc / thang ngân sách / test key content (structops.py, budget_ladder.py, testing.py) cũng có selftest
riêng và được gọi từ đây.
Nhiều máy (14/11/2026): cấu hình máy (machine.py), sổ khoá claims trên nhánh autopilot-claims (claims.py — remote bare
TẠM, hai máy giả, đua đồng thời, hook pre-push thật), đăng ký Task Scheduler Interactive (taskreg.py — runner PowerShell
giả), tự làm mới lịch sau pull + 3 hook git (autoupdate.py) cũng có selftest riêng và được gọi từ đây. Module lõi MỚI có
`--selftest` mà chưa nằm trong danh sách cũng được tự tìm và gọi (không bỏ sót module của nhánh làm song song).
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
import threading
import time
from datetime import date
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

from autopilot_core import commands as C  # noqa: E402
from autopilot_core import export as EX  # noqa: E402
from autopilot_core import networks as NET  # noqa: E402
from autopilot_core import receipts as RC  # noqa: E402
from autopilot_core import runner as RN  # noqa: E402
from autopilot_core import schedule as SCH  # noqa: E402
from autopilot_core import settings as CS  # noqa: E402

PKG = Path(__file__).resolve().parent
REPO = _SCRIPTS.parent


class H:
    def __init__(self) -> None:
        self.ok = 0
        self.bad: list[str] = []

    def check(self, label: str, cond: Any, detail: str = "") -> None:
        if cond:
            self.ok += 1
        else:
            self.bad.append(label + (f" — {detail}" if detail else ""))
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))


def t_grammar(h: H) -> None:
    P = NET.parse_stop_args
    h.check("DUNG ZZ → mọi network", P(["ZZ"]) == ("ZZ", None))
    h.check("DUNG ZZ GG → chỉ GG", P(["zz", "gg"]) == ("ZZ", "GG"))
    h.check("DUNG ZZ ASA → chỉ ASA", P(["ZZ", "ASA"]) == ("ZZ", "ASA"))
    h.check("bí danh UAC/GOOGLE → GG, APPLE → ASA", P(["ZZ", "uac"]) == ("ZZ", "GG") and P(["ZZ", "Google"])
            == ("ZZ", "GG") and P(["ZZ", "apple"]) == ("ZZ", "ASA"))
    h.check("DUNG ALL → mọi sản phẩm mọi network", P(["ALL"]) == ("ALL", None))
    h.check("DUNG ALL ASA", P(["ALL", "ASA"]) == ("ALL", "ASA"))
    h.check("DUNG GG (không mã) = ALL GG", P(["GG"]) == ("ALL", "GG"))
    h.check("tên network trùng mã sản phẩm thật → là MÃ", P(["GG"], known_codes=["GG"]) == ("GG", None))
    h.check("chữ thừa / từ thứ hai không phải network → không phải lệnh (ngữ pháp chặt như cũ)",
            P(["ZZ", "vi", "CPI", "cao"]) is None and P(["LAI", "GIUP", "MINH"]) is None and P(["ZZ", "GG", "x"]) is None
            and P(["GG", "ZZ"]) is None)
    K = ["ZZ", "YY"]
    h.check("DUNG <mã trong sổ> + chữ thừa → VẪN DỪNG mọi network (người muốn dừng)",
            P(["ZZ", "vi", "CPI", "cao"], known_codes=K) == ("ZZ", None) and P(["ZZ", "NHE"], known_codes=K)
            == ("ZZ", None) and P(["ALL", "di"], known_codes=K) == ("ALL", None), str(P(["ZZ", "NHE"], known_codes=K)))
    h.check("DUNG <mã> <network> + chữ thừa → chỉ network đó; nhắc 2 network → MỌI network",
            P(["ZZ", "ASA", "vi", "CPI"], known_codes=K) == ("ZZ", "ASA")
            and P(["ZZ", "GG", "va", "ASA"], known_codes=K) == ("ZZ", None))
    h.check("chữ thừa: mã KHÔNG có trong sổ / DUNG HOAN → vẫn không phải lệnh",
            P(["LAI", "GIUP", "MINH"], known_codes=K) is None and P(["ZZ", "vi", "x"], known_codes=K, allow_all=False)
            is None and P(["XX", "nhe"], known_codes=K) is None)
    h.check("DUNG HOAN ALL bị từ chối", P(["ALL"], allow_all=False) is None and P(["GG"], allow_all=False) is None)
    h.check("đích rỗng / sai dạng → None", P([]) is None and P(["ZZ-1"]) is None)
    A = NET.stop_applies
    h.check("stop_applies: DUNG ZZ dừng cả GG và ASA của ZZ", A("GG", "ZZ", "ZZ", None) and A("ASA", "ZZ", "ZZ", None))
    h.check("stop_applies: DUNG ZZ ASA không dừng GG", A("ASA", "ZZ", "ZZ", "ASA") and not A("GG", "ZZ", "ZZ", "ASA"))
    h.check("stop_applies: DUNG ALL GG dừng GG mọi sản phẩm, không ASA",
            A("GG", "YY", "ALL", "GG") and not A("ASA", "YY", "ALL", "GG"))
    h.check("stop_applies: DUNG YY không dừng ZZ", not A("GG", "ZZ", "YY", None))
    h.check("mã hành động → network", NET.action_network("GA-ZZ-20261110-01") == "GG"
            and NET.action_network("AS-ZZ-20261110-15") == "ASA" and NET.action_network("XX-1") is None)
    h.check("tag luồng → network", NET.thread_network("Re: [UAC-DUYET] ZZ") == "GG"
            and NET.thread_network("RE: [ASA-TIEPTUC] Zeta (ZZ)") == "ASA" and NET.thread_network("Báo cáo") is None)
    cf = NET.command_for
    h.check("định tuyến: DUNG luôn xét ở mọi engine, bất kể luồng",
            cf("GG", "DUNG", subject="Re: [ASA-CANH-BAO]") and cf("ASA", "DUNG HOAN", subject="Re: [UAC-DUYET]"))
    h.check("định tuyến: DUYET AS-… chỉ ASA, GA-… chỉ GG (kể cả sai luồng)",
            cf("ASA", "DUYET", target="AS-ZZ-20261110-01") and not cf("GG", "DUYET", target="AS-ZZ-20261110-01")
            and cf("GG", "DUYET", target="GA-ZZ-20261110-01", subject="Re: [ASA-DUYET]"))
    h.check("định tuyến: TIEPTUC trên luồng [ASA-…] chỉ ASA; thư mới (không tag) cả hai",
            cf("ASA", "TIEPTUC", target="ZZ", subject="Re: [ASA-TIEPTUC] Zeta")
            and not cf("GG", "TIEPTUC", target="ZZ", subject="Re: [ASA-TIEPTUC] Zeta")
            and cf("GG", "KICHHOAT", target="ZZ", subject="") and cf("ASA", "KICHHOAT", target="ZZ", subject=""))
    # bộ đọc thư dùng chung (ASA dùng trực tiếp) nhận network
    cmds = C.parse_commands("DUNG ZZ ASA\nDUNG HOAN ZZ GG\nDUNG ALL\nDUNG ZZ\nDUNG ZZ vi CPI cao\nDUNG YY\n")
    h.check("commands.parse_commands đọc network (dòng chữ thừa bị bỏ qua, đọc tiếp dòng sau — như UAC)",
            [(c.verb, c.args, c.network) for c in cmds] == [("DUNG", ["ZZ"], "ASA"), ("DUNG HOAN", ["ZZ"], "GG"),
                                                           ("DUNG", ["ALL"], None), ("DUNG", ["ZZ"], None),
                                                           ("DUNG", ["YY"], None)],
            str([(c.verb, c.args, c.network) for c in cmds]))
    h.check("commands: DUNG HOAN ALL không phải lệnh", C.parse_commands("DUNG HOAN ALL") == [])
    # F1: lời chào / câu thường đầu thư, gạch đầu dòng, đánh số → DUNG vẫn được đọc (cùng bộ quét dòng với UAC)
    def stops(body: str, **kw: Any) -> list:
        return [(c.verb, c.args, c.network) for c in C.parse_commands(body, **kw) if c.verb.startswith("DUNG")]
    for body in ("Chào anh,\nDUNG ZZ", "Anh ơi dừng gấp\nDUNG ZZ", "- DUNG ZZ", "1. DUNG ZZ", "**DUNG ZZ**",
                 "• Dừng ZZ", "DUNG: ZZ"):
        h.check(f"commands F1: {body!r} → DUNG ZZ", stops(body) == [("DUNG", ["ZZ"], None)], str(stops(body)))
    h.check("commands F1: câu thường không thành lệnh", C.parse_commands("Dừng lại giúp mình nhé\nCảm ơn") == [])
    # F5: trần max_commands KHÔNG nuốt lệnh dừng ở cuối thư
    many = "\n".join(f"DUYET GA-ZZ-20261110-0{i} ABCDEFGHJK" for i in range(1, 7)) + "\nDUNG ZZ"
    got = C.parse_commands(many, max_commands=5)
    h.check("commands F5: 6 dòng DUYET + DUNG → 5 DUYET + DUNG (DUNG không tính vào trần)",
            [c.verb for c in got] == ["DUYET"] * 5 + ["DUNG"], str([c.verb for c in got]))
    # F2: tên network đứng một mình, mọi dạng chữ = DUNG ALL <network>
    for body, net in (("Dừng GG", "GG"), ("dung gg", "GG"), ("dung asa", "ASA"), ("DỪNG APPLE", "ASA")):
        h.check(f"commands F2: {body!r} → DUNG ALL {net}", stops(body) == [("DUNG", ["ALL"], net)], str(stops(body)))
    # F7: mã sản phẩm thật trùng tên network → là MÃ khi bên gọi truyền known_codes
    h.check("commands F7: known_codes={'GG'} → 'DUNG GG' = DUNG GG (mã), không phải ALL GG",
            stops("DUNG GG", known_codes={"GG"}) == [("DUNG", ["GG"], None)]
            and stops("DUNG GG") == [("DUNG", ["ALL"], "GG")], str(stops("DUNG GG", known_codes={"GG"})))
    h.check("enabled_networks theo cờ projects.json",
            NET.enabled_networks({"google_uac_autopilot": True, "asa_autopilot": True}) == ["GG", "ASA"]
            and NET.enabled_networks({"asa_autopilot": "true"}) == [])


def _write_core(root: Path, data: Any) -> None:
    (root / "config").mkdir(parents=True, exist_ok=True)
    (root / "config" / "autopilot_core.json").write_text(data if isinstance(data, str) else json.dumps(data),
                                                         encoding="utf-8")


GOOD_CORE = {"kill_switch": False, "kill_networks": [], "runner": {"secrets_root": ".secrets", "schedule_tz": "UTC"},
             "claims": {"remote": "origin", "branch": "autopilot-claims", "lease_hours": 48, "heartbeat_hours": 6,
                        "retries": 5}}


def t_settings(h: H) -> None:
    good = json.loads(json.dumps(GOOD_CORE))
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        h.check("không có file chung → None (engine giữ khai báo riêng)", CS.load(root) is None
                and CS.network_killed(root, "GG") == (False, ""))
        h.check("không có file chung → claims mặc định, không lỗi", CS.claims_config(root)["error"] == ""
                and CS.claims_config(root)["branch"] == "autopilot-claims")
        _write_core(root, good)
        s = CS.load(root)
        h.check("file tốt: runner {secrets_root, schedule_tz} + claims + không dừng",
                s.ok and s.runner == {"secrets_root": ".secrets", "schedule_tz": "UTC"} and not s.warnings
                and s.claims == {"remote": "origin", "branch": "autopilot-claims", "lease_hours": 48.0,
                                 "heartbeat_hours": 6.0, "retries": 5}
                and s.killed("GG") == (False, "") and s.killed("ASA") == (False, ""), str(s.claims))
        h.check("không còn danh tính runner cố định: runner_host/runner_user rỗng, runner_block host/user rỗng",
                s.runner_host == "" and s.runner_user == "" and CS.runner_block(root)["host"] == ""
                and CS.runner_block(root)["user"] == "")
        _write_core(root, {**good, "runner": {**good["runner"], "host": "ADMIN-PC", "user": "uacrunner",
                                              "worktree": "D:/x"}})
        s = CS.load(root)
        h.check("file cũ còn host/user/worktree → vẫn hợp lệ, BỎ QUA + nhắc (warnings), không thành runner",
                s.ok and s.warnings and "host" not in s.runner and s.runner_host == "", str(s.warnings))
        g2 = dict(good)
        g2.pop("claims")
        _write_core(root, g2)
        h.check("thiếu khối claims → mặc định", CS.load(root).ok and CS.claims_config(root)["lease_hours"] == 48.0
                and CS.claims_config(root)["error"] == "")
        _write_core(root, {**good, "kill_networks": ["asa"]})
        h.check("kill_networks [ASA] → chỉ ASA dừng", CS.network_killed(root, "ASA")[0]
                and not CS.network_killed(root, "GG")[0])
        _write_core(root, {**good, "kill_switch": True})
        h.check("kill_switch → mọi network dừng", CS.network_killed(root, "GG")[0] and CS.network_killed(root, "ASA")[0])
        cl = good["claims"]
        for bad, why in (("{hỏng", "JSON hỏng"), ({**good, "kill_switch": "no"}, "kill_switch sai kiểu"),
                         ({**good, "kill_networks": ["META"]}, "network lạ"),
                         ({**good, "runner": {**good["runner"], "secrets_root": "../x"}}, "secrets_root ra ngoài"),
                         ({**good, "claims": {**cl, "lease_hours": 0}}, "lease_hours = 0"),
                         ({**good, "claims": {**cl, "heartbeat_hours": 48}}, "nhịp tim ≥ hạn khoá"),
                         ({**good, "claims": {**cl, "branch": "main"}}, "nhánh khoá = main"),
                         ({**good, "claims": {**cl, "retries": 0}}, "retries = 0"),
                         ({**good, "claims": "autopilot-claims"}, "claims không phải object")):
            _write_core(root, bad)
            s = CS.load(root)
            h.check(f"fail-closed ({why}): đang dừng + không máy nào nhận/giữ khoá", s is not None and not s.ok
                    and s.killed("GG")[0] and s.runner_host == "" and CS.runner_block(root)["user"] == ""
                    and CS.claims_config(root)["error"], str(s and s.errors))
        _write_core(root, good)
        h.check("install_root: máy chưa cài → gốc repo", CS.install_root(root) == root)
        from autopilot_core import machine as MC
        wt = root / "wt"
        wt.mkdir()
        try:
            MC.ensure_machine_config(worktree=str(wt), root=root)
            refused = False
        except ValueError:
            refused = True
        MC.ensure_machine_config(handle="ZzAlpha", root=root)
        h.check("install_root = LUÔN gốc repo nơi chạy install (GIT-CLAIMS-5: bỏ worktree khác gốc — installed.json, "
                "hook sau pull, sổ máy ở một chỗ); --worktree bị từ chối", refused and CS.install_root(root) == root)
    real = CS.load(REPO)
    raw_real = json.loads((REPO / "config" / "autopilot_core.json").read_text(encoding="utf-8"))
    h.check("config/autopilot_core.json thật hợp lệ, không dừng, không còn host/user/worktree, có khối claims",
            real is not None and real.ok and not real.kill_switch and not real.warnings
            and not set(raw_real.get("runner") or {}) & {"host", "user", "worktree"}
            and (raw_real.get("claims") or {}).get("branch") == "autopilot-claims"
            and (raw_real.get("claims") or {}).get("_doc"), str(real and real.errors))
    for name in ("uac_autopilot.json", "asa_autopilot.json"):
        raw = json.loads((REPO / "config" / name).read_text(encoding="utf-8"))
        g = raw.get("global") or {}
        h.check(f"config/{name}: không còn khai runner riêng (một nguồn: autopilot_core.json)",
                "runner_host" not in g and "runner_user" not in g and "runner" not in g, str(list(g)))


def t_people(h: H) -> None:
    """Khối approval_people của config/autopilot_core.json: nạp dạng chuẩn, sai = fail-closed, thiếu = rỗng."""
    from autopilot_core import people as PE
    good = json.loads(json.dumps(GOOD_CORE))
    blk = {"_doc": "x", "super_approvers": ["ZzBoss", "ZzBoss"], "always_cc": ["ZzCc", "ZzBoss"]}
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        h.check("approval_people: không có file chung → None (engine giữ mã băm như cũ)", CS.approval_people(root) is None)
        _write_core(root, good)
        s = CS.load(root)
        h.check("approval_people: file không khai khối → hợp lệ, khối rỗng",
                s.ok and s.approval_people == PE.empty() and CS.approval_people(root) == PE.empty(), str(s.errors))
        _write_core(root, {**good, "approval_people": blk})
        s = CS.load(root)
        want = {"super_approvers": ["ZzBoss"], "always_cc": ["ZzBoss", "ZzCc"]}
        h.check("approval_people: khối tốt → dạng chuẩn (sắp xếp, bỏ trùng, bỏ _doc)",
                s.ok and s.approval_people == want and CS.approval_people(root) == want, str(s.approval_people))
        got = CS.approval_people(root)
        got["always_cc"].append("ZzKhac")
        h.check("approval_people(): trả bản sao (bên gọi sửa không đụng bản nạp)", CS.approval_people(root) == want)
        _write_core(root, {**good, "approval_people": {"always_cc": ["ZzBoss"], "super_approvers": ["ZzBoss"]}})
        h.check("approval_people: đổi thứ tự / bỏ trùng → CÙNG dạng chuẩn (mã băm ổn định)",
                CS.approval_people(root) == {"super_approvers": ["ZzBoss"], "always_cc": ["ZzBoss"]})
        for bad, why in (({"super_approvers": "ZzBoss"}, "chuỗi thay danh sách"), ({"always_cc": ["1x"]}, "handle sai"),
                         ({"approvers": ["ZzBoss"]}, "khoá lạ"), ([], "không phải object")):
            _write_core(root, {**good, "approval_people": bad})
            s = CS.load(root)
            h.check(f"approval_people sai ({why}) → fail-closed: mọi network dừng, không runner, khối rỗng",
                    s is not None and not s.ok and s.killed("GG")[0] and s.killed("ASA")[0] and s.runner_host == ""
                    and s.approval_people == PE.empty() and CS.approval_people(root) == PE.empty()
                    and any("approval_people" in e for e in s.errors), str(s and s.errors))
        _write_core(root, {**good, "kill_switch": True, "approval_people": blk})
        h.check("approval_people không đổi theo công tắc dừng (dừng khẩn không đổi mã băm)", CS.approval_people(root) == want)
        from autopilot_core import activation as A
        pol, ctl, eng = root / "p.json", root / "c.json", root / "e.py"
        for f in (pol, ctl, eng):
            f.write_text("x", encoding="utf-8")

        def hp(ppl: Any) -> str:
            return A.compute_hashes(control_path=ctl, policy_path=pol, engine_paths=[eng], approvers_path=None,
                                    policy_extra={"runner": {"host": "H1"}, "approval_people": ppl})["policy"]
        h.check("mã băm policy (policy_extra): thêm người duyệt/Cc toàn cục → đổi; cùng dạng chuẩn → không đổi",
                hp(want) != hp(PE.empty()) and hp(want) != hp(PE.normalized({**blk, "always_cc": ["ZzCc"]}))
                and hp(want) == hp(PE.normalized({"always_cc": ["ZzCc", "ZzBoss", "ZzCc"], "super_approvers": ["ZzBoss"]})))
    real = CS.load(REPO)
    rp = real.approval_people if real is not None else {}
    h.check("config/autopilot_core.json thật: khối approval_people hợp lệ, có người duyệt toàn cục + người luôn Cc",
            real is not None and real.ok and rp.get("super_approvers") and rp.get("always_cc"), str(real and real.errors))
    raw = json.loads((REPO / "config" / "autopilot_core.json").read_text(encoding="utf-8"))
    h.check("config/autopilot_core.json thật: khối có _doc", bool((raw.get("approval_people") or {}).get("_doc")))
    types_src = (_SCRIPTS / "uac_autopilot" / "types.py").read_text(encoding="utf-8")
    h.check("people.HANDLE_RE trùng uac_autopilot.types.HANDLE_RE (không lệch dạng handle giữa lõi và engine)",
            f'HANDLE_RE = re.compile(r"{PE.HANDLE_RE.pattern}")' in types_src)


def t_schedule(h: H) -> None:
    plan = SCH.runner_plan(REPO)
    clash = SCH.collisions(plan)
    h.check("lịch runner THẬT (giờ QUALITY theo policy trên đĩa): không job nào của HAI engine cùng phút", clash == [],
            "; ".join(clash[:5]))
    h.check("lịch gốc (không policy): không trùng phút xuyên engine", SCH.collisions(SCH.runner_plan(overrides={})) == [])
    h.check("ASA: không trùng phút ngay trong engine", SCH.collisions(plan, scope="engine:ASA") == [],
            "; ".join(SCH.collisions(plan, scope="engine:ASA")[:4]))
    known_gg = SCH.collisions(plan, scope="engine:GG")
    h.check("UAC: trùng trong engine chỉ là POLL với lượt slot sẵn có (khoá sổ tuần tự hoá), không job tuần nào",
            known_gg and all("GG.POLL" in x for x in known_gg)
            and not any(w in x for x in known_gg for w in ("QUALITY", "ASSETS", "EXPORT", "DIGEST", "LOOP")),
            "; ".join(known_gg[:4]))
    h.check("check_runner_plan của lịch thật: sạch cho cả hai engine",
            SCH.check_runner_plan(REPO, network="GG") == [] and SCH.check_runner_plan(REPO, network="ASA") == [])
    ov = SCH.policy_overrides(REPO)
    h.check("đọc được giờ QUALITY của cả hai policy", ov.get("GG") and ov.get("ASA"), str(ov))
    gg = {j["name"]: j for j in plan["GG"]}
    asa = {j["name"]: j for j in plan["ASA"]}
    h.check("MAIN lệch phút: UAC 10:00, ASA 10:05 (+20/+60)", gg["MAIN"]["times"] == ["10:00", "10:20", "11:00"]
            and asa["MAIN"]["times"] == ["10:05", "10:25", "11:05"])
    h.check("POLL lệch phút: UAC :00/:30, ASA :10/:40",
            all(t[-2:] in ("00", "30") for t in SCH.times_of(gg["POLL"]))
            and all(t[-2:] in ("10", "40") for t in SCH.times_of(asa["POLL"])))
    starts = SCH.pull_starts(plan)
    seen: dict[tuple[str, str], str] = {}
    dup = []
    for d, t, who in starts:
        if (d, t) in seen and seen[(d, t)].split(".")[0] != who.split(".")[0]:
            dup.append(f"{d} {t} {seen[(d, t)]}/{who}")
        seen[(d, t)] = who
    h.check("không hai job KÉO của hai engine bắt đầu cùng phút", dup == [], str(dup))
    h.check("mọi job kéo có khai pull (MAIN/QUALITY cả hai engine, ASSETS của UAC)",
            {w for _, _, w in starts} == {"GG.MAIN", "GG.QUALITY", "GG.ASSETS", "ASA.MAIN", "ASA.QUALITY_WEEKLY"})
    h.check("LOOP tuần của cả hai engine: thứ Hai, sau EXPORT, gọi loop_job.py",
            gg["LOOP"]["weekday"] == asa["LOOP"]["weekday"] == "Monday" and gg["LOOP"]["script"] == SCH.LOOP_SCRIPT
            and asa["LOOP"]["args"] == ["--network", "ASA"] and gg["LOOP"]["times"][0] > gg["EXPORT"]["times"][0]
            and asa["LOOP"]["times"][0] > asa["EXPORT"]["times"][0])
    bad = SCH.check_runner_plan(REPO, network="ASA", quality=("Thursday", "13:30"))
    h.check("phát hiện trùng: QUALITY của ASA đặt 13:30 thứ Năm trùng REFRESH/POLL của UAC",
            any("13:30" in x and "GG.REFRESH" in x and "ASA.QUALITY_WEEKLY" in x for x in bad), str(bad[:3]))
    bad2 = SCH.check_runner_plan(REPO, network="GG", quality=("Thursday", "13:35"))
    h.check("phát hiện trùng: UAC đổi QUALITY sang 13:35 trùng QUALITY của ASA", any("13:35" in x for x in bad2))
    h.check("task_name giữ tên cũ của từng engine", SCH.task_name("GG", "ZZ", "MAIN") == "UAC Autopilot ZZ MAIN"
            and SCH.task_name("ASA", "ZZ", "POLL") == "ASA-Autopilot-ZZ-POLL")


def t_pull_lock(h: H) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        with RN.pull_lock(root, owner="A"):
            h.check("khoá kéo nằm trong .autopilot-runtime/", RN.pull_lock_path(root).exists()
                    and RN.pull_lock_path(root).parent.name == ".autopilot-runtime")
            got: dict[str, Any] = {}

            def other():
                try:
                    with RN.pull_lock(root, owner="B", timeout=0.3):
                        got["b"] = "lấy được"
                except RN.LockTimeout:
                    got["b"] = "timeout"
            th = threading.Thread(target=other)
            th.start()
            th.join(5)
            h.check("engine thứ hai CHỜ rồi hết hạn khi khoá đang giữ", got.get("b") == "timeout", str(got))
        t0 = time.monotonic()
        with RN.pull_lock(root, owner="B", timeout=2):
            pass
        h.check("nhả khoá → lượt sau lấy ngay", time.monotonic() - t0 < 1.5)
    gi = (REPO / ".gitignore").read_text(encoding="utf-8")
    h.check(".autopilot-runtime/ nằm trong .gitignore (không làm bẩn worktree runner)", ".autopilot-runtime/" in gi)


def t_export(h: H) -> None:
    gg = {"seq": 7, "ts": "2026-11-09T03:01:00+00:00", "event": "EXECUTED", "product": "ZZ",
          "action_id": "GA-ZZ-20261109-01", "rule_id": "R6_PULL_TO_CAP", "campaign_id": "501", "field": "daily_budget",
          "before": 100.0, "after": 120.0, "direction": "UP", "parent_id": None,
          "approval": {"verb": "DUYET", "by": "ZzLead1", "token_sha256": "ab" * 32}}
    asa = {"seq": 3, "ts": "2026-11-09T03:06:00+00:00", "event": "EXECUTED", "product": "ZZ",
           "action_id": "AS-ZZ-20261109-02", "hash": "f" * 64, "note": "duyệt bởi lead@example.test",
           "action": {"action_id": "AS-ZZ-20261109-02", "rule_id": "R5_SCALE", "entity_key": "K:9", "field": "bid",
                      "before": 1.0, "after": 1.1, "direction": "UP", "parent_action_id": None}}
    out_g, out_a = EX.envelope([gg], "GG"), EX.envelope([asa], "ASA")
    h.check("phong bì chung: export_schema + network", out_g[0]["export_schema"] == EX.EXPORT_SCHEMA
            and out_g[0]["network"] == "GG" and out_a[0]["network"] == "ASA")
    h.check("làm sạch: bỏ token_sha256/hash, che email", "token_sha256" not in json.dumps(out_g)
            and "hash" not in out_a[0] and "<email>" in out_a[0]["note"] and "@" not in json.dumps(out_a))
    try:
        EX.assert_clean([{"x": "DUYET GA-ZZ-20261109-01 ABCDEFGHJK"}])
        h.check("assert_clean bắt mã lệnh còn sót", False)
    except ValueError:
        h.check("assert_clean bắt mã lệnh còn sót", True)
    ng, na = EX.normalize(out_g[0]), EX.normalize(out_a[0])
    h.check("khung nhìn chung: cùng bộ khoá cho hai engine", set(ng) == set(na))
    h.check("khung nhìn chung: đúng giá trị",
            (ng["entity"], ng["field"], ng["before"], ng["after"], ng["rule_id"]) == ("501", "daily_budget", 100.0,
                                                                                    120.0, "R6_PULL_TO_CAP")
            and (na["entity"], na["field"], na["after"], na["rule_id"]) == ("K:9", "bid", 1.1, "R5_SCALE"))
    h.check("tên file chung", EX.file_name("ZZ", "GG", "2026-11") == "ZZ_uac-autopilot-ledger_2026-11.jsonl"
            and EX.file_name("ZZ", "ASA", "2026-W45") == "ZZ_asa-autopilot-ledger_2026-W45.jsonl"
            and EX.parse_file_name("ZZ_asa-autopilot-ledger_2026-W45.jsonl")["network"] == "ASA")
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        EX.write_jsonl(d / EX.file_name("ZZ", "ASA", "2026-W45"), out_a + [{**out_a[0], "product": "YY"}])
        (d / EX.file_name("ZZ", "ASA", "2026-W46")).write_text("{hỏng\n", encoding="utf-8")
        EX.write_jsonl(d / EX.file_name("ZZ", "GG", "2026-11"), out_g)
        st: dict = {}
        rows = list(EX.iter_export(d, "ZZ", "ASA", st))
        h.check("iter_export: đúng engine, bỏ dòng sản phẩm khác + dòng hỏng, đếm",
                len(rows) == 1 and st == {"files": 2, "lines": 1, "bad_lines": 1, "foreign_lines": 1}, str(st))


def t_receipts(h: H) -> None:
    s, body = RC.receipt("ASA", "zz", "QUALITY", date(2026, 11, 12))
    h.check("biên nhận: tiêu đề máy-đọc", s == "[AUTOPILOT-NHIP] ZZ ASA QUALITY 2026-11-12" and RC.is_receipt(s)
            and RC.parse("Fwd: " + s) == {"code": "ZZ", "network": "ASA", "kind": "QUALITY", "day": "2026-11-12"})
    bot = "ZZ Bot <bot@example.test>"
    h.check("is_receipt chặt: tiêu đề phải MỞ ĐẦU bằng TAG ('Re:'/'Fwd:'/chèn giữa → thư người, không phải biên nhận)",
            RC.is_receipt("  " + s) and not RC.is_receipt("Re: " + s) and not RC.is_receipt("Fwd: khẩn " + s.lower())
            and not RC.is_receipt("DUNG ZZ " + s) and not RC.is_receipt(None))
    h.check("is_receipt chặt: biết hộp thư bot → người gửi phải là bot (thiếu người gửi → không phải biên nhận); "
            "không biết hộp thư bot → chỉ xét tiêu đề",
            RC.is_receipt(s, sender="BOT@example.test", bot_addrs=bot)
            and RC.is_receipt(s, sender="Bot <bot@example.test>", bot_addrs=["x@example.test", bot])
            and not RC.is_receipt(s, sender="lead@example.test", bot_addrs=[bot])
            and not RC.is_receipt(s, sender=None, bot_addrs=[bot])
            and RC.is_receipt(s, sender="lead@example.test", bot_addrs=[]) and RC.is_receipt(s, sender="x", bot_addrs=None))
    h.check("biên nhận: thân không có ngữ pháp duyệt", not re.search(r"\b(DUYET|DUNG|TIEPTUC|KICHHOAT|HOAN|VETO)\b",
                                                                      body.upper().replace("Đ", "D")))
    try:
        import send_email as SE
        h.check("send_email không coi biên nhận là thư duyệt", SE.find_approval_grammar(subject=s, text=body) == [])
    except Exception as e:  # noqa: BLE001
        h.check("nạp send_email", False, str(e))


def _company_domains() -> list[str]:
    """Domain công ty THẬT (config/asa_autopilot.json → global.company_domains) — đọc lúc chạy, không gõ cứng."""
    try:
        doms = json.loads((REPO / "config" / "asa_autopilot.json").read_text(encoding="utf-8"))["global"]["company_domains"]
        return [str(d).strip().lower() for d in doms if str(d).strip()]
    except Exception:  # noqa: BLE001
        return []


def _gmail_ar(dom: str, *, local: str = "boss", dkim_d: str = "", dmarc: str = "pass") -> str:
    """Authentication-Results đúng dạng Gmail/Workspace gắn cho thư trả lời trực tiếp (gập dòng như Gmail API trả về)."""
    dk = dkim_d or dom
    return (f"mx.google.com;\r\n       dkim=pass header.i=@{dk} header.s=google header.b=Ab+/Cd12;\r\n"
            f"       spf=pass (google.com: domain of {local}@{dom} designates 209.85.220.41 as permitted sender) "
            f"smtp.mailfrom={local}@{dom};\r\n       dmarc={dmarc} (p=NONE sp=NONE dis=NONE) header.from={dom}")


def t_sender_auth(h: H) -> None:
    """S3: xác minh người gửi đọc Authentication-Results TRÊN CÙNG theo ngữ pháp RFC 8601 — không bị 'dkim=pass
    header.d=<domain công ty>' chèn qua phần local của địa chỉ phong bì / chú thích; fail tường minh = từ chối."""
    dom = "example.test"
    appr = {"approvers": {"Boss": {"emails": [f"boss@{dom}"], "tier": "OWNER", "products": ["ALL"]},
                          "Lead": {"emails": [f"lead@{dom}"], "tier": "LEADER", "products": ["ZZ"]}}}

    def vs(auth: Any, *, frm: str = f"Boss <boss@{dom}>", tier: Any = "OWNER", headers: Any = None,
           domains: Any = None) -> tuple:
        m = C.InboundMail(from_addr=frm, subject="Re: [ASA-DUYET]", text="DUNG ZZ", headers=headers or {},
                          auth_results=auth)
        return C.verify_sender(m, appr, domains=domains or [dom], need_tier=tier, product="ZZ",
                               bot_mailbox=f"bot@{dom}")

    legit = _gmail_ar(dom)
    ok, hd, why = vs(legit)
    h.check("S3 thư Workspace thật (dkim header.i=@domain, spf, dmarc p=NONE, gập dòng) → hợp lệ",
            ok and hd == "Boss", why)
    h.check("S3 thư thật cũng qua cho DUNG (need_tier None)", vs(legit, tier=None)[0])
    ok_g, _, why_g = vs(_gmail_ar(dom, dkim_d="example-test.20230601.gappssmtp.com"))
    h.check("S3 DKIM chỉ của gappssmtp (không căn chỉnh) nhưng dmarc=pass header.from đúng → hợp lệ", ok_g, why_g)
    reals = _company_domains()
    h.check("S3 domain công ty thật đọc được từ config/asa_autopilot.json", bool(reals), str(reals))
    for real in reals:
        appr_r = {"approvers": {"Boss": {"emails": [f"boss@{real}"], "tier": "OWNER", "products": ["ALL"]}}}
        m = C.InboundMail(from_addr=f"boss@{real}", text="DUNG ZZ", auth_results=_gmail_ar(real))
        r = C.verify_sender(m, appr_r, domains=reals, need_tier="OWNER", product="ZZ", bot_mailbox=None)
        h.check(f"S3 thư Google Workspace thật từ {real} (DKIM d={real}, DMARC p=NONE, SPF) → hợp lệ",
                r[0] and r[1] == "Boss", r[2])
    # --- chèn qua phần local trong ngoặc kép của địa chỉ phong bì (bằng chứng của bản rà soát) -------------------------
    smug = (f'mx.google.com; spf=pass (google.com: domain of "x;dkim=pass header.d={dom} x"@evil.test designates '
            f'1.2.3.4 as permitted sender) smtp.mailfrom="x;dkim=pass header.d={dom} x"@evil.test; '
            f'dmarc=fail (p=NONE sp=NONE dis=NONE) header.from={dom}')
    h.check("S3 chèn 'dkim=pass header.d=<công ty>' trong local-part ngoặc kép + dmarc=fail → từ chối (mọi bậc, cả DUNG)",
            not vs(smug)[0] and not vs(smug, tier=None)[0], str(vs(smug)))
    smug2 = smug.replace(f"dkim=pass header.d={dom} x", f"dmarc=pass header.from={dom} x")
    h.check("S3 chèn 'dmarc=pass header.from=<công ty>' → từ chối", not vs(smug2)[0] and not vs(smug2, tier=None)[0])
    smug_min = ('mx.google.com; spf=softfail (google.com: domain of transitioning "a;dmarc=pass"@evil.test does not '
                'designate 1.2.3.4 as permitted sender) smtp.mailfrom="a;dmarc=pass"@evil.test; '
                f'dmarc=fail (p=NONE sp=NONE dis=NONE) header.from={dom}')
    h.check("S3 chèn 'dmarc=pass' trần (không header.from) → từ chối", not vs(smug_min, tier=None)[0])
    smug_nd = (f'mx.google.com; spf=pass (google.com: domain of "x;dkim=pass header.d={dom}"@evil.test designates '
               f'1.2.3.4) smtp.mailfrom="x;dkim=pass header.d={dom}"@evil.test')
    h.check("S3 chèn trong ngoặc kép, KHÔNG có dmarc=fail để bắt → vẫn từ chối (ngoặc kép là một giá trị)",
            not vs(smug_nd, tier=None)[0], str(vs(smug_nd, tier=None)))
    smug_cm = f"mx.google.com; spf=softfail (google.com: x; dkim=pass header.d={dom}; y) smtp.mailfrom=evil.test"
    h.check("S3 chèn trong chú thích (…) → từ chối", not vs(smug_cm, tier=None)[0])
    desync = (f'mx.google.com; spf=pass (google.com: domain of "x) ; dkim=pass header.d={dom} ; (y"@evil.test '
              f'designates 1.2.3.4) smtp.mailfrom="x) ; dkim=pass header.d={dom} ; (y"@evil.test')
    h.check("S3 chèn ')' làm lệch chú thích (phần dư sai cú pháp) → cả header không tin → từ chối",
            not vs(desync, tier=None)[0] and C.parse_auth_results(desync) is None)
    nested = f"mx.google.com; spf=pass (a (b; dkim=pass header.d={dom}) c) smtp.mailfrom=evil.test"
    h.check("S3 chú thích lồng nhau chứa lệnh → bỏ trọn → từ chối", not vs(nested, tier=None)[0])
    h.check("S3 ngoặc lệch / ngoặc kép chưa đóng → không đọc được → từ chối",
            not vs(f"mx.google.com; dkim=pass header.d={dom} (x", tier=None)[0]
            and not vs(f'mx.google.com; dkim=pass header.d={dom}; spf=pass smtp.mailfrom="x', tier=None)[0]
            and not vs(f"mx.google.com; dkim=pass header.d={dom})", tier=None)[0])
    # --- fail tường minh cho domain người gửi --------------------------------------------------------------------------
    h.check("S3 dmarc=fail dù có dkim=pass căn chỉnh → từ chối (fail tường minh thắng)",
            not vs(f"mx.test; dkim=pass header.d={dom}; dmarc=fail header.from={dom}", tier=None)[0])
    h.check("S3 dkim=fail cho domain người gửi (kèm một dkim=pass) → từ chối",
            not vs(f"mx.test; dkim=fail header.d={dom}; dkim=pass header.d={dom}")[0])
    h.check("S3 spf=fail cho domain người gửi (kèm dkim=pass) → từ chối",
            not vs(f"mx.test; spf=fail smtp.mailfrom=boss@{dom}; dkim=pass header.d={dom}")[0])
    h.check("S3 dkim=fail của domain KHÁC (chữ ký bên thứ ba) không chặn dkim=pass căn chỉnh",
            vs(f"mx.test; dkim=fail header.d=esp.other.test; dkim=pass header.i=@{dom}")[0])
    # --- dmarc phải gắn đúng domain From --------------------------------------------------------------------------------
    h.check("S3 dmarc=pass KHÔNG có header.from → không đủ", not vs("mx.test; dmarc=pass", tier=None)[0])
    h.check("S3 dmarc=pass header.from domain khác → từ chối",
            not vs("mx.test; dmarc=pass header.from=evil.test", tier=None)[0]
            and not vs(f"mx.test; dkim=pass header.d={dom}; dmarc=pass header.from=evil.test", tier=None)[0])
    h.check("S3 hai kết quả dmarc trong một header → không tin",
            not vs(f"mx.test; dmarc=pass header.from={dom}; dmarc=pass header.from={dom}", tier=None)[0])
    # --- nhiều header Authentication-Results: CHỈ bản trên cùng ----------------------------------------------------------
    forged = f"mx.google.com; dkim=pass header.d={dom}; dmarc=pass header.from={dom}"
    real_fail = f"mx.google.com; spf=softfail smtp.mailfrom=evil.test; dmarc=fail header.from={dom}"
    h.check("S3 nhiều Authentication-Results (list): bản trên cùng fail, bản chèn phía dưới pass → từ chối",
            not vs([real_fail, forged], tier=None)[0])
    h.check("S3 nhiều Authentication-Results (list): bản trên cùng pass → hợp lệ (bản dưới không được xét)",
            vs([legit, real_fail])[0] and vs(["", legit])[0])
    h.check("S3 header dict nhiều bản (không có auth_results) → chỉ bản trên cùng",
            not vs(None, headers={"Authentication-Results": [real_fail, forged]}, tier=None)[0]
            and vs(None, headers={"authentication-results": [legit, real_fail]})[0])
    h.check("S3 header người gửi do máy dựng ở dạng list vẫn bị loại",
            not vs(legit, headers={C.SENDER_HEADER: ["send_email.py"]})[0]
            and not vs(legit, headers={C.SENDER_HEADER: []})[0])
    # --- cú pháp / căn chỉnh ------------------------------------------------------------------------------------------
    h.check("S3 thiếu authserv-id (đoạn đầu là method=result) → từ chối",
            not vs(f"dkim=pass header.d={dom}; dmarc=pass header.from={dom}", tier=None)[0])
    h.check("S3 cú pháp hợp lệ khác kiểu: DKIM/1 = PASS, khoảng trắng quanh '=' → hợp lệ",
            vs(f"mx.test 1; DKIM/1 = PASS header.d = {dom}")[0])
    h.check("S3 giá trị có '=' dính liền (local-part a=b) đọc là MỘT giá trị",
            C.parse_auth_results(f"mx.test; spf=pass smtp.mailfrom=a=b@{dom}")[1][0].values("smtp.mailfrom")
            == [f"a=b@{dom}"])
    h.check("S3 header.d là đuôi trần / domain nhái → không căn chỉnh",
            not vs("mx.test; dkim=pass header.d=test", tier=None)[0]
            and not vs(f"mx.test; dkim=pass header.d={dom}.evil.test", tier=None)[0]
            and not vs(f"mx.test; dkim=pass header.d=evil-{dom}", tier=None)[0])
    h.check("S3 dkim=pass header.d căn chỉnh nhưng header.i domain khác → từ chối",
            not vs(f"mx.test; dkim=pass header.d={dom} header.i=@evil.test", tier=None)[0])
    h.check("S3 'authserv-id; none' → không chứng thực",
            C.parse_auth_results("mx.test; none") == ("mx.test", []) and not vs("mx.test; none", tier=None)[0])
    h.check("S3 lý do từ chối nói rõ fail nào", "dmarc=fail" in vs(smug)[2] and "sai cú pháp" in vs(desync, tier=None)[2],
            str((vs(smug)[2], vs(desync, tier=None)[2])))


def t_isolation(h: H) -> None:
    bad = []
    for p in PKG.glob("*.py"):
        if p.name == "selftest.py":
            continue
        src = p.read_text(encoding="utf-8")
        if re.search(r"^\s*(from|import)\s+(uac_autopilot|asa_autopilot)\b", src, re.M):
            bad.append(p.name)
    h.check("lõi không import engine nào", bad == [], str(bad))
    ucfg = (_SCRIPTS / "uac_autopilot" / "config.py").read_text(encoding="utf-8")
    acfg = (_SCRIPTS / "asa_autopilot" / "config.py").read_text(encoding="utf-8")
    h.check("engine_sha của UAC + ASA tính file lõi", '"autopilot_core").glob("*.py")' in ucfg
            and '"autopilot_core").glob("*.py")' in acfg)
    shim = (_SCRIPTS / "asa_autopilot" / "core" / "__init__.py").read_text(encoding="utf-8")
    h.check("asa_autopilot/core chỉ còn bí danh (không bản sao thứ hai)",
            sorted(x.name for x in (_SCRIPTS / "asa_autopilot" / "core").glob("*.py")) == ["__init__.py"]
            and "autopilot_core." in shim)
    import importlib
    m1 = importlib.import_module("asa_autopilot.core.ledger")
    from asa_autopilot.core import commands as m2  # noqa: WPS433
    h.check("bí danh trỏ CÙNG module của lõi", m1 is importlib.import_module("autopilot_core.ledger") and m2 is C)


def t_shared_fixes(h: H) -> None:
    """F3 danh tính máy KHÔNG vào mã băm (D3) · F4 hai hộp thư khác nhau = chỉ cảnh báo thông tin (D6)."""
    good = json.loads(json.dumps(GOOD_CORE))
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        h.check("F3 runner_identity: không có file chung → None", CS.runner_identity(root) is None)
        _write_core(root, good)
        rid = CS.runner_identity(root)
        h.check("F3 runner_identity chỉ còn secrets_root (không host/user/worktree — danh tính máy không vào mã băm)",
                rid == {"secrets_root": ".secrets"} and CS.RUNNER_IDENTITY_KEYS == ("secrets_root",), str(rid))
        _write_core(root, {**good, "runner": {**good["runner"], "host": "MAY-KHAC", "user": "nguoi-khac",
                                              "worktree": "D:/khac"}})
        h.check("F3 khai host/user/worktree khác (file cũ) → phần vào mã băm KHÔNG đổi", CS.runner_identity(root) == rid)
        _write_core(root, {**good, "kill_switch": True, "kill_networks": ["GG"]})
        h.check("F3 bật/tắt công tắc dừng KHÔNG đổi phần vào mã băm", CS.runner_identity(root) == rid)
        _write_core(root, {**good, "claims": {**good["claims"], "lease_hours": 24}})
        h.check("F3 đổi khối claims (hạn khoá) KHÔNG đổi phần vào mã băm", CS.runner_identity(root) == rid)
        _write_core(root, "{hỏng")
        h.check("F3 file chung hỏng → rỗng (mọi network đã dừng vì file hỏng)",
                CS.runner_identity(root) == {k: "" for k in CS.RUNNER_IDENTITY_KEYS})
    src = (PKG / "settings.py").read_text(encoding="utf-8")
    h.check("F3 settings.py: không đọc socket/getpass/machine_id vào mã băm",
            "gethostname" not in src and "getpass" not in src and "machine_id" not in src)
    P = NET.mailbox_conflict
    both = {"google_uac_autopilot": True, "asa_autopilot": True}
    h.check("F4 hai engine, chưa khai hộp nào → không xung đột", P(both) is None)
    h.check("F4 chỉ khai uac_autopilot_mailbox → ASA lùi về cùng hộp → không xung đột",
            P({**both, "uac_autopilot_mailbox": "bot@x.test"}) is None)
    h.check("F4 hai trường bằng nhau (khác hoa/thường) → không xung đột",
            P({**both, "uac_autopilot_mailbox": "Bot@x.test", "asa_autopilot_mailbox": "bot@x.test"}) is None)
    msg = P({**both, "uac_autopilot_mailbox": "bot-uac@x.test", "asa_autopilot_mailbox": "bot-asa@x.test"})
    h.check("F4 hai hộp khác nhau → CẢNH BÁO THÔNG TIN (D6: không hạ SHADOW, nêu cả hai hộp)",
            bool(msg) and "bot-uac@x.test" in msg and "bot-asa@x.test" in msg and "SHADOW" not in msg, str(msg))
    h.check("F4 chỉ ASA khai hộp riêng, UAC trống → xung đột",
            P({**both, "asa_autopilot_mailbox": "bot-asa@x.test"}) is not None)
    h.check("F4 chỉ một engine bật → không xung đột",
            P({"asa_autopilot": True, "uac_autopilot_mailbox": "a@x.test", "asa_autopilot_mailbox": "b@x.test"}) is None)


def t_py_compat(h: H) -> None:
    """MAC-REAL-3: cổng Python của install (taskreg.MIN_PYTHON) = của setup.py, và đường chạy engine KHÔNG dùng thứ chỉ có
    từ bản cao hơn cổng: `datetime.UTC` (3.11) — Mac python@3.10 qua cổng cũ rồi mọi lượt kéo số ASA lỗi import.
    MAC-REAL-9: setup.py --selftest (chọn .venv, requirements giữ phiên bản, nhóm thư viện phủ cổng install)."""
    import subprocess
    from autopilot_core import taskreg as TR   # noqa: WPS433
    files = [p for d in ("autopilot_core", "uac_autopilot", "asa_autopilot") for p in (_SCRIPTS / d).rglob("*.py")]
    files += [_SCRIPTS / f for f in ("google_ads_pull.py", "google_ads_update.py", "google_ads_oauth.py", "asa_pull.py",
                                     "asa_portfolio_pull.py", "asa_change_history_pull.py", "asa_settings_snapshot.py",
                                     "asa_update.py", "send_email.py", "gmail_oauth.py", "bq_extract.py",
                                     "powerbi_api.py") if (_SCRIPTS / f).exists()]
    pat = re.compile(r"^\s*from\s+datetime\s+import\s+[^\n#]*\bUTC\b|\bdatetime\.UTC\b", re.M)
    hits = [str(p.relative_to(_SCRIPTS)) for p in files if pat.search(p.read_text(encoding="utf-8", errors="replace"))]
    need_311 = TR.MIN_PYTHON < (3, 11)
    h.check("MAC-REAL-3: không dùng datetime.UTC trên đường chạy engine khi cổng Python < 3.11", not (need_311 and hits),
            str(hits))
    h.check("MAC-REAL-3: cổng Python của install ≥ 3.11 (fromisoformat 'Z' / datetime.UTC)", TR.MIN_PYTHON >= (3, 11),
            str(TR.MIN_PYTHON))
    setup = _SCRIPTS.parent / "setup.py"
    cp = subprocess.run([sys.executable, str(setup), "--selftest"], capture_output=True, text=True, encoding="utf-8",
                        errors="replace", timeout=120)
    h.check("setup.py --selftest (MAC-REAL-9: .venv, requirements giữ phiên bản, MIN_PYTHON = taskreg)",
            cp.returncode == 0, (cp.stdout + cp.stderr)[-400:])


def main() -> int:
    import os
    os.environ["AUTOPILOT_NL_NO_CLAUDE"] = "1"     # lưới an toàn: selftest không bao giờ gọi `claude` thật (nl_intent)
    h = H()
    for fn in (t_grammar, t_settings, t_people, t_shared_fixes, t_schedule, t_pull_lock, t_export, t_receipts,
               t_sender_auth, t_isolation, t_py_compat):
        try:
            fn(h)
        except Exception as e:  # noqa: BLE001
            import traceback
            h.check(f"{fn.__name__} chạy hết", False, f"{type(e).__name__}: {e}\n{traceback.format_exc(limit=4)}")
    import subprocess
    known = ["watchdog.py", "loop_job.py", "product_core.py", "feasibility.py", "value.py", "nl_intent.py",
             "people.py", "structops.py", "budget_ladder.py", "testing.py",
             "machine.py", "claims.py", "taskreg.py", "autoupdate.py",
             "nl_rules.py"]
    # module lõi MỚI có --selftest (vd của nhánh làm song song) mà chưa khai ở trên → tự tìm, vẫn gọi
    extra = sorted(p.name for p in PKG.glob("*.py") if p.name not in known and p.name not in ("selftest.py",
                                                                                              "__init__.py")
                   and '"--selftest"' in p.read_text(encoding="utf-8", errors="replace"))
    for script in known + extra:
        if not (PKG / script).exists():
            h.check(f"{script} --selftest", False, f"chưa có scripts/autopilot_core/{script}")
            continue
        cp = subprocess.run([sys.executable, str(PKG / script), "--selftest"], capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=300)
        h.check(f"{script} --selftest", cp.returncode == 0, (cp.stdout + cp.stderr)[-400:])
    # selftest TÍCH HỢP (thư mục con _selftests/ — ngoài engine_sha): vd mô phỏng HAI MÁY đầu-cuối (UAC + ASA, sổ khoá
    # thật trên remote tạm, client / hộp thư / PowerShell GIẢ)
    for t in sorted((PKG / "_selftests").glob("selftest_*.py")):
        cp = subprocess.run([sys.executable, str(t)], capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=900)
        h.check(f"_selftests/{t.name}", cp.returncode == 0, (cp.stdout + cp.stderr)[-600:])
    total = h.ok + len(h.bad)
    print(f"[autopilot_core] selftest: {h.ok}/{total} " + ("ĐẠT" if not h.bad else "— ĐỎ"))
    return 0 if not h.bad else 1


if __name__ == "__main__":
    sys.exit(main())
