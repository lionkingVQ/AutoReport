#!/usr/bin/env python3
"""Chạy CẢ CHUỖI cổng hook trong MỘT tiến trình Python, thay vì mỗi cổng một tiến trình.

VÌ SAO (đo 21/09/2026 trên máy thật):
mỗi cổng là một lần khởi động Python riêng — 90–110 ms/lượt, phần lớn là khởi động
interpreter chứ không phải logic. Cộng lại:

    một lệnh Bash/PowerShell  → 9 cổng → 891 ms
    một lượt Write/Edit       → 7 cổng → 695 ms

Đây là THUẾ CỐ ĐỊNH trên mọi thao tác; một phiên 200 lệnh trả gần 3 phút chỉ để bật tắt
interpreter. Gộp lại: nạp Python một lần, import các cổng, gọi `main()` của từng cổng với
cùng một bản tin — đo lại còn ~266 ms cho tầng Bash, trong đó logic thật chỉ ~104 ms.

CÁCH LÀM — cố ý KHÔNG sửa cổng nào:
mỗi cổng giữ nguyên `main()` đọc `sys.stdin` như cũ, nên chạy lẻ bằng tay vẫn y hệt. Bộ điều
phối đọc stdin MỘT lần rồi lần lượt thay `sys.stdin` bằng một bản sao trong bộ nhớ. Nhờ vậy
không có "hai đường chạy hai hành vi" — thứ đã làm cổng nhất quán im lặng suốt nhiều tháng.

HỢP ĐỒNG ĐẦU RA của Claude Code chỉ cho MỘT đối tượng JSON trên stdout, trong khi nhiều cổng
có thể cùng lên tiếng. Quy tắc gộp:
  · `deny` thắng tất cả → in ngay, dừng chuỗi (lệnh bị chặn, chạy tiếp là vô nghĩa).
  · `ask` thắng lời nhắc.
  · nhiều lời nhắc → nối `additionalContext` lại, mỗi cổng một đoạn.
  · cổng trả mã thoát 2 (kiểu chặn bằng exit-code) → in stderr của nó rồi thoát 2 ngay.

FAIL-OPEN: một cổng hỏng (import lỗi, ném exception) KHÔNG được làm chết cả chuỗi — ghi một
dòng stderr rồi chạy tiếp. Cổng canh nhau, không cổng nào được quyền khoá cả bộ.
NGOẠI LỆ — cổng CRITICAL (MỘT bảng `CRITICAL_GATES` {tên cổng: mẫu}: google_ads_write_guard cho
Google Ads / UAC Autopilot, asa_write_guard cho Apple Ads / ASA Autopilot): cổng hỏng ĐÚNG lượt khớp
mẫu của CHÍNH nó (`--apply` | mutate | googleads | API Apple Ads | thư mục autopilot | .secrets) thì
DENY thay vì bỏ qua — cổng chặn tiêu-tiền-thật mà fail-open thì một lỗi cú pháp là mở toang đường ghi.
Thêm network mới = thêm MỘT dòng vào bảng + ca selftest.

Dùng:
    python scripts/hook_dispatch.py bash      # chuỗi cho Bash|PowerShell (PreToolUse)
    python scripts/hook_dispatch.py write     # chuỗi cho Write|Edit (PreToolUse)
    python scripts/hook_dispatch.py codex     # chuỗi cho mcp__codex__* (PreToolUse)
    python scripts/hook_dispatch.py --selftest
"""
from __future__ import annotations

import io
import json
import os
import re
import sys
import traceback
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

