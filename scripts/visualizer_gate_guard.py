#!/usr/bin/env python3
"""Claude Code PreToolUse hook — chặn việc tự tay dựng HIỆN VẬT TRỰC QUAN khi CHƯA gọi skill `visualizer`.

Lớp lỗi cần chặn: agent được nhờ "cho anh xem", "dựng dashboard", "làm bảng so sánh" rồi
tự viết thẳng một file .html — bỏ qua toàn bộ chuẩn dựng hình của dự án (typography-led
layout, chart styling, quy tắc không bóp méo số) sống trong skill `visualizer`. Mỗi tool-call
riêng lẻ đều hợp lệ nên không cổng nào thấy; cái sai nằm ở chỗ THIẾU một bước.

Chính sách: mọi hiện vật trực quan — file .html giao cho người đọc, và mọi bản publish
Artifact dạng .html — phải đi qua skill `visualizer`.

LỖ HỔNG VỎ SHELL (vá 17/09/2026). Bản đầu chỉ canh ba tool Write/Edit/Artifact, nên một
lệnh Bash/PowerShell ghi thẳng .html vào vùng báo cáo đi lọt hoàn toàn — `cat > … <<EOF`,
`python -c "open(...,'w')"`, hay một script dùng-một-lần ở scratchpad. Cùng lớp lỗi, chỉ
khác đường vào. Nay canh hai tầng:
  · TRƯỚC (PreToolUse Bash|PowerShell) — quét chữ của lệnh: có đường dẫn .html thuộc vùng
    canh VÀ có dấu hiệu GHI (redirect, tee, heredoc, cp/mv, Out-File/Set-Content,
    trình thông dịch chạy code nội tuyến, curl -o…) → chặn.
  · SAU (PostToolUse Bash|PowerShell) — lưới vét: file .html trong vùng canh vừa được tạo
    /sửa trong lúc lệnh chạy mà không mang marker → báo ngược cho Claude. Tầng này bắt
    đúng ca mà quét chữ không thấy: script sinh file, đường dẫn nằm trong script.
    Miễn trừ (vá 29/10/2026): lệnh git dời cây làm việc (merge/pull/checkout/…) ghi file
    xuống mà file đó đã được theo dõi và trùng commit HEAD → là nội dung ĐÃ COMMIT của
    người khác, không phải hiện vật vừa sinh. Xem `drop_git_delivered`.

BỘ DỰNG ĐÃ DUYỆT ĐƯỢC MIỄN. Lệnh gọi một script đã commit dưới `scripts/` hoặc `tools/`
(`ua_weekly/render.py`, `ua_portfolio/run.py`, `asa_category_report.py`,
`competitor_report_build.py`…) được cho qua CẢ HAI tầng: nó chính là
"chuẩn dựng hình" mà cổng đang bảo vệ, chặn nó là bắt viết lại thứ đã có khuôn. Đây cũng là
lối đi vòng còn lại: ghi generator vào `scripts/` rồi chạy. Chấp nhận có chủ ý — thứ nằm
trong `scripts/` là hạ tầng đã commit, nhìn thấy được khi review, khác hẳn file dùng-một-lần.

Điều kiện mở cổng (chỉ cần MỘT):
  1. Phiên này đã gọi skill `visualizer` (đọc transcript, tìm tool-call Skill hoặc /visualizer).
  2. Nội dung sắp ghi mang dấu hiệu do visualizer sinh (marker HTML comment).

Phạm vi chặn CÓ CHỦ Ý HẸP — chỉ nơi hiện vật giao-cho-người-đọc sống:
  Reports/**/*.html · Finalized/**/*.html · *.html ở gốc repo · Artifact publish file .html
KHÔNG chặn hạ tầng: scripts/** (web UI, template, bản build), tools/**, .claude/**, .agents/**,
references/**, product-info/**, templates/**, docs/**, Raw Data/**, test-results/**.
Lý do tách: các thư mục đó chứa giao diện công cụ và bản dựng sẵn, không phải sản phẩm trực quan.

Phạm vi đó được đọc theo BỐ CỤC LOGIC, không theo chỗ đứng vật lý (sửa 22/08/2026 — lỗi N8):
`products/<MÃ>/Reports/…` và `Portfolio/Reports/…` được bóc tiền tố bố cục rồi mới đối chiếu,
nên một bộ luật phủ cả ba bố cục. Trước bản sửa, danh sách neo gốc repo trong khi dashboard
thật đã dời vào products/<MÃ>/Reports/Visual/ — cổng cho qua toàn bộ mà không ai thấy.

Fail-open by design: input lỗi / thiếu transcript / exception → exit 0, KHÔNG chặn.
Chặn cứng bằng exit 2 (Claude Code coi exit 2 ở PreToolUse là chặn), giống report_lint.py.

Dùng tay:
    python scripts/visualizer_gate_guard.py --selftest
"""
from __future__ import annotations

import fnmatch
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


GATED_TOOLS = {"Write", "Edit", "Artifact"}
SHELL_TOOLS = {"Bash", "PowerShell"}

# Nơi hiện vật trực quan GIAO CHO NGƯỜI ĐỌC sống → phải qua visualizer.
GATED_GLOBS = (
    "Reports/*.html",
    "Finalized/*.html",
)

# Hạ tầng / bản tự sinh — không phải sản phẩm trực quan, không chặn.
ALLOW_PREFIXES = (
    "scripts/",
    "tools/",
    ".claude/",
    ".agents/",
    "references/",
    "product-info/",  # brand asset của sản phẩm (xưa ở references/product-info/)
    "templates/",
    "docs/",
    "Raw Data/",
    "Audited/",
    "test-results/",
    ".codex/",
)
ALLOW_EXACT = ()

