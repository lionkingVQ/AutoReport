#!/usr/bin/env python3
"""Claude Code PreToolUse hook — kiểm tra "tài liệu nguồn tra cứu" có lệch filesystem không,
tại ĐÚNG ranh giới `git commit` (mượn ý "checkpoint tại commit" của pre-commit, KHÔNG mượn
YAML manifest/venv của nó — giữ zero-setup: hook đã checked-in, không ai phải cài gì).

Vấn đề (audit 23-24/07): các tài liệu tự nhận "nguồn tra cứu duy nhất" (credentials-registry.md,
scripts/README.md, bảng Data Registry...) trôi khỏi thực tế mà KHÔNG có cơ chế đối chiếu nào.
8 guard hiện có chỉ soi 1 tool-call, không nhìn toàn repo. Hook này chạy khi Claude `git commit`,
so tên trên filesystem/.mcp.json với tên được nhắc trong doc, in WARN nếu lệch (severity=warn =
KHÔNG chặn commit, giống report_lint shadow — chỉ nhắc; nâng lên chặn là quyết định policy sau).

Check khai trong config/repo_consistency_checks.json (data, thêm check = sửa JSON):
- mcp_servers_vs_registry: server trong .mcp.json vs tên nhắc trong credentials-registry.md
- scripts_dir_vs_readme:  file scripts/*.py (top-level) vs tên nhắc trong scripts/README.md
Ngoài ra có CHECK NỀN khai ngay trong mã (DEFAULT_CHECKS) — chạy kể cả khi JSON chưa có
dòng tương ứng; JSON trùng `id` thì JSON thắng.

Fail-open by design: input lỗi/exception → return 0. Chỉ xử lý khi lệnh THỰC SỰ chạy `git commit` (nhận bằng
bộ tách lệnh shell `git_command_parse`, không dò chữ "git commit" trên cả lệnh) — 99% lệnh Bash khác return 0 tức thì.

KHÔNG QUÉT HAI LẦN: khi tầng git đã nối (`core.hooksPath` → `.githooks/pre-commit` gọi `--scan`), phép quét ~17 giây
chạy Ở ĐÓ trên index thật lúc commit (kể cả `commit -a`, và cả `git add … && git commit` mà index chưa kịp có file
lúc hook Claude Code chạy). Hook Claude Code thấy tầng git sẽ quét rồi thì nhường, trừ khi lệnh tắt hook của git
(`--no-verify` kể cả viết tắt, `-n`, `-c core.hooksPath=…`, `GIT_CONFIG_*`) hoặc tầng git chưa nối thật (hook phải có dòng
gọi `--scan` không nằm trong chú thích) — khi đó vẫn quét ở đây như cũ. Trước 28/10/2026 hai bên quét trùng nhau
vì phép khử trùng lặp dựa vào biến `CLAUDE_PROJECT_DIR`, mà biến này không có trong môi trường của tool Bash.
CLI: `python scripts/repo_consistency_guard.py --scan` chạy tay bất kỳ lúc nào; `--selftest` tự kiểm phần nhận diện lệnh.
"""
from __future__ import annotations

import glob as globmod
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import os as _os
import sys as _sys

# Chế độ hỏi / không-hỏi của cổng nhắc — công tắc ở config/hook_gates.json.
try:  # fail-open: thiếu helper thì giữ nguyên hành vi cũ (hỏi)
    _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
    from hook_gate import gate_payload, deny_payload