# Thứ tự CÓ Ý NGHĨA: cổng rẻ và cổng chặn-cứng đứng trước, cổng quét cả repo đứng sau —
# chặn sớm thì không phải trả tiền cho phần quét nặng.
CHAINS = {
    "bash": [
        "commit_hook_stamp",           # ghi dấu "hook đã thấy lệnh commit này" (không chặn, không in) — tầng git dùng để nhắc phiên thiếu hook
        "commit_message_guard",        # chặn cứng, rất rẻ
        "google_ads_write_guard",      # chặn cứng, rất rẻ
        "asa_write_guard",             # chặn cứng: đường ghi Apple Ads ngoài writer, run.py bước ghi, sổ máy, khoá runner
        "memory_redirect_guard",       # chặn ghi memory local + commit khi memory chưa chuyển vào repo
        "bq_query_guard",              # tiêu tiền — giữ quyền hỏi
        "aso_copy_lint_guard",
        "sequential_pull_guard",       # chặn cứng, rẻ: nối lệnh kéo ≥2 nguồn khác nhau chạy LẦN LƯỢT (phải song song)
        "pull_redundancy_guard",
        "policy_guard",
        "visualizer_gate_guard",
        "shared_index_guard",
        "personal_branch_guard",       # identity → nhánh cá nhân; có thể chuyển nhánh/fetch → đứng TRƯỚC cổng pull
        "git_pull_before_push_guard",  # có thể gọi mạng → để cuối
        "repo_consistency_guard",      # quét cả repo, chỉ chạy khi lệnh là git commit
    ],
    "write": [   # dùng chung cho Write · Edit · Artifact · Skill
        "memory_redirect_guard",       # chặn cứng, rất rẻ: không ghi memory vào máy local
        "google_ads_write_guard",      # chặn cứng: file chứa mutate Google Ads ngoài writer, sổ ledger, khoá runner
        "asa_write_guard",             # chặn cứng: file gọi API ghi Apple Ads ngoài writer, sổ máy ASA, khoá runner
        "agent_name_guard",
        "repo_layout_guard",           # chặn cứng, rẻ: Write tạo file MỚI sai chỗ theo kiến trúc (gốc repo / cấp đầu sản phẩm)
        "ua_weekly_gate_guard",
        "visualizer_gate_guard",
        "agnostic_guard",
        "report_lint",
        "policy_guard",
    ],
    "codex": [   # mcp__codex__* — prompt giao Codex (matcher đã nối trong .claude/settings.json)
        "google_ads_write_guard",
        "asa_write_guard",
    ],
}

# Cổng hỏng mà bản tin khớp dấu hiệu nguy hiểm → DENY (fail-closed), không bỏ qua.
# MỘT bảng cho mọi cổng critical {tên cổng: mẫu}. Mỗi mẫu phải Y HỆT `DANGER_PATTERN` của chính guard đó
# (không import được khi cổng hỏng nên giữ bản sao; selftest so khớp từng dòng).
CRITICAL_GATES = {
    "google_ads_write_guard": (r"(?<![\w-])--ap(?:p(?:ly?)?)?(?![\w-])|mutate|googleads|uac[_-]autopilot"
                               r"|\.secrets"),
    "asa_write_guard": (r"(?<![\w-])--ap(?:p(?:ly?)?)?(?![\w-])|api\.(?:searchads|ads)\.apple\.com"
                        r"|asa[_-]update|asa[_-]autopilot|\.secrets"),
}
_CRITICAL_MATCH = {k: re.compile(v, re.IGNORECASE) for k, v in CRITICAL_GATES.items()}


def _critical_hit(name: str, raw: str) -> bool:
    """Cổng hỏng + bản tin khớp mẫu nguy hiểm của CHÍNH cổng đó → fail-closed."""
    rx = _CRITICAL_MATCH.get(name)
    return bool(rx and rx.search(raw or ""))


def _critical_deny(name: str, raw: str) -> str:
    return json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": (
            f"⛔ Cổng {name} hỏng (không nạp được / ném lỗi) đúng lượt có dấu hiệu ghi Google Ads / "
            "Apple Ads / Autopilot (--apply / mutate / googleads / Apple Ads API / uac|asa autopilot / "
            ".secrets) → CHẶN phòng xa "
            "(fail-closed). Sửa cổng rồi chạy lại."),
    }}, ensure_ascii=False)


