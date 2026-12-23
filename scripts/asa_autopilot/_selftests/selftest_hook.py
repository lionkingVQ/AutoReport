"""selftest nhóm hook — hook chặn ghi Apple Ads (scripts/asa_write_guard.py) + khối ASA trong hook_dispatch /
send_email. Offline: chỉ soi chữ của bản tin giả, không chạy lệnh nào, không gọi mạng.

Chuỗi nguy hiểm ghép bằng join để chính file này không chứa nguyên văn mẫu bị chặn."""
from __future__ import annotations

import importlib
import json
from pathlib import Path

from asa_autopilot._selftests import Harness


def _J(*parts: str) -> str:
    return "".join(parts)


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("hook")
    g = importlib.import_module("asa_write_guard")

    # 1) Toàn bộ selftest của guard (≥ 40 ca deny + allow) — mỗi ca là một phép
    passed, total, fails = g.selftest_counts()
    h.passed += passed
    h.total += total
    h.failures += fails
    h.check("guard selftest có ≥ 40 ca", total >= 40, f"chỉ {total} ca")

    # 2) evaluate trực tiếp — hợp đồng (decision, reason)
    upd = "scripts/" + _J("asa_", "update") + ".py"
    run_py = "scripts/" + _J("asa_", "autopilot") + "/run.py"
    ap = _J("--ap", "ply")
    host = _J("https://api.search", "ads.apple.com/api/v5")

    def bash(cmd: str, cwd: Path | None = None) -> dict:
        return {"tool_name": "Bash", "tool_input": {"command": cmd}, "cwd": str(cwd or g.ROOT)}

    dec, why = g.evaluate(bash("ls -1"))
    h.check("evaluate trả ('allow', '') cho lệnh thường", (dec, why) == ("allow", ""), f"{dec!r} {why!r}")
    dec, why = g.evaluate(bash("python " + upd + " --product ZZ --campaign 1 --bid 1.1 " + ap))
    h.check("evaluate trả ('deny', lý do) cho --apply thiếu cờ", dec == "deny" and "--reason" in why, why[:80])
    h.check("lý do chặn viết tiếng Việt + 'chặn chính sách'", "CHẶN CHÍNH SÁCH" in why)
    dec, _ = g.evaluate(bash("python " + run_py + " --product ZZ execute --fake"))
    h.check("run.py execute --fake được chạy từ phiên Claude", dec == "allow")
    dec, _ = g.evaluate(bash("python " + run_py + " --product ZZ execute"))
    h.check("run.py execute (thật) bị chặn", dec == "deny")
    dec, _ = g.evaluate(bash("curl -X POST " + host + "/reports/campaigns -d @q.json"))
    h.check("POST đọc báo cáo không bị chặn", dec == "allow")
    dec, _ = g.evaluate(bash("curl -X POST " + host + "/campaigns/1/adgroups/2/"
                             + _J("targeting", "keywords") + "/bulk -d @k.json"))
    h.check("POST bulk từ khoá bị chặn", dec == "deny")
    h.check("evaluate bản tin không phải dict → allow", g.evaluate(None) == ("allow", ""))
    h.check("evaluate công cụ lạ → allow", g.evaluate({"tool_name": "Read", "tool_input": {}})[0] == "allow")

    # 3) Soi lúc chạy trên file tạm (thư mục tạm của nhóm)
    bad = tmp / "push_bid.py"
    bad.write_text("U = '" + host + "/campaigns/1'\nimport requests\nrequests." + "put(U, json={})\n",
                   encoding="utf-8")
    ok = tmp / "read_only.py"
    ok.write_text("print('chỉ đọc')\n", encoding="utf-8")
    h.check("chạy file tạm chứa PUT Apple Ads bị chặn", g.evaluate(bash("python push_bid.py", tmp))[0] == "deny")
    h.check("chạy file tạm chỉ đọc được cho qua", g.evaluate(bash("python read_only.py", tmp))[0] == "allow")

    # 4) main() đọc stdin JSON, in đúng khuôn hook
    import io
    import sys
    saved_in, saved_out = sys.stdin, sys.stdout
    out = io.StringIO()
    try:
        sys.stdin = io.StringIO(json.dumps(bash("python " + run_py + " --product ZZ poll")))
        sys.stdout = out
        rc = g.main()
    finally:
        sys.stdin, sys.stdout = saved_in, saved_out
    payload = json.loads(out.getvalue() or "{}").get("hookSpecificOutput", {})
    h.check("main() in permissionDecision=deny, mã thoát 0",
            rc == 0 and payload.get("permissionDecision") == "deny", out.getvalue()[:80])

    # 5) Dispatcher: guard nằm trong cả 3 chuỗi + mẫu critical khớp
    d = importlib.import_module("hook_dispatch")
    for chain in ("bash", "write", "codex"):
        h.check(f"hook_dispatch chuỗi {chain} có asa_write_guard", "asa_write_guard" in d.CHAINS.get(chain, []))
    h.check("CRITICAL_GATES[asa_write_guard] y hệt DANGER_PATTERN (bảng critical chung)",
            d.CRITICAL_GATES.get("asa_write_guard") == g.DANGER_PATTERN)
    h.check("bảng critical chung giữ đúng hai cổng (Google Ads + ASA)",
            set(d.CRITICAL_GATES) == {"google_ads_write_guard", "asa_write_guard"})

    # 5b) SPEC v3 F5 — đường v1 (Ads Platform API) + đường xoá hàng loạt chặn kể cả không có host
    h1 = _J("https://api.", "ads.apple.com/v1")
    kw1, neg1 = "/" + _J("key", "words"), "/" + _J("negative-", "keywords")
    bdel = "/" + _J("bulk-", "dele", "te")
    for lbl, path in (("keywords" + "/bulk-create", kw1 + "/" + _J("bulk-", "create")),
                      ("negative-keywords" + "/bulk-update", neg1 + "/" + _J("bulk-", "update")),
                      ("negative-keywords + đường xoá", neg1 + bdel), ("tập hợp keywords", kw1),
                      ("tập hợp negative-keywords", neg1)):
        h.check(f"v1 POST {lbl} có host bị chặn",
                g.evaluate(bash("curl -X POST " + h1 + path + " -d @b.json"))[0] == "deny")
    for lbl, path in (("campaigns/query", "/campaigns/query"), ("keywords/query", kw1 + "/query"),
                      ("negative-keywords/query", neg1 + "/query"), ("reports", "/reports/campaigns")):
        h.check(f"v1 POST đọc {lbl} được cho qua", g.evaluate(bash("curl -X POST " + h1 + path + " -d @q.json"))[0]
                == "allow")
    h.check("v1 GET acls được cho qua", g.evaluate(bash("curl " + h1 + "/acls"))[0] == "allow")
    h.check("lệnh có đường xoá hàng loạt KHÔNG host vẫn bị chặn",
            g.evaluate(bash("python scripts/zz_tool.py --path " + neg1 + bdel))[0] == "deny")
    fake_doc = {"tool_name": "Write", "tool_input": {"file_path": str(g.ROOT / "docs" / "zz_note.md"),
                                                      "content": "gỡ bằng " + kw1 + bdel + "\n"}, "cwd": str(g.ROOT)}
    h.check("tài liệu .md chép đường xoá hàng loạt bị chặn (không chép mẫu lệnh xoá ra ngoài writer)",
            g.evaluate(fake_doc)[0] == "deny")
    h.check("guard: writer + guard được miễn soi đường xoá (giữ hằng số chặn)",
            g.file_violation("P = '" + kw1 + bdel + "'", [g.WRITER_REL], True) is None
            and g.file_violation("P = '" + kw1 + bdel + "'", [g.GUARD_REL], True) is None)

    # 6) send_email: luồng [ASA-DUYET] bị nhận diện, tiêu đề thường thì không
    se = importlib.import_module("send_email")
    h.check("send_email nhận luồng [ASA-DUYET]", bool(se.APPROVAL_THREAD_RE.search(se._fold("Re: [ASA-DUYET] ZZ"))))
    h.check("send_email vẫn nhận luồng [UAC-DUYET]", bool(se.APPROVAL_THREAD_RE.search(se._fold("[UAC-DUYET] ZZ"))))
    h.check("send_email không nhầm tiêu đề thường", not se.APPROVAL_THREAD_RE.search(se._fold("Báo cáo ASA ZZ")))
    return h.result()