except Exception:  # pragma: no cover
    def gate_payload(reason, gate="", hook_event="PreToolUse"):
        return {"hookSpecificOutput": {
            "hookEventName": hook_event or "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": reason,
        }}

    def deny_payload(reason, hook_event="PreToolUse"):
        return {"hookSpecificOutput": {
            "hookEventName": hook_event or "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }}



if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


GIT_COMMIT_RE = re.compile(r"\bgit\s+commit\b")

try:  # fail-open: thiếu bộ tách lệnh thì lùi về regex như cũ
    import git_command_parse as _gcp
except Exception:  # pragma: no cover
    _gcp = None

try:  # nhận diện "lệnh tắt hook git" dùng CHUNG với cổng nhánh để hai nơi không lệch nhau
    import personal_branch_guard as _pbg
except Exception:  # pragma: no cover
    _pbg = None

# Cờ `git commit` nhận giá trị: giá trị đi kèm có thể trông như cờ (`-m '- nâng cấp cổng'`) nên phải gỡ trước khi soi cờ `-n`.
_VALUE_SHORT = "mFCct"
_VALUE_LONG = {"--message", "--file", "--author", "--date", "--reuse-message", "--reedit-message", "--template",
               "--fixup", "--squash", "--cleanup", "--trailer"}


def _strip_option_values(args: list[str]) -> list[str]:
    out: list[str] = []
    skip = False
    for a in args:
        if skip:
            skip = False
            continue
        out.append(a)
        if a in _VALUE_LONG:
            skip = True
        elif a.startswith("-") and not a.startswith("--") and len(a) > 1:
            for i, ch in enumerate(a[1:], start=1):
                if ch in _VALUE_SHORT:
                    skip = i == len(a) - 1             # `-m` đứng cuối cụm: giá trị là token kế tiếp; còn chữ sau thì đã dính liền
                    break
    return out


def _call_skips_hooks(call: dict) -> bool:
    """Lệnh commit này có tắt hook của git không (`--no-verify` kể cả viết tắt, `-n`, `-c core.hooksPath`, `GIT_CONFIG_*`)."""
    clean = dict(call)
    clean["args"] = _strip_option_values(list(call.get("args") or []))
    if _pbg is not None:
        try:
            return _pbg.bypass_reason(clean) is not None
        except Exception:
            pass
    for a in clean["args"]:
        if a == "--no-verify" or re.fullmatch(r"--no-v[a-z-]*", a):
            return True
        if a.startswith("-") and not a.startswith("--") and len(a) > 1:
            for ch in a[1:]:
                if ch in _VALUE_SHORT:
                    break
                if ch == "n":
                    return True
    return False


def inspect_commit(command: str, cwd: str | None) -> tuple[bool, bool]:
    """→ (là lệnh `git commit` thật, lệnh tắt hook của git).

    Dò chữ `git commit` trên cả lệnh làm mọi lệnh chỉ NHẮC tới chữ đó (heredoc, echo, grep, tài liệu viết về cổng này)
    kích hoạt phép quét ~17 giây. Không tách an toàn được thì lùi về regex cũ: quét thừa còn hơn bỏ sót.
    """
    if "commit" not in command:
        return False, False
    if _gcp is not None:
        try:
            stmts = _gcp.parse(command, cwd)
        except Exception:
            stmts = None
        if stmts is not None:
            calls = [c for c in _gcp.git_calls(stmts) if c.get("sub") == "commit"]
            if not calls:
                return False, False
            return True, any(_call_skips_hooks(c) for c in calls)
    return bool(GIT_COMMIT_RE.search(command)), bool(re.search(r"--no-v|\s-[a-zA-Z]*n|core\.hooksPath", command))


def git_layer_runs_scan(root: Path) -> bool:
    """Tầng git có chạy chính phép quét này lúc commit không: `core.hooksPath` trỏ `.githooks`, hook thực thi được và
    `.githooks/pre-commit` có dòng gọi cổng này với `--scan` (dòng chú thích không tính)."""
    try:
        hook = root / ".githooks" / "pre-commit"
        live = [ln for ln in hook.read_text(encoding="utf-8", errors="replace").splitlines()
                if not ln.lstrip().startswith("#")]
        if not (any("repo_consistency_guard" in ln for ln in live) and any("--scan" in ln for ln in live)):
            return False
        if os.name != "nt" and not os.access(hook, os.X_OK):
            return False                       # git bỏ qua hook không có quyền chạy → không ai quét
        p = subprocess.run(["git", "-C", str(root), "config", "--get", "core.hooksPath"], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=10)
        cfg = p.stdout.strip()
        if p.returncode != 0 or not cfg:
            return False
        hp = Path(cfg)
        hp = hp if hp.is_absolute() else root / hp
        return hp.resolve() == (root / ".githooks").resolve()
    except Exception:
        return False


def get_repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except Exception:
        return ""


def check_mcp_servers_vs_registry(root: Path, check: dict):
    mcp_path = root / check.get("mcp_json", ".mcp.json")
    doc_path = root / check.get("doc_path", "config/credentials-registry.md")
    try:
        servers = list(json.loads(_read(mcp_path)).get("mcpServers", {}).keys())
    except Exception:
        return []
    doc = _read(doc_path)
    if not doc:
        return []
    missing = [s for s in servers if s not in doc]
    if not missing:
        return []
    return ["MCP server có trong .mcp.json nhưng KHÔNG được nhắc trong {}: {}".format(
        check.get("doc_path"), ", ".join(sorted(missing)))]


def check_scripts_dir_vs_readme(root: Path, check: dict):
    disk_glob = check.get("disk_glob", "scripts/*.py")
    doc_path = root / check.get("doc_path", "scripts/README.md")
    doc = _read(doc_path)
    if not doc:
        return []
    on_disk = {Path(p).name for p in globmod.glob(str(root / disk_glob))}
    # Google Ads pull/oauth cố ý gitignore + không document (chính sách riêng) → bỏ qua
    ignore = set(check.get("ignore") or []) | {"google_ads_pull.py", "google_ads_oauth.py"}
    on_disk -= ignore
    # CHỈ soi file ĐANG ĐƯỢC GIT THEO DÕI. File chỉ sống trên một máy (phiên đăng nhập, cache,
    # khoá cá nhân gitignore) không có trong bản người khác pull về — đòi tài liệu hoá chúng là
    # báo động giả, và báo động giả dạy người ta bỏ qua cảnh báo thật.
    tracked = tracked_names(root, disk_glob)
    if tracked is not None:
        on_disk &= tracked
    missing = sorted(name for name in on_disk if name not in doc)
    if not missing:
        return []
    preview = ", ".join(missing[:12]) + (" ..." if len(missing) > 12 else "")
    return ["{} file `{}` có trên đĩa nhưng KHÔNG được nhắc trong {} ({} file): {}".format(
        len(missing), disk_glob, check.get("doc_path"), len(missing), preview)]


def tracked_names(root: Path, disk_glob: str):
    """Tên file khớp glob VÀ đang được git theo dõi. None nếu không hỏi được git."""
    import subprocess
    try:
        proc = subprocess.run(["git", "ls-files", "--", disk_glob], cwd=str(root),
                              capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=30)
        if proc.returncode != 0:
            return None
        return {Path(x).name for x in proc.stdout.splitlines() if x.strip()}
    except Exception:
        return None


def _run_helper_split(root: Path, script: str, args: list, timeout: int = 60):
    """Chạy 1 script kiểm và trả (rc, stdout, stderr) TÁCH RIÊNG. Fail-open.

    Cần tách vì script trả JSON ra stdout: trộn stderr vào là không parse được nữa.
    """
    import subprocess
    try:
        proc = subprocess.run(
            [sys.executable, str(root / "scripts" / script)] + args,
            cwd=str(root), capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=timeout,
        )
        return proc.returncode, (proc.stdout or ""), (proc.stderr or "")
    except Exception:
        return 0, "", ""


def _run_helper(root: Path, script: str, args: list):
    """Chạy 1 script kiểm trong scripts/ và trả (rc, stdout+stderr). Fail-open."""
    rc, out, err = _run_helper_split(root, script, args)
    return rc, out + err


GROWN_LINE_RE = re.compile(r"^\s*-\s*(?P<label>.+?):\s*(?P<old>\S+)\s*→\s*(?P<new>\S+)\s*$")


def _parse_grown(out: str):
    """Đọc các dòng '- <tầng> · <loại>: cũ → mới' mà census in ra khi mốc chỉ-giảm báo."""
    grown = []
    for line in out.splitlines():
        m = GROWN_LINE_RE.match(line)
        if not m:
            continue
        label = m.group("label").strip()
        if " · " in label:
            layer, cname = label.split(" · ", 1)
            grown.append((layer.strip(), cname.strip()))
        else:
            grown.append((label, None))
    return grown


def _dirty_files(root: Path):
    """File đang sửa/mới trong cây làm việc. None nếu không hỏi được git."""
    import subprocess
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain", "-z"], cwd=str(root),
            capture_output=True, timeout=30,
        )
        if proc.returncode != 0:
            return None
        out = set()
        for chunk in proc.stdout.split(b"\0"):
            if len(chunk) > 3:
                out.add(chunk[3:].decode("utf-8", "replace"))
        return out
    except Exception:
        return None


def _census_scan(root: Path):
    """Chạy census IN-PROCESS đúng MỘT lần, trả (cfg, classes, res, module) hoặc None.

    Trước 21/09/2026 cổng này quét census HAI lần cho cùng một lượt commit: một lần qua
    subprocess `agnostic_census.py --baseline`, rồi một lần nữa in-process để lấy địa chỉ
    dòng. Đo: 34,4 giây cho một phép kiểm, trong khi một lượt quét chỉ tốn ~10 giây.
    """
    import contextlib
    import io as _io
    try:
        sys.path.insert(0, str(root / "scripts"))
        sink = _io.StringIO()
        with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
            import agnostic_census as ac
            cfg = ac.load_config(root)
            classes = ac.compile_classes(cfg)
            res = ac.scan(root, cfg)
        return cfg, classes, res, ac
    except BaseException:
        return None


def _census_hit_lines(root: Path, grown: list, limit: int = 20, prescanned=None):
    """`đường/dẫn:dòng` của từng lượt token trong các ô (tầng × loại) đã tăng.

    Vì sao cần: mốc chỉ lưu TỔNG nên "tăng 3 lượt" không phân biệt được GÕ CỨNG THẬT với
    VA CHẠM CHUỖI (mã sản phẩm lọt vào giữa một từ dài hơn, ví dụ mã hai chữ nằm trong
    chữ FORMAT).
    Có địa chỉ dòng thì nhìn là biết ngay.

    Ưu tiên FILE ĐANG SỬA: mốc không lưu theo file nên không tính được chính xác "lượt nào
    mới"; nhưng ở đúng ranh giới commit thì lượt mới gần như chắc chắn nằm trong file vừa
    đổi — liệt kê cả trăm lượt cũ sẽ chôn mất cái vừa thêm. Không có file nào đang sửa thì
    mới lùi về liệt kê cả ô, kèm nhãn nói rõ.

    Chỉ chạy khi mốc chỉ-giảm đã báo nên lượt commit bình thường không tốn thêm gì.
    Fail-open: hỏng thì trả rỗng, cổng vẫn báo phần tổng.
    """
    scanned = prescanned if prescanned is not None else _census_scan(root)
    if scanned is None:
        return []
    cfg, classes, res, _ac = scanned

    label_to_id = {L.get("label"): L.get("id") for L in res.get("layers", [])}
    want = set()
    for layer_label, cname in grown:
        lid = label_to_id.get(layer_label)
        if lid is None:
            continue
        want.add((lid, cname))
    if not want:
        return []

    marker = cfg.get("inline_skip_marker") or "agnostic-ok:"
    dirty = _dirty_files(root)
    entries = list(res.get("files", []))
    scoped = [e for e in entries if dirty and e.get("file") in dirty]
    if scoped:
        entries, label = scoped, "trong file đang sửa"
    else:
        label = "cả ô (không thấy file nào đang sửa — mốc chỉ lưu tổng, không lưu theo file)"

    rows = []
    for entry in entries:
        lid = entry.get("layer")
        hit_classes = [c for c in (entry.get("by_class") or {})
                       if (lid, c) in want or (lid, None) in want]
        if not hit_classes:
            continue
        try:
            text = (root / entry["file"]).read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for cname in hit_classes:
            for rx in (classes.get(cname) or {}).get("re", []):
                for m in rx.finditer(text):
                    start = text.rfind("\n", 0, m.start()) + 1
                    end = text.find("\n", m.end())
                    line_txt = text[start: end if end != -1 else len(text)]
                    if marker in line_txt:
                        continue
                    lineno = text.count("\n", 0, m.start()) + 1
                    rows.append(f"{entry['file']}:{lineno} [{cname}] {line_txt.strip()[:80]}")
                    if len(rows) > limit:
                        return [f"({label})"] + rows[:limit] + [
                            "… (còn nữa — chạy `python scripts/agnostic_census.py --files`)"]
    return ([f"({label})"] + rows[:limit]) if rows else []


def check_agnostic_census_ratchet(root: Path, check: dict):
    """Bánh cóc token product-specific — chỉ được giảm (docs/plan-product-agnostic-migration.md P0-4)."""
    baseline_path = root / check.get("baseline", "config/agnostic_baseline.json")
    if not baseline_path.exists():
        return []
    scanned = _census_scan(root)
    if scanned is None:  # fail-open: không quét được thì cổng im, không làm chết commit
        return []
    _cfg, _classes, res, ac = scanned
    try:
        baseline = json.loads(baseline_path.read_text(encoding="utf-8-sig"))
        grown = ac.compare_baseline(res, baseline)
    except Exception:
        return []
    if not grown:
        return []
    detail = " | ".join(f"{label}: {old} → {new}" for label, old, new in grown)
    msgs = ["Token product-specific TĂNG so với mốc (mốc chỉ cho phép giảm): " + detail]
    hits = _census_hit_lines(root, [(lbl.split(" · ", 1)[0].strip(),
                                     lbl.split(" · ", 1)[1].strip() if " · " in lbl else None)
                                    for lbl, _o, _n in grown], prescanned=scanned)
    if hits:
        msgs.append("Địa chỉ từng lượt trong ô đã tăng (để tách va-chạm-chuỗi với gõ-cứng-thật): "
                    + " | ".join(hits))
    return msgs


def check_pointer_broken_new(root: Path, check: dict):
    """Con trỏ gãy MỚI trong tài liệu skill/agent/rule."""
    if not (root / "scripts" / "pointer_lint.py").exists():
        return []
    rc, out = _run_helper(root, "pointer_lint.py", [])
    if rc == 0:
        return []
    items = [ln.strip() for ln in out.splitlines() if "→" in ln]
    preview = " | ".join(items[:6]) + (" ..." if len(items) > 6 else "")
    return [f"{len(items)} con trỏ gãy MỚI trong tài liệu: {preview}"]


def check_skill_readme_drift(root: Path, check: dict):
    """README trong tung thu muc skill lech noi dung skill (sinh boi gen_skill_readme.py)."""
    if not (root / "scripts" / "gen_skill_readme.py").exists():
        return []
    rc, out = _run_helper(root, "gen_skill_readme.py", ["--check"])
    if rc == 0:
        return []
    items = [ln.strip("- ").strip() for ln in out.splitlines() if ln.strip().startswith("-")]
    preview = " | ".join(items[:6]) + (" ..." if len(items) > 6 else "")
    n = len(items) or "?"
    return [
        f"{n} README skill da lech noi dung skill: {preview}"
        " — chay `python scripts/gen_skill_readme.py` roi commit lai."
    ]


def check_agent_mcp_vs_landed(root: Path, check: dict):
    """Agent phân tích KHÔNG được giữ grant MCP cho data đã land sẵn trong Raw Data/.

    Vì sao cần cổng máy: 2 agent từng khai `tools:` có MCP trong khi body của chính chúng ghi
    "CHỈ đọc CSV — KHÔNG pull MCP" (grant sót lại trái với lệnh của mình, 07/08/2026). Loại lệch
    này chỉ phát hiện được khi đọc chéo frontmatter với đĩa — không ai làm tay định kỳ.
    Nguồn sự thật: `landed_tools` + `puller_agents` trong config, KHÔNG viết cứng ở đây.
    """
    landed = check.get("landed_tools") or []
    pullers = set(check.get("puller_agents") or [])
    if not landed:
        return []
    problems = []
    for path in sorted((root / ".claude" / "agents").glob("*.md")):
        name = path.stem
        if name in pullers:
            continue
        try:
            head = _read(path)
        except Exception:
            continue
        match = re.search(r"^tools:\s*(.+)$", head, re.M)
        if not match:
            continue
        dup = [t for t in landed if t in match.group(1)]
        if dup:
            problems.append(f"{name}: {', '.join(dup)}")
    if not problems:
        return []
    return [
        "Agent phân tích còn grant MCP cho data ĐÃ LAND (phải đọc CSV): "
        + " | ".join(problems)
        + " — gỡ khỏi `tools:`; bảng đối chiếu CSV thay thế ở .claude/skills/_shared/data-sourcing-contract.md §8."
    ]


def check_product_paths_lint(root: Path, check: dict):
    """Script còn gõ cứng đường dẫn / bố cục cũ / tên file thiếu chỗ cho mã sản phẩm.

    Vì sao nối vào đây (audit 22/08/2026): `scripts/product_paths_lint.py` bắt đúng nguyên
    nhân gốc của ca lây nhiễm dữ liệu giữa hai sản phẩm, nhưng KHÔNG hook nào gọi nó và repo
    không có hook trước-khi-commit — cổng đúng mà không ai bấm.

    Hai mức, cố ý:
    - CHẶN: các lớp gõ cứng đã dọn sạch (P0-P7) → tái phát là hồi quy, phải hỏi lại ngay.
    - NHẮC: P8 (tên file thiếu chỗ cho mã sản phẩm) — còn tồn đọng từ trước bản vá này;
      dọn xong thì nâng lên chặn bằng cách khai `"p8_severity": "block"` trong
      config/repo_consistency_checks.json, không phải sửa mã.
    """
    if not (root / "scripts" / "product_paths_lint.py").exists():
        return {}
    rc, out, err = _run_helper_split(root, "product_paths_lint.py", ["--json"])
    try:
        rows = json.loads(out)
    except Exception:
        return {}
    if not isinstance(rows, list):
        return {}

    warn_classes = set(check.get("warn_checks") or ["P8"])
    if check.get("p8_severity") == "block":
        warn_classes.discard("P8")

    block_rows = [r for r in rows if r.get("blocking") and r.get("check") not in warn_classes]
    warn_rows = [r for r in rows if r.get("blocking") and r.get("check") in warn_classes]
    note_rows = [r for r in rows if not r.get("blocking")]

    def _fmt(rs, cap=8):
        head = " | ".join(f"{r['file']}:{r['line']} [{r['check']}]" for r in rs[:cap])
        return head + (f" … (+{len(rs) - cap} chỗ nữa)" if len(rs) > cap else "")

    out_msgs = {"block": [], "warn": []}
    if block_rows:
        out_msgs["block"].append(
            f"{len(block_rows)} chỗ script còn gõ cứng đường dẫn / bố cục sản phẩm cũ: "
            + _fmt(block_rows)
            + " — chạy `python scripts/product_paths_lint.py` để xem đủ."
        )
    if warn_rows:
        out_msgs["warn"].append(
            f"{len(warn_rows)} mẫu tên file dữ liệu chưa chừa chỗ cho mã sản phẩm (mức NHẮC, "
            f"tồn đọng): " + _fmt(warn_rows)
        )
    if note_rows:
        out_msgs["warn"].append(
            f"{len(note_rows)} vi phạm nằm trong file CHƯA ĐƯỢC GIT THEO DÕI — không tính vào "
            "cổng đỏ vì bản người khác pull về không có file đó: " + _fmt(note_rows)
        )
    return out_msgs


def check_product_data_scope(root: Path, check: dict):
    """File trong cây một sản phẩm nhưng mang tên / chứa dòng của sản phẩm KHÁC.

    Vì sao nối vào đây (14/09/2026): repo đã canh *mã nguồn* (`product_paths_lint.py` bắt script
    gõ cứng đường dẫn) nhưng KHÔNG canh *kết quả ghi ra đĩa*. Đo ngày 14/09/2026: 67 file vi
    phạm, trong đó `paid_ads_<MÃ>_all_cleaned.csv` — đúng file mà phân tích paid ads của sản
    phẩm đó đọc — có tới ~28% số dòng là của ba sản phẩm khác. Lỗi này không ai thấy bằng mắt:
    file đúng tên, đúng chỗ, mở ra vẫn là CSV hợp lệ, chỉ có số là của app khác.

    Hai mức, cố ý: vi phạm MỚI (không có trong mốc) = CHẶN; nợ đã ghi trong mốc = NHẮC, để
    lượt dọn diễn ra theo kế hoạch chứ không khoá cứng mọi commit ngay hôm nay.
    """
    if not (root / "scripts" / "product_data_scope_lint.py").exists():
        return {}
    # 180 giây: lượt ĐẦU (chưa có cache) phải đọc hết CSV của mọi sản phẩm. Các lượt sau
    # gần như tức thì nhờ cache theo (đường dẫn, mtime, kích thước).
    rc, out, err = _run_helper_split(root, "product_data_scope_lint.py", ["--json"], timeout=180)
    try:
        payload = json.loads(out)
    except Exception:
        return {}
    if not isinstance(payload, dict):
        return {}
    new_rows = payload.get("new") or []
    known_rows = payload.get("known") or []

    def _fmt(rs, cap=6):
        head = " | ".join(f"{r.get('file')} [{r.get('check')}]" for r in rs[:cap])
        return head + (f" … (+{len(rs) - cap} file nữa)" if len(rs) > cap else "")

    msgs = {"block": [], "warn": []}
    if new_rows:
        msgs["block"].append(
            f"{len(new_rows)} file LÂY NHIỄM MỚI — dữ liệu của sản phẩm khác nằm trong cây sản "
            f"phẩm này: " + _fmt(new_rows)
            + " — xem đủ bằng `python scripts/product_data_scope_lint.py`. Dọn xong thì chốt lại "
              "mốc bằng `--update-baseline`; mốc chỉ được co lại."
        )
    if known_rows:
        msgs["warn"].append(
            f"{len(known_rows)} file lây nhiễm đã ghi trong mốc (chưa dọn): " + _fmt(known_rows)
        )
    return msgs


def check_repo_layout(root: Path, check: dict):
    """File nằm sai chỗ theo kiến trúc (gốc repo, cấp đầu sản phẩm, mảnh rỗng của đường dẫn có dấu cách).

    Vì sao nối vào đây (13/11/2026, Incident #19): cổng thật ở `.githooks/pre-commit` chỉ soi file MỚI
    của từng commit (tự dời/xoá phần chắc chắn, chặn phần còn lại). File lọt vào bằng đường không qua
    hook (gộp tiến thẳng, commit trên web GitHub, máy chưa nối hook) chỉ lộ ra ở phép quét cả cây này —
    mức NHẮC kèm lệnh tự xếp, không chặn commit của người không gây ra nó.
    """
    if not (root / "scripts" / "repo_layout_guard.py").exists():
        return {}
    rc, out, err = _run_helper_split(root, "repo_layout_guard.py", ["--json"], timeout=60)
    try:
        rows = (json.loads(out) or {}).get("violations") or []
    except Exception:
        return {}
    if not rows:
        return {}
    head = " | ".join(f"{r.get('path')} [{r.get('kind')}]" for r in rows[:6])
    more = f" … (+{len(rows) - 6} file nữa)" if len(rows) > 6 else ""
    return {"warn": [
        f"{len(rows)} file nằm SAI CHỖ theo kiến trúc repo: {head}{more} — xem đủ bằng "
        "`python scripts/repo_layout_guard.py`; tự xếp phần chắc chắn bằng `--fix --apply`."
    ]}


def check_rule_coverage(root: Path, check: dict):
    """Hai vế của sổ `config/rule_coverage.json`: luật còn nhà, VÀ trần kích thước file luôn-nạp.

    Vì sao nối vào đây (23/08/2026): CLAUDE.md rút từ ~16.100 xuống ~5.500 token bằng cách
    chuyển luật sang cổng máy / tài liệu skill / tài liệu tra cứu. Rủi ro duy nhất của việc
    rút gọn là một luật biến mất mà không ai biết — không crash, không cảnh báo. Cổng này
    đọc sổ và báo đỏ khi một luật mất nhà hoặc mất chuỗi neo.

    Vế TRẦN nối sau (26/08/2026): `check_budget` vào `rule_coverage_lint.py` ở `709041ac`,
    một ngày sau khi hàm này vào guard, nên guard chỉ đọc `rules` và bỏ trọn `budget` —
    file luôn-nạp phình quá trần vẫn lọt qua `git commit` trong im lặng, đúng thứ mà sổ tự
    khai là "cổng đỏ". Đọc cờ `ok` của từng mục `budget` (KHÔNG lấy mã thoát `rc` làm điều
    kiện: `rc=1` cũng nổ khi lint chết vì lý do khác, ca đó đã có nhánh fail-open ở trên).
    Hai loại lệch in thành HAI thông điệp riêng — gộp vào một câu là báo động sai chủ đề.
    """
    if not (root / "scripts" / "rule_coverage_lint.py").exists():
        return {}
    rc, out, err = _run_helper_split(root, "rule_coverage_lint.py", ["--json"])
    try:
        payload = json.loads(out)
    except Exception:
        return {}
    bad = [r for r in (payload.get("rules") or []) if not r.get("ok")]
    over = [b for b in (payload.get("budget") or []) if not b.get("ok")]
    if not bad and not over:
        return {}
    block = []
    if bad:
        head = " | ".join(f"{r.get('id')} → {r.get('home')}" for r in bad[:6])
        if len(bad) > 6:
            head += f" … (+{len(bad) - 6} luật nữa)"
        block.append(
            f"{len(bad)} luật đã rút khỏi CLAUDE.md nhưng KHÔNG còn nhà: {head}"
            " — chạy `python scripts/rule_coverage_lint.py` để xem đủ. "
            "Trả nội dung về file đích, hoặc cập nhật config/rule_coverage.json."
        )
    for b in over:
        block.append(
            f"{b.get('path')} vượt trần: {int(b.get('chars') or 0):,} ký tự > "
            f"{int(b.get('max_chars') or 0):,} ({b.get('pct')}%) — bỏ bớt một luật hoặc "
            "chuyển nó xuống cổng máy / skill / rule. Chỉ nới trần ở "
            "config/rule_coverage.json khi có lý do đã chốt."
        )
    return {"block": block}


def check_orchestration_graph(root: Path, check: dict):
    """Đồ thị điều phối: cạnh gãy (chặn) · workflow không ai route tới (nhắc) ·
    agent fan-out không workflow nào gọi (chặn).

    Logic nằm ở scripts/orchestration_graph_lint.py để còn chạy tay được; ở đây chỉ nối
    vào ranh giới `git commit`. Fail-open: thiếu module thì không chặn ai.
    """
    try:
        sys.path.insert(0, str(root / "scripts"))
        from orchestration_graph_lint import evaluate as _eval
    except Exception:
        return {}
    try:
        res = _eval(root)
    except Exception:
        return {}
    return {"block": res.get("block") or [], "warn": res.get("warn") or []}


def check_data_registry(root: Path, check: dict):
    """Bảng Data Registry của TỪNG sản phẩm còn khớp đĩa không (mức NHẮC).

    Vì sao nối vào đây (26/08/2026): CLAUDE.md §Git khai `data_registry_scan.py` nằm trong
    nhóm "thứ sinh tự động cổng lúc commit chạy lại", nhưng cổng chưa bao giờ gọi nó — 4/5
    script khai là đúng, riêng cái này không. Hệ quả đã xảy ra thật: đợt ghép mang Raw Data
    mới về cho 13 sản phẩm mà 13/13 bảng lệch đĩa, không cổng nào kêu; skill đọc bảng cũ
    rồi khai Data Gap cho dữ liệu đang nằm trên đĩa (đúng thứ P0.2 cấm).

    Phải LẶP THEO SẢN PHẨM: `data_registry_scan.py` giải đường ra từ mã sản phẩm, gọi một
    lần chỉ kiểm được một sản phẩm — đúng chỗ để lọt 13 sản phẩm. Chỉ duyệt `active`: các mã
    ngừng hoạt động thiếu chiều khai báo nên chạy vào là ném lỗi, cổng sẽ nổ mỗi lần commit.
    Mức NHẮC chứ không CHẶN: bảng lệch không làm sai số nào đang có, còn đặt block thì một
    đợt nhận dữ liệu mới là khoá cứng commit của cả team cho tới khi có người chạy lại sổ.
    """
    script = root / "scripts" / "data_registry_scan.py"
    if not script.exists():
        return {}
    try:  # fail-open: không đọc được registry thì cổng im, không tự làm chết git commit
        sys.path.insert(0, str(root / "scripts"))
        from registry import project_codes
        codes = project_codes(active_only=True) or []
    except Exception:
        return {}
    stale = []
    for code in codes:
        rc, _out, _err = _run_helper_split(
            root, "data_registry_scan.py", ["--product", str(code), "--check"], timeout=30
        )
        if rc == 1:  # rc=1 riêng cho "bảng đã lệch"; lỗi khác (rc=2, crash) bỏ qua — fail-open
            stale.append(str(code))
    if not stale:
        return {}
    return {"warn": [
        f"Bảng Data Registry lệch đĩa ở {len(stale)} sản phẩm ({', '.join(stale)}) — "
        "chạy `python scripts/for_each_product.py --products active -- "
        "python scripts/data_registry_scan.py` rồi commit kèm. Bảng cũ làm skill khai "
        "Data Gap cho dữ liệu đã có trên đĩa."
    ]}


def check_data_access(root: Path, check: dict):
    """Thẻ truy cập dữ liệu theo sản phẩm (`scripts/data_access.py --check`): khai báo ↔ chìa ↔ thẻ chữ.

    Vì sao nối vào đây (27/10/2026): "sản phẩm nào dùng chìa nào" nằm rải ở nhiều nơi nên khi một
    lệnh pull lỗi, người ta dò từng chìa/tài khoản. Thẻ chỉ có ích khi nó ĐÚNG, và hai loại sai
    không crash, không cảnh báo: (1) khai báo ghép chìa sai — `orgId` trong file chìa Apple Ads
    KHÁC `asa_org_id` của sản phẩm (token vẫn ký được nhưng API trả RỖNG, trông như chi 0),
    `meta_ad_account` / `tiktok_advertiser_id` không có trong danh sách của token, file chìa khai
    sai đường dẫn; (2) thẻ chữ `products/<MÃ>/product-info/data-access.md` lệch khai báo.

    Hai mức, cố ý: (1) là sai CHẮC CHẮN và làm số trả rỗng/sai âm thầm ⇒ CHẶN; (2) chỉ làm thẻ chữ
    cũ (bản in `data_access.py --product` luôn đúng) và file chìa lạ chưa khai ⇒ NHẮC.
    Fail-open: thiếu script / không đọc được JSON thì cổng im, không tự làm chết `git commit`.
    """
    if not (root / "scripts" / "data_access.py").exists():
        return {}
    rc, out, err = _run_helper_split(root, "data_access.py", ["--check", "--json"], timeout=60)
    try:
        payload = json.loads(out)
    except Exception:
        return {}
    block = [str(m) for m in (payload.get("block") or [])]
    warn = [str(m) for m in (payload.get("warn") or [])]
    res = {}
    if block:
        res["block"] = [
            f"Thẻ truy cập dữ liệu: {len(block)} khai báo/chìa lệch chắc chắn — " + " | ".join(block[:5])
            + (f" … (+{len(block) - 5} nữa)" if len(block) > 5 else "")
            + " — chạy `python scripts/data_access.py --check` để xem đủ; sửa ở config/projects.json "
              "(hoặc đúng file chìa) rồi commit lại."
        ]
    if warn:
        res["warn"] = [
            f"Thẻ truy cập dữ liệu: {len(warn)} điều cần dọn — " + " | ".join(warn[:3])
            + (f" … (+{len(warn) - 3} nữa)" if len(warn) > 3 else "")
            + " — `python scripts/data_access.py --check` xem đủ; thẻ chữ lệch thì "
              "`python scripts/data_access.py --products active --write` rồi commit kèm."
        ]
    return res


def check_skill_mirror_drift(root: Path, check: dict):
    """Bản gương `.agents/skills` → `.claude/skills` còn khớp bản gốc không.

    Vì sao nối vào đây (26/08/2026): bản gương đứt 14 chỗ suốt hai tháng mà không cổng nào
    kêu. `scripts/check_skill_drift.py` vốn đã có sẵn, chỉ là KHÔNG hook nào gọi nó — đúng
    kiểu "cổng đúng mà không ai bấm" của `product_paths_lint.py` trước đây. Lệch bản gương
    không làm hỏng lệnh nào, không crash, không cảnh báo: Codex đọc `.agents/`, Claude đọc
    `.claude/`, hai bên cứ thế chạy theo hai bản luật khác nhau. Sai âm thầm ⇒ mức CHẶN.

    Đo thật trên cây hiện tại (26/08/2026): 930 / 931 / 855 ms — dưới 1 giây, nên nối vào
    ranh giới `git commit` không làm cổng nặng thêm đáng kể.

    Hai mã thoát tách bạch, cố ý:
    - rc=1 → bản gương ĐÃ LỆCH, kết luận chắc chắn (bộ dò so băm bản gốc/bản sinh/sổ tay) →
      CHẶN, kèm đúng lệnh sửa.
    - rc=2 → bộ dò chết TRƯỚC khi kết luận được (`SkillSyncError`) → chỉ NHẮC: chưa biết
      bản gương lệch hay không, khoá commit cả team vì một lỗi chưa biết là quá tay; nhưng
      vẫn phải in ra, vì "không kiểm được" mà im lặng chính là cảnh đã để lọt 14 chỗ.
    Mã thoát khác (kể cả chạy không nổi) → fail-open như phần còn lại của cổng này.

    Hạ mức: khai `"severity": "warn"` cho id `skill-mirror-drift` trong
    config/repo_consistency_checks.json — không phải sửa mã.
    """
    if not (root / "scripts" / "check_skill_drift.py").exists():
        return {}
    rc, out, err = _run_helper_split(root, "check_skill_drift.py", [])
    if rc == 0:
        return {}
    text = (out or "") + (err or "")
    items = [ln.strip()[6:].strip() for ln in text.splitlines()
             if ln.strip().startswith("ERROR")]
    detail = " | ".join(items[:6]) + (f" … (+{len(items) - 6} chỗ nữa)" if len(items) > 6 else "")
    if rc == 1:
        msg = (
            f"Bản gương skill lệch bản gốc ở {len(items)} chỗ: "
            + (detail or text.strip()[:300])
            + " — chạy `python scripts/sync_skills.py --write` rồi commit kèm. "
            "Để lệch là Codex (.agents/skills) và Claude (.claude/skills) chạy theo hai bản "
            "luật khác nhau, không cổng nào khác bắt được."
        )
        bucket = "warn" if check.get("severity") == "warn" else "block"
        return {bucket: [msg]}
    return {"warn": [
        "Không kiểm được bản gương skill — bộ dò dừng giữa chừng: "
        + (detail or text.strip()[:300])
        + " — chạy `python scripts/check_skill_drift.py` để xem lỗi nguyên văn. "
        "Chưa kết luận được là lệch hay không, nên KHÔNG chặn commit."
    ]}


def check_shared_contract_coverage(root: Path, check: dict):
    """Ai ĐỌC dữ liệu số thì phải TRỎ tới hợp đồng liêm chính — không cổng nào canh việc này.

    `_shared/analysis-integrity.md` tự khai là "dùng chung cho MỌI skill/agent phân tích số",
    nhưng đó chỉ là một câu trong file; không có gì buộc ai phải trỏ tới nó. Đo 22/09/2026:
    14/16 agent fan-out không trỏ. Agent fan-out KHÔNG nạp CLAUDE.md, nên con trỏ này là nơi
    DUY NHẤT tám cổng liêm chính tới được tay nó.
    """
    import glob as _g
    contract = root / check.get("contract", ".claude/skills/_shared/analysis-integrity.md")
    if not contract.is_file():
        return {}
    needle = check.get("needle") or "analysis-integrity"
    triggers = check.get("requires_if_matches") or []
    exempt = set(check.get("exempt") or [])
    missing = []
    for pattern in check.get("scan_globs") or []:
        for path in sorted(_g.glob(str(root / pattern))):
            p = Path(path)
            if p.name in exempt:
                continue
            text = _read(p)
            if not text or needle in text:
                continue
            if triggers and not any(tok in text for tok in triggers):
                continue
            missing.append(p.relative_to(root).as_posix())
    if not missing:
        return {}
    return {"block": [
        f"{len(missing)} agent/skill đọc dữ liệu số nhưng KHÔNG trỏ tới "
        f"`{check.get('contract')}`: " + " | ".join(missing[:8])
        + (f" … (+{len(missing) - 8} nữa)" if len(missing) > 8 else "")
        + " — agent fan-out không nạp CLAUDE.md, con trỏ này là nơi duy nhất tám cổng liêm chính "
          "tới được tay nó. Thêm một dòng trỏ tới hợp đồng, hoặc khai vào `exempt` kèm lý do."
    ]}


CHECK_FUNCS = {
    "shared_contract_coverage": check_shared_contract_coverage,
    "agent_mcp_vs_landed": check_agent_mcp_vs_landed,
    "mcp_servers_vs_registry": check_mcp_servers_vs_registry,
    "scripts_dir_vs_readme": check_scripts_dir_vs_readme,
    "agnostic_census_ratchet": check_agnostic_census_ratchet,
    "pointer_broken_new": check_pointer_broken_new,
    "skill_readme_drift": check_skill_readme_drift,
    "product_paths_lint": check_product_paths_lint,
    "product_data_scope": check_product_data_scope,
    "rule_coverage": check_rule_coverage,
    "orchestration_graph": check_orchestration_graph,
    "data_registry": check_data_registry,
    "data_access": check_data_access,
    "skill_mirror_drift": check_skill_mirror_drift,
    "repo_layout": check_repo_layout,
}

# Check NỀN — khai ngay trong mã, KHÔNG chờ config. Lý do: cổng chỉ có nghĩa khi nó tự chạy;
# để con trỏ tới nó nằm trong một file JSON mà không ai thêm dòng chính là cách cổng cũ chết.
# config/repo_consistency_checks.json trùng `id` thì CONFIG THẮNG (vẫn chỉnh được bằng data).
DEFAULT_CHECKS = [
    {
        "id": "product-paths-lint",
        "check": "product_paths_lint",
        "severity": "mixed",
        "warn_checks": ["P8"],
    },
    {
        "id": "product-data-scope",
        "check": "product_data_scope",
        "severity": "mixed",
    },
    {
        "id": "rule-coverage",
        "check": "rule_coverage",
        "severity": "block",
    },
    {
        "id": "orchestration-graph",
        "check": "orchestration_graph",
        "severity": "mixed",
    },
    {
        "id": "data-registry",
        "check": "data_registry",
        "severity": "warn",
    },
    # Mức do chính hàm quyết (khai báo ghép chìa sai = chặn; thẻ chữ lệch / chìa lạ chưa khai = nhắc).
    {
        "id": "data-access",
        "check": "data_access",
        "severity": "mixed",
    },
    # Mức thật do chính hàm quyết (lệch = chặn, không kiểm được = nhắc); dòng `severity` dưới
    # đây là cái van để hạ xuống nhắc bằng khai báo trong config, không phải sửa mã.
    {
        "id": "repo-layout",
        "check": "repo_layout",
        "severity": "warn",
    },
    {
        "id": "skill-mirror-drift",
        "check": "skill_mirror_drift",
        "severity": "block",
    },
]


def _merged_checks(root: Path):
    cfg_path = root / "config" / "repo_consistency_checks.json"
    try:
        checks = json.loads(_read(cfg_path))
        if not isinstance(checks, list):
            checks = []
    except Exception:
        checks = []
    have = {c.get("id") for c in checks if isinstance(c, dict)}
    return checks + [d for d in DEFAULT_CHECKS if d["id"] not in have]


def run_all_checks(root: Path):
    """Trả (blocking_msgs, warn_msgs).

    Chạy các check SONG SONG. Mỗi check chủ yếu là một `subprocess.run` (linter con) nên
    ThreadPoolExecutor đủ — GIL nhả trong lúc chờ tiến trình con. Đo 21/09/2026: tuần tự
    60-72 giây trong khi hook chỉ cho 15 giây, tức cổng bị giết trước khi in được byte nào;
    chạy song song thì wall-clock rơi về xấp xỉ check chậm nhất.

    Thứ tự in giữ nguyên theo thứ tự khai báo, không theo thứ tự chạy xong — để output
    ổn định giữa các lần chạy.
    """
    from concurrent.futures import ThreadPoolExecutor

    checks = [c for c in _merged_checks(root) if CHECK_FUNCS.get(c.get("check"))]
    if not checks:
        return [], []

    def _one(check):
        func = CHECK_FUNCS[check.get("check")]
        try:
            return check, func(root, check)
        except Exception:  # fail-open: một check hỏng không được làm chết cả cổng
            return check, []

    with ThreadPoolExecutor(max_workers=min(8, len(checks))) as pool:
        results = list(pool.map(_one, checks))

    blocking, warn = [], []
    for check, msgs in results:
        # Check tự phân mức trả dict {"block": [...], "warn": [...]}; check cũ trả list và
        # nhận mức từ `severity` trong config.
        if isinstance(msgs, dict):
            blocking.extend(msgs.get("block") or [])
            warn.extend(msgs.get("warn") or [])
            continue
        bucket = blocking if check.get("severity") == "block" else warn
        bucket.extend(msgs)
    return blocking, warn


def main() -> int:
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            return 0
        if event.get("tool_name") not in {"Bash", "PowerShell"}:
            return 0
        command = (event.get("tool_input") or {}).get("command", "")
        if not isinstance(command, str):
            return 0
        is_commit, skips_git_hooks = inspect_commit(command, event.get("cwd"))
        if not is_commit:
            return 0

        root = get_repo_root()
        if not skips_git_hooks and git_layer_runs_scan(root):
            return 0   # `.githooks/pre-commit` quét ĐÚNG bộ kiểm này trên index thật → không quét hai lần
        blocking, warn = run_all_checks(root)
        if blocking:
            # CHẶN THẬT. Trước 21/09/2026 nhánh này đi qua `gate_payload`, mà `gate_payload`
            # đọc `ask_mode` — đang là `auto_allow` nên mọi phép mức CHẶN tụt xuống lời nhắc
            # và commit vẫn chạy. Cổng chặn không đi chung đường với cổng nhắc.
            print(json.dumps(deny_payload(
                "[repo-consistency] CHẶN — tài liệu/khai báo lệch filesystem, sửa rồi commit lại:\n- "
                + "\n- ".join(blocking)
                + ("\n\nNhắc thêm (không phải lý do chặn):\n- " + "\n- ".join(warn) if warn else ""),
            ), ensure_ascii=False))
            return 0
        if warn:
            # severity=warn: KHÔNG chặn, chỉ nhắc qua stderr (commit vẫn chạy)
            print("[repo-consistency] Nhắc (không chặn commit) — tài liệu nguồn tra cứu lệch filesystem:", file=sys.stderr)
            for m in warn:
                print("  - " + m, file=sys.stderr)
        return 0
    except Exception:
        return 0


def scan() -> int:
    """Cùng thang mức với đường hook: chỉ mức CHẶN mới cho mã thoát khác 0.

    Trước đây mức NHẮC cũng trả 1, nên cổng đỏ vĩnh viễn vì nợ tồn đọng (23 mẫu tên
    file P8) — đúng kiểu báo động giả dạy người ta bỏ qua cảnh báo. Nay nợ tồn đọng
    vẫn in ra đầy đủ nhưng không nhuộm đỏ cổng; dọn xong thì nâng P8 lên mức chặn
    bằng khai báo, không phải sửa mã.
    """
    root = get_repo_root()
    try:
        blocking, warn = run_all_checks(root)
    except Exception as exc:        # lỗi hạ tầng của CHÍNH phép quét: mã thoát 1 dành cho CHẶN thật, không để một traceback khoá commit
        print(f"[repo-consistency] lỗi hạ tầng ({exc.__class__.__name__}: {exc}) — phép quét nhất quán KHÔNG chạy xong, "
              f"commit vẫn đi tiếp.")
        return 0
    if not blocking and not warn:
        print("[repo-consistency] OK — tài liệu nguồn tra cứu khớp filesystem.")
        return 0
    if blocking:
        print("[repo-consistency] CHẶN — lệch phải sửa trước khi commit:")
        for m in blocking:
            print("  - " + m)
    if warn:
        print(f"[repo-consistency] NHẮC — {len(warn)} nợ tồn đọng, KHÔNG chặn commit:")
        for m in warn:
            print("  - " + m)
    return 1 if blocking else 0


def selftest() -> int:
    """Tự kiểm phần NHẬN DIỆN lệnh commit và phần phát hiện tầng git đã nối (không chạy phép quét nặng)."""
    import tempfile
    bad = 0

    def check(name: str, cond: bool) -> None:
        nonlocal bad
        if cond:
            print(f"  ok    {name}")
        else:
            bad += 1
            print(f"  FAIL  {name}")

    here = str(Path(__file__).resolve().parent.parent)
    for cmd, want in [
        ("git commit -m x", (True, False)), ("git commit --no-verify -m x", (True, True)), ("git commit -nm x", (True, True)),
        ("git commit -am x", (True, False)), ("git add . && git commit -m x", (True, False)),
        ("git -C sub commit -m x", (True, False)), ("echo git commit", (False, False)),
        ("git log --grep=commit", (False, False)), ("git status", (False, False)),
        ("cat <<'EOF'\ngit commit -m trong-noi-dung\nEOF", (False, False)),
        ("git commit --no-verif -m x", (True, True)), ("git -c core.hooksPath=/dev/null commit -m x", (True, True)),
        ("GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git commit -m x", (True, True)),
        ("git commit -m done --no-verify", (True, True)),
        ("git commit -m '- nâng cấp cổng'", (True, False)), ("git commit -m 'feat: x' -m '- nhắc thêm cổng'", (True, False)),
        ("git commit -am '- ngắn gọn'", (True, False)), ("git commit --message '- nâng' --amend", (True, False)),
    ]:
        check(f"nhận diện lệnh: {cmd.splitlines()[0][:50]} → {want}", inspect_commit(cmd, here) == want)

    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "r"
        (repo / ".githooks").mkdir(parents=True)
        try:
            subprocess.run(["git", "init", "-q"], cwd=str(repo), check=True, capture_output=True, timeout=30)
        except Exception:
            print("  (bỏ qua phần tầng git: không chạy được git init)")
            print(f"[repo-consistency] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
            return 1 if bad else 0
        hook = repo / ".githooks" / "pre-commit"
        hook.write_text("#!/bin/sh\npython scripts/repo_consistency_guard.py --scan\n", encoding="utf-8")
        os.chmod(hook, 0o755)

        def cfg(value: str | None) -> None:
            if value is None:
                subprocess.run(["git", "-C", str(repo), "config", "--unset", "core.hooksPath"], capture_output=True)
            else:
                subprocess.run(["git", "-C", str(repo), "config", "core.hooksPath", value], check=True, capture_output=True)

        check("chưa trỏ core.hooksPath → tầng git CHƯA quét (cổng này vẫn quét)", not git_layer_runs_scan(repo))
        cfg(".githooks")
        check("core.hooksPath=.githooks và hook gọi cổng → tầng git quét (cổng này nhường)", git_layer_runs_scan(repo))
        cfg("noi-khac")
        check("core.hooksPath trỏ nơi khác → không tính", not git_layer_runs_scan(repo))
        cfg(".githooks")
        hook.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        check("hook không gọi cổng này → chưa ai quét", not git_layer_runs_scan(repo))
        hook.write_text("#!/bin/sh\n# repo_consistency_guard.py --scan (đã tắt)\nexit 0\n", encoding="utf-8")
        check("hook chỉ nhắc tên cổng trong chú thích → chưa ai quét", not git_layer_runs_scan(repo))
        hook.write_text('#!/bin/sh\nGUARD=scripts/repo_consistency_guard.py\n"$PY" "$GUARD" --scan\n', encoding="utf-8")
        check("hook gọi cổng qua biến + --scan → tầng git quét", git_layer_runs_scan(repo))
        os.chmod(hook, 0o755)
    check("repo thật: tầng git nối đúng → cổng này nhường (nếu máy đã chạy setup.py)",
          git_layer_runs_scan(Path(here)) in (True, False))        # chỉ kiểm không nổ; kết quả phụ thuộc máy đã setup chưa

    import contextlib
    import io
    real_checks = globals()["run_all_checks"]

    def boom(_root):
        raise RuntimeError("giả lập lỗi hạ tầng")

    globals()["run_all_checks"] = boom
    try:
        with contextlib.redirect_stdout(io.StringIO()) as out:
            rc = scan()
    finally:
        globals()["run_all_checks"] = real_checks
    check("phép quét nổ vì lỗi hạ tầng → báo rõ, thoát 0 (không khoá commit)", rc == 0 and "lỗi hạ tầng" in out.getvalue())
    globals()["run_all_checks"] = lambda _root: (["giả lập chặn"], [])
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            rc_block = scan()
    finally:
        globals()["run_all_checks"] = real_checks
    check("phép quét thấy lệch mức CHẶN → vẫn thoát 1", rc_block == 1)
    print(f"[repo-consistency] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--scan":
        raise SystemExit(scan())
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())