def _run_one(name: str, raw: str):
    """Chạy `main()` của một cổng với bản tin đã đọc sẵn. Trả (rc, out, err)."""
    out, err = io.StringIO(), io.StringIO()
    saved_stdin, saved_argv = sys.stdin, list(sys.argv)
    rc = 0
    broken = False
    try:
        mod = __import__(name)
        sys.stdin = io.StringIO(raw)
        # Cổng nào đọc argv (vd nhận --selftest) không được thấy cờ của bộ điều phối.
        sys.argv = [f"{name}.py"]
        try:
            with redirect_stdout(out), redirect_stderr(err):
                rc = mod.main()
        except SystemExit as exc:                     # cổng thoát bằng SystemExit
            rc = exc.code if isinstance(exc.code, int) else 0
        except Exception:                             # fail-open, nêu rõ cổng nào hỏng
            err.write(f"[hook-dispatch] cổng {name} ném lỗi, BỎ QUA:\n"
                      + traceback.format_exc(limit=3))
            rc, broken = 0, True
    except Exception:
        err.write(f"[hook-dispatch] không nạp được cổng {name}, BỎ QUA:\n"
                  + traceback.format_exc(limit=2))
        rc, broken = 0, True
    finally:
        sys.stdin, sys.argv = saved_stdin, saved_argv
    if broken and _critical_hit(name, raw):
        return 0, _critical_deny(name, raw), err.getvalue()
    return (rc or 0), out.getvalue(), err.getvalue()


def _payload_of(text: str):
    """Đọc đối tượng JSON mà cổng in ra stdout. Không phải JSON → None."""
    t = (text or "").strip()
    if not t.startswith("{"):
        return None
    try:
        obj = json.loads(t)
        return obj if isinstance(obj, dict) else None
    except Exception:
        return None


def _decision(payload: dict) -> str:
    hso = payload.get("hookSpecificOutput") or {}
    return str(hso.get("permissionDecision") or "")


def run_chain(chain: list, raw: str, event_name: str = "PreToolUse"):
    """Trả (exit_code, stdout_text, stderr_text) cho cả chuỗi."""
    notes, errs = [], []
    ask_payload = None
    for name in chain:
        rc, out, err = _run_one(name, raw)
        if err:
            errs.append(err.rstrip("\n"))
        payload = _payload_of(out)

        if rc == 2:
            # Chặn bằng mã thoát: dừng ngay, lệnh không chạy. LÝ DO CHẶN in TRƯỚC mọi lời
            # nhắc đã gom trước đó — người đọc cần biết vì sao bị chặn ở dòng đầu, không phải
            # sau một đoạn nhắc nhở không liên quan tới việc bị chặn.
            tail = [e for e in errs[:-1] if e.strip()] if err.strip() else errs
            ordered = ([err.rstrip()] if err.strip() else []) + tail
            return 2, out, chr(10).join(ordered)
        if payload is not None:
            dec = _decision(payload)
            if dec == "deny":
                # CHẶN thắng tuyệt đối và dừng chuỗi: lệnh không chạy thì soi tiếp vô nghĩa.
                return 0, json.dumps(payload, ensure_ascii=False), "\n".join(errs)
            if dec == "ask":
                # HỎI thì GIỮ LẠI rồi CHẠY TIẾP, KHÔNG dừng chuỗi. Dừng ở đây là bỏ qua mọi
                # cổng CHẶN đứng sau: một lượt vừa chạm cổng hỏi vừa sai cấu trúc báo cáo sẽ
                # chỉ hiện hộp thoại, bấm Yes là đi qua luôn phần lẽ ra phải chặn.
                # Giữ lời hỏi ĐẦU TIÊN — người dùng đọc một lý do, không phải một chồng.
                if ask_payload is None:
                    ask_payload = payload
                continue
            ctx = (payload.get("hookSpecificOutput") or {}).get("additionalContext")
            if ctx:
                notes.append(str(ctx))
        elif out.strip():
            # Cổng in chữ thường ra stdout → coi là lời nhắc, không nuốt mất.
            notes.append(out.strip())

    if ask_payload is not None:
        return 0, json.dumps(ask_payload, ensure_ascii=False), "\n".join(errs)
    if notes:
        merged = {
            "suppressOutput": True,
            "hookSpecificOutput": {
                "hookEventName": event_name,
                "additionalContext": "\n\n".join(notes),
            },
        }
        return 0, json.dumps(merged, ensure_ascii=False), "\n".join(errs)
    return 0, "", "\n".join(errs)