# BẢN TỰ SINH từ bộ dựng đã được duyệt của chính repo — KHÔNG phải "tự viết .html tay",
# nên không thuộc lớp lỗi mà cổng này canh. Cổng sinh ra để chặn việc bỏ qua chuẩn dựng
# hình; một trang do chính bộ dựng chuẩn sinh ra thì đã đi qua chuẩn đó rồi.
#
# Vì sao phải có mục này (23/08/2026): cổng chặn trang duyệt của bộ ảnh cửa hàng
# (`scripts/aso_listing/` → `build_review_gallery.py`), nên link duyệt không publish được
# và người chạy quay sang đưa ĐƯỜNG DẪN FILE — đúng thứ mà SKILL.md bước 5.5 cấm
# ("KHÔNG bắt user mò folder tạm"). Cổng chặn nhầm thì người ta đi vòng, và cái đi vòng
# đó lặng lẽ thành thói quen.
#
# Bộ dựng báo cáo danh mục UA (`scripts/ua_portfolio/`) cũng thuộc nhóm này, và nó đi qua
# cổng CHẶT HƠN cổng này canh: cổng ba tầng (khuôn + dữ liệu + trang thật, gồm cả mở bản
# artifact trong trình duyệt và đòi 0 lỗi JS), 79 phép đục lỗ, và `visual_lint` 0 FAIL —
# xem `.claude/rules/ua-portfolio-report.md`. Bắt nó "gọi visualizer" là bắt viết lại một
# trang đã có khuôn khoá cứng, tức phá đúng thứ luật của nó đang bảo vệ.
#
# HẬU TỐ BỘ SÂN (03/09/2026): bộ dựng đó nay dựng được TRANG MỘT SÂN (`run.py --interactive
# --stages biz`), và tên file mang thêm hậu tố `-biz` / `-ua` / `-arppu` / `-cr` (đủ bộ thì
# KHÔNG hậu tố, tên giữ nguyên như cũ). Không nới biểu thức theo thì cổng chặn đúng những bản
# do chính bộ dựng đã-được-duyệt sinh ra, và người chạy lại quay sang đưa đường dẫn file —
# đúng cái vòng mà mục này sinh ra để đóng.
ALLOW_GENERATED_RE = re.compile(
    r"(?:^|/)Reports/ASO/_jobs/[^/]+/review\.html$"
    r"|(?:^|/)Reports/Visual/(?:all_visual_ua_\d{6}_portfolio(?:-explore(?:-tables)?)?"
    r"(?:-[a-z]+(?:\+[a-z]+)*)?"
    r"|artifact_ua_portfolio(?:_explore)?(?:-[a-z]+(?:\+[a-z]+)*)?_\d{6})"
    r"_\d{4}-\d{2}-\d{2}_\d{4}-\d{2}-\d{2}\.html$", re.IGNORECASE)

# Tiền tố BỐ CỤC — phần đường dẫn nói "file này của sản phẩm nào / tầng nào", không nói
# "file này là loại gì". Bóc nó ra rồi mới đối chiếu luật, để một bộ luật phủ cả ba bố cục:
# gốc repo (di sản) · products/<MÃ>/ · Portfolio/ (tầng danh mục). Mã sản phẩm theo hình dạng
# registry đang dùng: chữ/số, 2–8 ký tự, có ít nhất một chữ cái — KHÔNG đòi ký tự đầu là
# chữ cái, nếu không thì sản phẩm mã bắt đầu bằng số (4E, 4U) rơi khỏi cổng mà không báo.
LAYOUT_PREFIX_RE = re.compile(
    r"^(?:products/(?=[A-Za-z0-9]*[A-Za-z])[A-Za-z0-9]{2,8}|Portfolio)/")

# Dấu hiệu file do visualizer sinh (skill chèn khi dựng). Cho phép ghi lại mà không cần
# gọi lại skill — ví dụ script hậu kỳ chỉnh sửa chính file nó vừa dựng.
MARKER_RE = re.compile(r"<!--\s*visualizer\b", re.IGNORECASE)

# Dấu hiệu phiên đã gọi skill visualizer. Bắt cả 2 đường: tool Skill và slash command.
SKILL_CALL_RE = re.compile(
    r'"name"\s*:\s*"Skill".{0,400}?"skill"\s*:\s*"visualizer"'
    r'|"skill"\s*:\s*"visualizer".{0,400}?"name"\s*:\s*"Skill"'
    r'|<command-name>\s*/?visualizer\s*</command-name>',
    re.IGNORECASE | re.DOTALL,
)


# ── Lớp vỏ shell ──────────────────────────────────────────────────────────────
# Dấu hiệu lệnh có Ý ĐỊNH GHI. Chỉ xét khi trong lệnh đã có một đường dẫn .html thuộc
# vùng canh, nên không cần chặt: `cat`, `grep`, `start`, `git add` không nằm ở đây và
# vì thế đọc/mở/stage một dashboard vẫn đi qua bình thường.
WRITE_INTENT_RE = re.compile(
    r">>?\s*['\"]?[^|&;\s'\"]*\.html"              # > x.html   ·   >> x.html
    r"|\btee\b"
    r"|\b(?:cp|mv|install)\b"
    r"|\b(?:curl|wget)\b[^|;&]*\s-(?:o|O|-output)\b"
    r"|\b(?:Copy-Item|Move-Item|New-Item|Out-File|Set-Content|Add-Content)\b"
    r"|\b(?:python3?|node|perl|ruby|sh|bash|pwsh|powershell)\b[^|;&]*\s-[ceEp]\b"
    r"|\b(?:python3?|node|perl|ruby)\b[^|;&]*<<"      # heredoc rót vào trình thông dịch
    r"|<<-?\s*['\"]?\w*EOF"                           # heredoc nói chung
    r"|open\s*\([^)]*['\"][wa]"                       # open(..., 'w')
    r"|write_text\s*\(|writeFileSync|WriteAllText",
    re.IGNORECASE,
)

# Token đường dẫn .html trong chuỗi lệnh — bản trần và bản trong dấu nháy (path có dấu cách).
HTML_TOKEN_RE = re.compile(r"[^\s'\"`<>|&;()]+\.html\b", re.IGNORECASE)
HTML_QUOTED_RE = re.compile(r"""['\"]([^'\"]+\.html)['\"]""", re.IGNORECASE)

# Script đã commit của repo = bộ dựng đã duyệt. Nhận theo đường dẫn + phải CÓ THẬT trên đĩa,
# để một tên bịa không mở được cổng.
BUILDER_SCRIPT_RE = re.compile(
    r"(?:^|[\s'\"=(])((?:scripts|tools)/[A-Za-z0-9_\-./]+\.(?:py|mjs|js|ps1|sh))",
    re.IGNORECASE,
)

# Nơi hiện vật trực quan có thể mọc ra — dùng cho lưới vét sau khi lệnh chạy.
SWEEP_GLOBS = (
    "*.html",
    "Reports/**/*.html",
    "Finalized/**/*.html",
    "products/*/Reports/**/*.html",
    "products/*/Finalized/**/*.html",
    "Portfolio/Reports/**/*.html",
    "Portfolio/Finalized/**/*.html",
)

# Biên độ đồng hồ giữa lúc cổng-trước đóng mốc và lúc file được ghi.
SWEEP_SKEW_SEC = 2.0


def get_repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


def to_repo_relative_posix(file_path: str, root: Path) -> str:
    """Path tương đối repo root dạng posix. Trả chuỗi đã chuẩn hoá nếu nằm ngoài repo."""
    try:
        p = Path(file_path)
        if not p.is_absolute():
            p = root / p
        return p.resolve(strict=False).relative_to(root.resolve(strict=False)).as_posix()
    except Exception:
        return file_path.replace("\\", "/").lstrip("./")


def logical_forms(rel: str) -> tuple:
    """Đường dẫn ở dạng gốc + dạng đã bóc tiền tố bố cục (nếu có)."""
    m = LAYOUT_PREFIX_RE.match(rel)
    tail = rel[m.end():] if m else ""
    return (rel, tail) if tail else (rel,)


def is_gated_path(rel: str) -> bool:
    """True nếu đường dẫn là hiện vật trực quan giao-cho-người-đọc (mọi bố cục)."""
    if not rel.lower().endswith(".html"):
        return False
    forms = logical_forms(rel)
    for form in forms:
        if form in ALLOW_EXACT:
            return False
        if any(form.startswith(pre) for pre in ALLOW_PREFIXES):
            return False
        if ALLOW_GENERATED_RE.search(form):
            return False
    for form in forms:
        # .html ngay ở gốc phạm vi (không còn dấu /) → là hiện vật, chặn.
        if "/" not in form:
            return True
        if any(fnmatch.fnmatch(form, g) for g in GATED_GLOBS):
            return True
    return False