def main() -> int:
    which = (sys.argv[1] if len(sys.argv) > 1 else "").strip().lower()
    chain = CHAINS.get(which)
    if not chain:
        print(f"[hook-dispatch] không biết chuỗi {which!r}. Có: {', '.join(sorted(CHAINS))}",
              file=sys.stderr)
        return 0  # fail-open
    try:
        raw = sys.stdin.read()
    except Exception:
        return 0
    if not raw.strip():
        return 0
    try:
        event_name = (json.loads(raw) or {}).get("hook_event_name") or "PreToolUse"
    except Exception:
        event_name = "PreToolUse"
    rc, out, err = run_chain(chain, raw, event_name)
    if out:
        sys.stdout.write(out)
    if err.strip():
        sys.stderr.write(err if err.endswith("\n") else err + "\n")
    return rc


def selftest() -> int:
    """Phép tự kiểm: chuỗi gộp phải cho CÙNG kết luận với chạy lẻ từng cổng.

    Đây là phép quan trọng nhất của file này — gộp mà đổi hành vi thì nhanh hơn cũng vô nghĩa.
    """
    import subprocess
    import time

    bad = 0
    root = HERE.parent
    # ghép bằng join: file này không chứa nguyên văn mẫu mà cổng ghi-file / soi-lúc-chạy chặn
    mu = "".join(["mu", "tate"])
    ap = "".join(["--ap", "ply"])
    writer = "".join(["google_ads_", "update.py"])
    host = "".join(["googleads", ".googleapis.com"])
    cases = [
        ("bash", {"tool_name": "Bash", "tool_input": {"command": "ls -1"}}),
        ("bash", {"tool_name": "Bash", "tool_input": {"command": "echo '<html>' > Reports/x.html"}}),
        ("write", {"tool_name": "Write",
                   "tool_input": {"file_path": str(root / "tmp" / "_probe.md"), "content": "# thu\n"}}),
        # cổng ghi Google Ads phải chặn ở CẢ HAI chuỗi
        ("bash", {"tool_name": "Bash", "tool_input": {
            "command": "python scripts/" + writer + " --account 1 --campaign-id 2 " + ap}}),
        ("write", {"tool_name": "Write", "tool_input": {
            "file_path": str(root / "tmp" / "_probe_gads.py"),
            "content": "u = 'https://" + host + "/v21/customers/1/campaigns:" + mu + "'\n"}}),
    ]
    must_deny = {3, 4}
    for idx, (which, ev) in enumerate(cases):
        ev = dict(ev)
        ev.setdefault("session_id", "selftest")
        ev.setdefault("transcript_path", "")
        ev.setdefault("cwd", str(root))
        ev.setdefault("hook_event_name", "PreToolUse")
        raw = json.dumps(ev, ensure_ascii=False)

        t0 = time.time()
        rc_chain, out_chain, _ = run_chain(CHAINS[which], raw)
        t_chain = time.time() - t0

        # chạy lẻ từng cổng bằng subprocess — đúng cách hook đang chạy hôm nay
        t0 = time.time()
        rc_solo, deny_solo = 0, False
        for name in CHAINS[which]:
            p = subprocess.run([sys.executable, str(HERE / f"{name}.py")], input=raw,
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            if p.returncode == 2:
                rc_solo = 2
                break
            pay = _payload_of(p.stdout)
            if pay is not None and _decision(pay) in {"deny", "ask"}:
                deny_solo = True
                break
        t_solo = time.time() - t0

        pay_chain = _payload_of(out_chain)
        deny_chain = pay_chain is not None and _decision(pay_chain) in {"deny", "ask"}
        same = (rc_chain == rc_solo) and (deny_chain == deny_solo)
        if idx in must_deny and not deny_chain:
            bad += 1
            print(f"  FAIL  [{which}] ca ghi Google Ads #{idx} lẽ ra phải bị chặn")
        if not same:
            bad += 1
            print(f"  FAIL  [{which}] gộp cho (rc={rc_chain}, chặn={deny_chain}) "
                  f"nhưng chạy lẻ cho (rc={rc_solo}, chặn={deny_solo})")
        print(f"  [{which}] {'khớp' if same else 'LỆCH'} · gộp {t_chain*1000:.0f} ms "
              f"· chạy lẻ {t_solo*1000:.0f} ms · nhanh hơn {t_solo/max(t_chain,1e-6):.1f}×")

    # Thứ tự quyết định: HỎI không được nuốt mất cổng CHẶN đứng sau nó.
    # Đây là phép giữ cho lỗi "bấm Yes một lần là đi qua luôn phần lẽ ra bị chặn" không tái phát.
    _orig = globals()["_run_one"]
    def _fake(name, raw):
        if name == "ask_gate":
            return 0, json.dumps({"hookSpecificOutput": {"permissionDecision": "ask",
                                                         "permissionDecisionReason": "hoi thu"}}), ""
        if name == "deny_gate":
            return 0, json.dumps({"hookSpecificOutput": {"permissionDecision": "deny",
                                                         "permissionDecisionReason": "chan thu"}}), ""
        if name == "exit2_gate":
            return 2, "", "chan bang ma thoat"
        return 0, "", ""
    globals()["_run_one"] = _fake
    try:
        rc, out, _ = run_chain(["ask_gate", "deny_gate"], "{}")
        ok = _payload_of(out) is not None and _decision(_payload_of(out)) == "deny"
        if not ok:
            bad += 1
            print(f"  FAIL  hỏi đứng trước CHẶN mà chuỗi dừng ở hỏi: rc={rc} out={out[:80]}")
        else:
            print("  [thứ tự] hỏi KHÔNG nuốt mất cổng chặn đứng sau — đúng")
        rc, out, _ = run_chain(["ask_gate", "exit2_gate"], "{}")
        if rc != 2:
            bad += 1
            print(f"  FAIL  hỏi đứng trước cổng thoát-2 mà không chặn: rc={rc}")
        rc, out, _ = run_chain(["ask_gate"], "{}")
        if _decision(_payload_of(out) or {}) != "ask":
            bad += 1
            print("  FAIL  chỉ có cổng hỏi thì phải giữ nguyên lời hỏi")
    finally:
        globals()["_run_one"] = _orig

    # Cổng CRITICAL hỏng: lượt khớp --apply/mutate/googleads → DENY; lượt thường → bỏ qua.
    # Cổng thường hỏng → luôn bỏ qua (fail-open giữ nguyên).
    import types
    apply_raw = json.dumps({"tool_name": "Bash", "tool_input": {
        "command": "python scripts/" + writer + " " + ap}})
    run_raw = json.dumps({"tool_name": "Bash", "tool_input": {
        "command": "python scripts/" + "".join(["uac_", "autopilot"]) + "/run.py execute"}})
    plain_raw = json.dumps({"tool_name": "Bash", "tool_input": {"command": "ls -1"}})
    crit = next(iter(CRITICAL_GATES))

    def _raiser():
        raise RuntimeError("cổng giả hỏng")

    saved_mods = {k: sys.modules.get(k) for k in (crit, "_fake_plain_gate")}
    try:
        for label, mod_value, chain, raw, want in (
            ("critical ném lỗi + --apply → chặn", types.SimpleNamespace(main=_raiser),
             [crit], apply_raw, True),
            ("critical ném lỗi + lệnh thường → bỏ qua", types.SimpleNamespace(main=_raiser),
             [crit], plain_raw, False),
            ("critical không nạp được + --apply → chặn", None, [crit], apply_raw, True),
            ("critical ném lỗi + run.py execute → chặn", types.SimpleNamespace(main=_raiser),
             [crit], run_raw, True),
            ("cổng thường ném lỗi + --apply → bỏ qua", types.SimpleNamespace(main=_raiser),
             ["_fake_plain_gate"], apply_raw, False),
        ):
            sys.modules[chain[0]] = mod_value      # None ⇒ __import__ ném ImportError
            _, out, _ = run_chain(chain, raw)
            got = _decision(_payload_of(out) or {}) == "deny"
            if got is not want:
                bad += 1
                print(f"  FAIL  {label}: ra {'chặn' if got else 'qua'}")
            else:
                print(f"  [critical] {label} — đúng")
    finally:
        for k, v in saved_mods.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v

    # Cổng critical ASA (cùng bảng CRITICAL_GATES): hỏng + lượt khớp mẫu ASA → chặn; lệnh thường → bỏ qua.
    asa_gate = "asa_write_guard"
    asa_ap_raw = json.dumps({"tool_name": "Bash", "tool_input": {
        "command": "python scripts/" + "".join(["asa_", "update"]) + ".py --product ZZ " + ap}})
    asa_run_raw = json.dumps({"tool_name": "Bash", "tool_input": {
        "command": "python scripts/" + "".join(["asa_", "autopilot"]) + "/run.py execute"}})
    asa_host_raw = json.dumps({"tool_name": "Bash", "tool_input": {
        "command": "curl -X PUT https://" + "".join(["api.search", "ads.apple.com"]) + "/api/v5/campaigns/1"}})
    saved_asa = sys.modules.get(asa_gate)
    try:
        for label, mod_value, raw, want in (
            ("asa_write_guard ném lỗi + asa_update --apply → chặn", types.SimpleNamespace(main=_raiser),
             asa_ap_raw, True),
            ("asa_write_guard ném lỗi + run.py execute → chặn", types.SimpleNamespace(main=_raiser),
             asa_run_raw, True),
            ("asa_write_guard ném lỗi + PUT Apple Ads → chặn", types.SimpleNamespace(main=_raiser),
             asa_host_raw, True),
            ("asa_write_guard không nạp được + --apply → chặn", None, asa_ap_raw, True),
            ("asa_write_guard ném lỗi + lệnh thường → bỏ qua", types.SimpleNamespace(main=_raiser),
             plain_raw, False),
        ):
            sys.modules[asa_gate] = mod_value      # None ⇒ __import__ ném ImportError
            _, out, _ = run_chain([asa_gate], raw)
            got = _decision(_payload_of(out) or {}) == "deny"
            if got is not want:
                bad += 1
                print(f"  FAIL  {label}: ra {'chặn' if got else 'qua'}")
            else:
                print(f"  [critical-asa] {label} — đúng")
    finally:
        if saved_asa is None:
            sys.modules.pop(asa_gate, None)
        else:
            sys.modules[asa_gate] = saved_asa
    try:
        import asa_write_guard as _ag
        if _ag.DANGER_PATTERN != CRITICAL_GATES[asa_gate]:
            bad += 1
            print("  FAIL  CRITICAL_GATES[asa_write_guard] lệch asa_write_guard.DANGER_PATTERN")
        else:
            print("  [critical-asa] mẫu fail-closed khớp asa_write_guard — đúng")
    except Exception as exc:
        bad += 1
        print(f"  FAIL  không nạp được asa_write_guard: {exc!r}")

    # Mẫu fail-closed của dispatcher phải y hệt mẫu của guard
    try:
        import google_ads_write_guard as _g
        if _g.DANGER_PATTERN != CRITICAL_GATES["google_ads_write_guard"]:
            bad += 1
            print("  FAIL  CRITICAL_GATES[google_ads_write_guard] lệch google_ads_write_guard.DANGER_PATTERN")
        else:
            print("  [critical] mẫu fail-closed khớp guard — đúng")
    except Exception as exc:
        bad += 1
        print(f"  FAIL  không nạp được google_ads_write_guard: {exc!r}")

    # Mọi cổng khai trong CHAINS phải có thật
    for which, chain in CHAINS.items():
        for name in chain:
            if not (HERE / f"{name}.py").exists():
                bad += 1
                print(f"  FAIL  chuỗi {which} khai cổng không tồn tại: {name}.py")

    print(f"[hook-dispatch] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())