def session_called_visualizer(transcript_path: str | None) -> bool:
    """Đọc transcript phiên, tìm dấu hiệu skill visualizer đã được gọi."""
    if not transcript_path:
        return False
    try:
        p = Path(transcript_path)
        if not p.is_file():
            return False
        # Transcript có thể rất lớn — đọc theo dòng, dừng sớm khi thấy.
        with p.open(encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if "visualizer" in line and SKILL_CALL_RE.search(line):
                    return True
    except Exception:
        return False
    return False


def _command_of(event: dict) -> str:
    tool_input = event.get("tool_input") or {}
    if not isinstance(tool_input, dict):
        return ""
    v = tool_input.get("command")
    return v if isinstance(v, str) else ""


def is_repo_builder(command: str, root: Path) -> bool:
    """Lệnh có gọi một script đã commit dưới scripts/ hoặc tools/ không.

    Script đó CHÍNH LÀ chuẩn dựng hình mà cổng đang bảo vệ, nên nó được miễn — giống hệt
    cách ALLOW_GENERATED_RE miễn các bản do bộ dựng đã duyệt sinh ra, chỉ khác là nhận
    theo NGƯỜI DỰNG thay vì theo tên file, vì lúc lệnh chưa chạy thì chưa có tên file.
    Bắt buộc script phải CÓ THẬT trên đĩa: một tên bịa không mở được cổng.
    """
    probe = command.replace("\\", "/")
    for m in BUILDER_SCRIPT_RE.finditer(probe):
        cand = m.group(1)
        try:
            if (root / cand).is_file():
                return True
        except OSError:
            continue
    return False


def gated_paths_in_command(command: str, root: Path) -> list:
    """Đường dẫn .html thuộc vùng canh xuất hiện trong lệnh, CHỈ KHI lệnh có ý định ghi."""
    if not WRITE_INTENT_RE.search(command):
        return []
    # `git commit` KHÔNG ghi hiện vật trực quan — nó ghi lịch sử. Nhưng chữ trong message
    # thường nhắc tới đường dẫn .html, và một cặp `>` bất kỳ trong cùng message là đủ để
    # quét-chữ kết luận "có ý định ghi". Đo 22/09/2026: cổng chặn đúng lượt commit đang mô
    # tả bản vá `.gitattributes` vì message có chuỗi `*.html`. Cổng chặn nhầm thì người ta
    # đi vòng, và đường vòng lặng lẽ thành thói quen.
    if re.search(r"\bgit\s+(?:commit|tag|notes)\b", command):
        return []
    # Cùng lớp lỗi, đường khác: soạn VĂN BẢN bằng heredoc (`cat > msg.txt <<EOF ... EOF`).
    # Thứ bị ghi là ĐÍCH của dấu `>`; tên .html nhắc trong thân heredoc chỉ là chữ. Đích
    # không thuộc vùng canh thì lệnh không ghi hiện vật trực quan nào; đích LÀ .html trong
    # vùng canh thì vẫn chặn như cũ. Đo 01/10/2026: cổng chặn đúng lượt soạn message commit
    # mô tả trang dashboard vừa dựng — chặn nhầm thì người ta đi vòng, và đường vòng lặng
    # lẽ thành thói quen.
    heredoc = re.match(r"\s*(?:cat\s*>+|tee(?:\s+-a)?)\s*(\S+)\s*<<", command)
    if heredoc:
        target = to_repo_relative_posix(heredoc.group(1).strip().strip("'\""), root)
        if not is_gated_path(target):
            return []
    probe = command.replace("\\", "/")
    raw = set(HTML_QUOTED_RE.findall(probe))
    raw |= set(HTML_TOKEN_RE.findall(probe))
    hits = []
    for tok in sorted(raw):
        tok = tok.strip().strip("'\"")
        if not tok:
            continue
        # `*.html`, `**/*.html` là MẪU (khai trong .gitattributes, trong tài liệu), không
        # phải một file sắp bị ghi. Không lọc thì mọi lệnh nhắc tới mẫu đều bị chặn oan.
        if "*" in tok or "?" in tok or tok.startswith("."):
            continue
        rel = to_repo_relative_posix(tok, root)
        if is_gated_path(rel) and rel not in hits:
            hits.append(rel)
    return hits


def state_path(session_id: str) -> Path:
    slug = re.sub(r"[^A-Za-z0-9_-]", "", session_id or "nosession")[:64]
    return Path(tempfile.gettempdir()) / f"claude_visualizer_gate_{slug}.json"


def mark_shell_start(event: dict, builder: bool) -> None:
    """Đóng mốc thời gian trước khi lệnh chạy, để lưới vét sau biết cái gì là MỚI."""
    try:
        state_path(event.get("session_id") or "").write_text(
            json.dumps({"ts": time.time(), "builder": bool(builder)}),
            encoding="utf-8",
        )
    except Exception:
        pass


def read_state(session_id: str) -> dict | None:
    try:
        p = state_path(session_id or "")
        if not p.is_file():
            return None
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def head_of(path: Path, nbytes: int = 4096) -> str:
    try:
        with path.open(encoding="utf-8", errors="replace") as fh:
            return fh.read(nbytes)
    except Exception:
        return ""


def sweep_gated_after(root: Path, t0: float) -> list:
    """Hiện vật .html trong vùng canh vừa được tạo/sửa sau mốc t0, không mang marker."""
    cutoff = t0 - SWEEP_SKEW_SEC
    found = []
    for pat in SWEEP_GLOBS:
        try:
            paths = root.glob(pat)
        except Exception:
            continue
        for p in paths:
            try:
                if not p.is_file() or p.stat().st_mtime < cutoff:
                    continue
                rel = p.resolve().relative_to(root.resolve()).as_posix()
            except Exception:
                continue
            if not is_gated_path(rel) or rel in found:
                continue
            if MARKER_RE.search(head_of(p)):
                continue
            found.append(rel)
    return found


# Lệnh git DỜI cây làm việc theo lịch sử: file nó ghi xuống là nội dung đã commit của ai đó,
# không phải hiện vật vừa sinh. Lưới vét chỉ nhìn giờ sửa file nên không phân biệt được hai
# loại này. Đo 29/10/2026: `git merge --ff-only origin/main` kéo 3 prototype paywall AA của
# đồng đội về, cổng báo "VI PHẠM" và bảo xoá file đã commit. Chỉ nhận khi CÓ cả điều kiện
# thứ hai ở `drop_git_delivered` (file được theo dõi + không lệch HEAD), nên một script sinh
# file rồi nối `&& git merge` vẫn bị bắt vì file của nó còn lệch HEAD / chưa theo dõi.
GIT_WORKTREE_MOVE_RE = re.compile(
    r"\bgit\b(?:\s+(?:-[Cc]\s+\S+|--[\w-]+(?:=\S+)?))*\s+"
    r"(?:merge|pull|checkout|switch|rebase|reset|restore|stash|cherry-pick|revert)\b",
    re.IGNORECASE,
)


def drop_git_delivered(root: Path, hits: list, command: str) -> list:
    """Bỏ khỏi `hits` những file do git vừa ghi xuống (đã commit, không lệch HEAD).

    Cần ĐỦ hai điều kiện: lệnh là git dời cây làm việc, và `git status` không thấy file đó
    lệch (không sửa, không untracked, không ignored). Mọi lỗi (không có git, không phải
    repo, root không phải gốc repo, quá thời gian) → trả nguyên `hits`: không biết chắc thì
    giữ hành vi cũ, không mở thêm lỗ cho cổng.
    """
    if not hits or not GIT_WORKTREE_MOVE_RE.search(command):
        return hits
    dirty = set()
    try:
        prefix = subprocess.run(
            ["git", "rev-parse", "--show-prefix"], cwd=str(root),
            capture_output=True, timeout=20, check=True,
        ).stdout.decode("utf-8", errors="replace").strip()
        if prefix:
            return hits  # root nằm trong thư mục con của repo → đường dẫn lệch nhau, đừng đoán
        for i in range(0, len(hits), 40):
            out = subprocess.run(
                ["git", "--literal-pathspecs", "-c", "core.quotepath=off", "status",
                 "--porcelain", "-z", "--untracked-files=all", "--ignored", "--",
                 *hits[i:i + 40]],
                cwd=str(root), capture_output=True, timeout=20, check=True,
            ).stdout.decode("utf-8", errors="replace")
            for entry in out.split("\0"):
                if len(entry) > 3:
                    dirty.add(entry[3:])
    except Exception:
        return hits
    return [h for h in hits if h in dirty]


def target_path(event: dict) -> str:
    tool_input = event.get("tool_input") or {}
    if not isinstance(tool_input, dict):
        return ""
    for key in ("file_path", "path"):
        v = tool_input.get(key)
        if isinstance(v, str) and v:
            return v
    return ""


def content_of(event: dict) -> str:
    tool_input = event.get("tool_input") or {}
    if not isinstance(tool_input, dict):
        return ""
    for key in ("content", "new_string"):
        v = tool_input.get(key)
        if isinstance(v, str):
            return v
    return ""


DENY_MSG = """[visualizer-gate] CHẶN: đang dựng hiện vật trực quan mà chưa gọi skill `visualizer`.
  File: {rel}

Chính sách dự án: mọi thứ cần trực quan hoá (dashboard, editorial report, chart, Artifact HTML)
phải đi qua skill `visualizer` — nó giữ chuẩn dựng hình của dự án: layout dẫn bằng typography,
chart styling, và quy tắc không bóp méo số. Tự viết .html là bỏ qua toàn bộ phần đó.

Cách đi tiếp: gọi skill `visualizer` rồi để nó dựng, thay vì tự viết file.
Nếu file này KHÔNG phải sản phẩm trực quan (giao diện công cụ, bản tự sinh) thì chỗ đúng của nó
là scripts/ hoặc tools/ — không phải Reports/ hay gốc repo."""


DENY_SHELL_MSG = """[visualizer-gate] CHẶN: lệnh này ghi hiện vật trực quan mà chưa gọi skill `visualizer`.
  File: {rel}

Đổi đường vào (shell thay vì Write) không đổi luật. Mọi dashboard / editorial report / chart
giao cho người đọc phải đi qua skill `visualizer` — nó giữ chuẩn dựng hình của dự án: layout
dẫn bằng typography, chart styling, và quy tắc không bóp méo số.

Cách đi tiếp: gọi skill `visualizer` rồi để nó dựng.
Nếu đây là bộ dựng chuẩn của repo thì script phải sống trong scripts/ và được gọi từ đó —
bộ dựng đã commit trong scripts/ được miễn cổng, script dùng-một-lần ở thư mục tạm thì không."""


POST_MSG = """[visualizer-gate] VI PHẠM: lệnh vừa chạy đã sinh hiện vật trực quan mà không qua skill `visualizer`.
  File mới/vừa đổi: {rel}

Quét chữ của lệnh không thấy (đường dẫn nằm bên trong script), nhưng lưới vét sau khi chạy
thì thấy. Chính sách không đổi: dashboard / editorial report / chart giao cho người đọc phải
đi qua `visualizer`.

Cách sửa: xoá file vừa sinh, gọi skill `visualizer` rồi dựng lại.
Nếu đây là bộ dựng chuẩn của repo thì đưa script vào scripts/ và chạy từ đó."""


def decide_shell(event: dict) -> str | None:
    """Cổng TRƯỚC cho Bash/PowerShell — quét chữ của lệnh, đồng thời đóng mốc cho lưới vét."""
    command = _command_of(event)
    if not command.strip():
        return None
    root = get_repo_root()
    builder = is_repo_builder(command, root)
    mark_shell_start(event, builder)
    if builder:
        return None
    hits = gated_paths_in_command(command, root)
    if not hits:
        return None
    if session_called_visualizer(event.get("transcript_path")):
        return None
    return DENY_SHELL_MSG.format(rel="\n        ".join(hits))


def decide_post(event: dict) -> str | None:
    """Cổng SAU cho Bash/PowerShell — lưới vét hiện vật vừa mọc ra trong lúc lệnh chạy."""
    if event.get("tool_name") not in SHELL_TOOLS:
        return None
    st = read_state(event.get("session_id") or "")
    if not st or st.get("builder"):
        return None  # không có mốc → fail-open; bộ dựng đã duyệt → miễn
    ts = st.get("ts")
    if not isinstance(ts, (int, float)):
        return None
    root = get_repo_root()
    hits = drop_git_delivered(root, sweep_gated_after(root, float(ts)), _command_of(event))
    if not hits:
        return None
    if session_called_visualizer(event.get("transcript_path")):
        return None
    return POST_MSG.format(rel="\n                   ".join(hits))


def decide(event: dict) -> str | None:
    """Trả message chặn, hoặc None nếu cho qua."""
    tool = event.get("tool_name")
    if tool in SHELL_TOOLS:
        return decide_shell(event)
    if tool not in GATED_TOOLS:
        return None
    rel_raw = target_path(event)
    if not rel_raw:
        return None
    root = get_repo_root()
    rel = to_repo_relative_posix(rel_raw, root)
    if not is_gated_path(rel):
        return None
    if MARKER_RE.search(content_of(event)):
        return None
    if session_called_visualizer(event.get("transcript_path")):
        return None
    return DENY_MSG.format(rel=rel)


def main() -> int:
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            return 0
        hook = event.get("hook_event_name") or "PreToolUse"
        msg = decide_post(event) if hook == "PostToolUse" else decide(event)
        if msg:
            print(msg, file=sys.stderr)
            return 2
        return 0
    except Exception:
        return 0


def _selftest_codes() -> tuple:
    """Hai mã sản phẩm THẬT đọc từ đĩa lúc chạy, thay cho mã gõ cứng trong ca thử.

    Ưu tiên mã MỞ ĐẦU BẰNG CHỮ SỐ nếu danh mục có: đúng nhóm mã từng rơi khỏi cổng vì
    `LAYOUT_PREFIX_RE` đòi ký tự đầu là chữ cái (lỗi phát hiện 21/09/2026). Ca thử khoá vào
    một mã cố định thì lần nới hình dạng mã kế tiếp lại tắt cổng trong im lặng y hệt.
    Fail-open: không đọc được `products/` thì lùi về hai mã giả đúng hình dạng.
    """
    try:
        codes = sorted(p.name for p in (get_repo_root() / "products").iterdir()
                       if p.is_dir() and not p.name.startswith((".", "_")))
    except Exception:
        codes = []
    numeric_first = [c for c in codes if c[:1].isdigit()]
    alpha_first = [c for c in codes if not c[:1].isdigit()]
    first = (numeric_first or alpha_first or ["4X"])[0]
    rest = [c for c in (alpha_first or codes) if c != first] or ["ZZ"]
    return first, rest[0]


def selftest() -> int:
    _P1, _P2 = _selftest_codes()
    cases = [
        # (rel path, gated?)
        ("Reports/Visual/jp/2026/dashboard.json", False),
        ("Reports/Visual/jp/2026/dashboard.html", True),
        ("Reports/Campaigns/all/2026/01/recap.html", True),
        ("Finalized/brand-onepager.html", True),
        ("adhoc-chart.html", True),
        ("scripts/banner/editor.html", False),
        ("tools/asc-mcp/preview.html", False),
        ("references/product-info/creative-refs/_clean-bg/a.html", False),
        ("templates/product-seed/x.html", False),
        ("docs/aso-callout-prototype/p.html", False),
        (".claude/skills/skill-creator/assets/eval_review.html", False),
        ("Reports/Business/jp/report.md", False),
        # ── bố cục đa sản phẩm: thiếu đúng nhóm ca này nên lỗi N8 sống sót ──
        (f"products/{_P1}/Reports/Visual/jp/2026/dashboard.html", True),
        (f"products/{_P2}/Reports/Campaigns/all/2026/01/recap.html", True),
        (f"products/{_P1}/Finalized/brand-onepager.html", True),
        (f"products/{_P1}/Reports/Business/jp/report.md", False),
        (f"products/{_P1}/Raw Data/GA4/export.html", False),
        (f"products/{_P1}/product-info/creative-refs/_clean-bg/a.html", False),
        (f"products/{_P1}/Audited/x.html", False),
        # ── bản TỰ SINH của bộ dựng ảnh cửa hàng: cho qua, nhưng chỉ đúng tên review.html ──
        (f"products/{_P1}/Reports/ASO/_jobs/2026-08-en/review.html", False),
        ("Reports/ASO/_jobs/x/review.html", False),
        (f"products/{_P1}/Reports/ASO/_jobs/2026-08-en/tu-viet-tay.html", True),
        (f"products/{_P1}/Reports/ASO/review.html", True),
        # ── bản TỰ SINH của bộ dựng báo cáo danh mục UA: cho qua đúng bốn tên nó ghi ra ──
        ("Portfolio/Reports/Visual/all_visual_ua_202607_portfolio_2026-07-01_2026-07-31.html", False),
        ("Portfolio/Reports/Visual/all_visual_ua_202607_portfolio-explore_2026-07-01_2026-07-31.html", False),
        ("Portfolio/Reports/Visual/artifact_ua_portfolio_202607_2026-07-01_2026-07-31.html", False),
        ("Portfolio/Reports/Visual/artifact_ua_portfolio_explore_202607_2026-07-01_2026-07-31.html", False),
        # …nhưng KHÔNG cho qua một trang tự viết tay đặt cạnh chúng
        ("Portfolio/Reports/Visual/ua-portfolio-tu-viet.html", True),
        ("Portfolio/Reports/Visual/all_visual_ua_202607_portfolio.html", True),
        # ── mã sản phẩm MỞ ĐẦU BẰNG SỐ: bản cũ đòi ký tự đầu là chữ cái nên cả cây của
        # chúng rơi khỏi cổng mà không một tiếng động. Giữ ca này để lỗi đó không quay lại.
        ("products/9X/Reports/Visual/jp/2026/dashboard.html", True),
        ("products/9X/Raw Data/GA4/export.html", False),
        # ── tầng danh mục ──
        ("Portfolio/Reports/UA/weekly/2026-W32/index.html", True),
        ("Portfolio/Raw Data/UA/x.html", False),
    ]
    bad = 0
    for rel, want in cases:
        got = is_gated_path(rel)
        if got != want:
            bad += 1
            print(f"  FAIL  {rel}  mong {want} nhưng ra {got}")
    # Neo vào CÂY THẬT: mọi .html đang nằm trong vùng báo cáo của sản phẩm / tầng danh mục
    # phải bị canh. Ca giả có thể trôi khỏi thực tế (đúng thứ đã xảy ra); ca này thì không.
    live = list(get_repo_root().glob("products/*/Reports/**/*.html"))
    live += list(get_repo_root().glob("Portfolio/Reports/**/*.html"))
    # Trừ đúng phần đã miễn trừ có chủ ý (bản tự sinh của bộ dựng đã duyệt) — nếu không,
    # ca neo-cây-thật sẽ tự mâu thuẫn với chính allowlist ở trên.
    missed = []
    for p in live:
        rel = p.resolve().relative_to(get_repo_root().resolve()).as_posix()
        if ALLOW_GENERATED_RE.search(rel):
            continue
        if not is_gated_path(rel):
            missed.append(p)
    if missed:
        bad += 1
        print(f"  FAIL  {len(missed)}/{len(live)} hiện vật .html có thật trong cây không bị canh, "
              f"ví dụ: {missed[0]}")
    # marker mở cổng
    ev = {
        "tool_name": "Write",
        "tool_input": {"file_path": "Reports/Visual/x.html", "content": "<!-- visualizer v3 -->\n<html>"},
    }
    if decide(ev) is not None:
        bad += 1
        print("  FAIL  marker visualizer không mở được cổng")
    ev2 = {"tool_name": "Write", "tool_input": {"file_path": "Reports/Visual/x.html", "content": "<html>"}}
    if decide(ev2) is None:
        bad += 1
        print("  FAIL  file không marker, không transcript → lẽ ra phải chặn")
    ev3 = {"tool_name": "Read", "tool_input": {"file_path": "Reports/Visual/x.html"}}
    if decide(ev3) is not None:
        bad += 1
        print("  FAIL  tool Read không được chặn")
    ev4 = {"tool_name": "Write",
           "tool_input": {"file_path": f"products/{_P1}/Reports/Visual/x.html", "content": "<html>"}}
    if decide(ev4) is None:
        bad += 1
        print("  FAIL  dashboard ở products/<MÃ>/Reports không marker → lẽ ra phải chặn")
    ev5 = {"tool_name": "Write",
           "tool_input": {"file_path": f"products/{_P1}/Reports/Visual/x.html",
                          "content": "<!-- visualizer v3 -->\n<html>"}}
    if decide(ev5) is not None:
        bad += 1
        print("  FAIL  marker visualizer không mở được cổng ở products/<MÃ>/")
    # ── LỚP VỎ SHELL, cổng TRƯỚC: quét chữ của lệnh ──────────────────────────
    shell_cases = [
        # (lệnh, phải chặn?)
        ("cat > products/MA/Reports/Visual/x.html <<'EOF'\n<html>\nEOF", True),
        (f"python -c \"open('products/{_P1}/Reports/Visual/x.html','w').write(h)\"", True),
        ("echo '<html>' > Reports/adhoc.html", True),
        ("cp /tmp/a.html products/MA/Reports/Visual/b.html", True),
        ("Set-Content -Path products/MA/Reports/Visual/x.html -Value $h", True),
        ("curl -o Portfolio/Reports/Visual/x.html https://example.com", True),
        ("python scripts/khong-co-that.py > products/MA/Reports/Visual/x.html", True),
        # đọc / mở / stage một dashboard thì không đụng tới
        ("cat products/MA/Reports/Visual/x.html | head -5", False),
        ("grep -n chart products/MA/Reports/Visual/x.html", False),
        ("start products/MA/Reports/Visual/x.html", False),
        ("git add products/MA/Reports/Visual/x.html", False),
        # Chặn NHẦM cũng là hỏng: lệnh chỉ nhắc tới MẪU `*.html`, hoặc `git commit`
        # có chuỗi .html trong message, từng chặn oan đúng một lượt commit (22/09/2026).
        ("git commit -m 'fix(gate): khai *.html trong .gitattributes'", False),
        ("git commit -F msg.txt", False),
        # Soạn VĂN BẢN bằng heredoc: thứ bị ghi là ĐÍCH của `>`, tên .html trong thân
        # chỉ là chữ. Chặn oan đúng một lượt soạn message commit (01/10/2026).
        ("cat > msg.txt <<'EOF'\nDựng products/MA/Reports/Visual/x.html xong\nEOF", False),
        ("tee /tmp/note.md <<EOF\nxem Portfolio/Reports/Visual/y.html\nEOF", False),
        # …nhưng heredoc GHI THẲNG vào vùng canh thì vẫn chặn như cũ.
        ("cat > products/MA/Reports/Visual/x.html <<'EOF'\n<html></html>\nEOF", True),
        ("echo '*.html text eol=lf' >> .gitattributes", False),
        # hạ tầng, bản tự sinh — ngoài vùng canh
        ("echo '<html>' > scripts/banner/editor.html", False),
        # bộ dựng đã commit của repo được miễn (đúng thứ cổng đang bảo vệ)
        ("python scripts/ua_weekly/render.py --out "
         "Portfolio/Reports/UA/weekly/2026-W40/weekly-ua-report.html", False),
        ("python scripts/visual_lint.py products/MA/Reports/Visual/x.html", False),
        # lệnh không dính .html
        ('python -c "print(1)"', False),
    ]
    for cmd, want in shell_cases:
        ev = {"tool_name": "Bash", "tool_input": {"command": cmd}, "session_id": "selftest"}
        got = decide(ev) is not None
        if got != want:
            bad += 1
            print(f"  FAIL  [shell] {cmd[:64]!r}  mong chặn={want} nhưng ra {got}")

    extra = 0

    # Bộ dựng repo phải được ĐÁNH DẤU để lưới vét sau bỏ qua — nếu không, mỗi lần chạy
    # ua_weekly/ua_portfolio sẽ ăn một báo động giả, và người chạy sẽ học cách lờ cổng đi.
    decide({"tool_name": "Bash",
            "tool_input": {"command": "python scripts/visual_lint.py x"},
            "session_id": "selftest-builder"})
    st = read_state("selftest-builder")
    if not (st and st.get("builder")):
        bad += 1
        print("  FAIL  bộ dựng repo không được đánh dấu miễn cho lưới vét")
    extra += 1

    # ── LỚP VỎ SHELL, cổng SAU: lưới vét hiện vật vừa mọc ra ─────────────────
    root = get_repo_root()
    # Ghi thử vào sản phẩm ĐẦU TIÊN đã có sẵn `Reports/Visual/` — không tự tạo thư mục
    # trong cây sản phẩm chỉ để chạy một phép thử. Không sản phẩm nào có thì bỏ qua nhánh này.
    _probe_code = next((c for c in (_P1, _P2, *_selftest_codes())
                        if (root / "products" / c / "Reports" / "Visual").is_dir()), _P1)
    probe = root / "products" / _probe_code / "Reports" / "Visual" / "_selftest_visualizer_gate.html"
    rel_probe = f"products/{_probe_code}/Reports/Visual/_selftest_visualizer_gate.html"
    if probe.parent.is_dir():
        try:
            t0 = time.time()
            probe.write_text("<html>khong marker</html>", encoding="utf-8")
            if rel_probe not in sweep_gated_after(root, t0):
                bad += 1
                print("  FAIL  lưới vét không thấy hiện vật vừa sinh qua shell")
            probe.write_text("<!-- visualizer v3 -->\n<html>", encoding="utf-8")
            if rel_probe in sweep_gated_after(root, t0):
                bad += 1
                print("  FAIL  marker visualizer không mở được lưới vét")
            extra += 2
        finally:
            try:
                probe.unlink()
            except OSError:
                pass

    # ── git dời cây làm việc: file git vừa ghi xuống không phải hiện vật vừa sinh ──
    git_move_cases = [
        ("git merge --ff-only origin/main", True),
        ("cd x && git pull origin main", True),
        ("git -C . checkout main", True),
        ("git switch luongtd", True),
        ("git rebase origin/main", True),
        ("git stash pop", True),
        ("git commit -m 'merge xong'", False),
        ("git status", False),
        ("python scripts/foo.py && git add -A", False),
        ("python scratch/gen.py", False),
    ]
    for cmd, want in git_move_cases:
        got = bool(GIT_WORKTREE_MOVE_RE.search(cmd))
        if got != want:
            bad += 1
            print(f"  FAIL  [git-move] {cmd!r}  mong {want} nhưng ra {got}")
    extra += len(git_move_cases)

    # Cây git thật trong thư mục tạm: một file sạch (git vừa ghi), một file đã sửa, một file
    # chưa theo dõi, một file bị ignore. Chỉ file sạch được miễn — và chỉ khi lệnh là git.
    import shutil
    if shutil.which("git"):
        tmp = Path(tempfile.mkdtemp(prefix="vgate_selftest_"))
        old_env = os.environ.get("CLAUDE_PROJECT_DIR")
        try:
            def _git(*a):
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t",
                                "-c", "commit.gpgsign=false", *a],
                               cwd=str(tmp), capture_output=True, check=True)
            d = "products/ZZ/Reports/Brand"
            r_clean, r_mod = f"{d}/clean.html", f"{d}/modified.html"
            r_new, r_ign = f"{d}/untracked.html", f"{d}/ignored.html"
            (tmp / d).mkdir(parents=True)
            (tmp / ".gitignore").write_text("ignored.html\n", encoding="utf-8")
            for r in (r_clean, r_mod):
                (tmp / r).write_text("<html>cu</html>", encoding="utf-8")
            _git("init", "-q")
            _git("add", "-A")
            _git("commit", "-q", "-m", "init")
            (tmp / r_mod).write_text("<html>sua</html>", encoding="utf-8")
            (tmp / r_new).write_text("<html>moi</html>", encoding="utf-8")
            (tmp / r_ign).write_text("<html>ign</html>", encoding="utf-8")
            hits = [r_clean, r_mod, r_new, r_ign]

            if drop_git_delivered(tmp, hits, "git merge --ff-only origin/main") != [r_mod, r_new, r_ign]:
                bad += 1
                print("  FAIL  [git-drop] lệnh git: chỉ file sạch được bỏ, file sửa/mới/ignore phải giữ")
            if drop_git_delivered(tmp, hits, "python scratch/gen.py") != hits:
                bad += 1
                print("  FAIL  [git-drop] lệnh KHÔNG phải git thì không được bỏ file nào")
            no_repo = Path(tempfile.mkdtemp(prefix="vgate_selftest_norepo_"))
            try:
                if drop_git_delivered(no_repo, hits, "git merge x") != hits:
                    bad += 1
                    print("  FAIL  [git-drop] không phải repo → phải giữ nguyên (fail về hành vi cũ)")
            finally:
                shutil.rmtree(no_repo, ignore_errors=True)
            extra += 3

            # Đi hết đường hook: CLAUDE_PROJECT_DIR trỏ vào cây tạm, lưới vét sau lệnh git.
            os.environ["CLAUDE_PROJECT_DIR"] = str(tmp)
            sid = "selftest-git-move"
            state_path(sid).write_text(json.dumps({"ts": time.time() - 60, "builder": False}),
                                       encoding="utf-8")

            def _post(cmd):
                return decide_post({"tool_name": "Bash", "tool_input": {"command": cmd},
                                    "session_id": sid, "hook_event_name": "PostToolUse"})
            msg = _post("git merge --ff-only origin/main")
            if not msg or r_clean in msg or r_mod not in msg or r_new not in msg or r_ign not in msg:
                bad += 1
                print("  FAIL  [git-post] sau git merge: file sạch phải qua, file lệch HEAD vẫn bị báo")
            msg = _post("python scratch/gen.py")
            if not msg or r_clean not in msg:
                bad += 1
                print("  FAIL  [git-post] lệnh không phải git: file sạch vẫn phải bị báo như cũ")
            (tmp / r_mod).unlink()
            (tmp / r_new).unlink()
            (tmp / r_ign).unlink()
            if _post("git merge --ff-only origin/main") is not None:
                bad += 1
                print("  FAIL  [git-post] chỉ còn file git vừa ghi xuống → không được báo")
            extra += 3
        finally:
            if old_env is None:
                os.environ.pop("CLAUDE_PROJECT_DIR", None)
            else:
                os.environ["CLAUDE_PROJECT_DIR"] = old_env
            try:
                state_path("selftest-git-move").unlink()
            except OSError:
                pass
            # Object của git là file chỉ-đọc: Windows từ chối xoá nếu không gỡ cờ trước.
            def _rm_readonly(func, path, _exc):
                os.chmod(path, 0o600)
                func(path)
            shutil.rmtree(tmp, onerror=_rm_readonly)

    total = len(cases) + 6 + len(shell_cases) + extra  # +5 ca event, +1 neo cây thật
    print(f"[visualizer-gate] selftest: {total - bad}/{total} PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())
