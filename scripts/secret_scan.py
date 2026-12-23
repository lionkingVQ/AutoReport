#!/usr/bin/env python3
"""Cổng BÍ MẬT — quét các dòng THÊM vào commit tìm khoá / token / mật khẩu thật.

VÌ SAO (rà soát 28/10/2026): repo có cổng chặn lệnh, message, nhánh, trần chữ… nhưng KHÔNG cổng nào nhìn NỘI DUNG commit để
tìm bí mật. Kịch bản thật: một lượt chat có người dán token (đã gặp: token GitHub dán vào chat, file phiên lưu chữ thường),
rồi nội dung đó theo một báo cáo/KB/script vào repo. Repo lại CỐ Ý commit một số chìa để "pull về là chạy" — mỗi chìa có một
dòng khai trong sổ khoá ở `.gitignore` — nên không thể cấm mọi chuỗi giống khoá. Cổng này:
  · quét dòng THÊM (`git diff --cached -U0`) của MỌI file văn bản đổi trong commit — không giới hạn theo đuôi (git tự bỏ file
    nhị phân; file git coi là nhị phân mà đuôi không thuộc `skip_binary_extensions` — vd UTF-16 do PowerShell — thì đọc lại cả file,
    nhị phân thật thì bỏ qua). Nhóm dữ liệu (CSV, jsonl, bundle…) loại bằng
    `skip_globs`; `Raw Data/`, `Audited/` quét ở lượt thứ hai với ngân sách riêng để một mẻ dữ liệu lớn không làm mất lượt quét
    code/tài liệu;
  · file khoá riêng (`.p8` `.pem` `.key` `.p12` `id_rsa`…) mới hoặc đã sửa mà chưa khai sổ khoá → CHẶN theo TÊN (git coi `.p8`
    là nhị phân nên không có dòng nào để quét); `.pem` chứa khoá công khai thì không bị chặn;
  · BỎ QUA file nằm trong sổ khoá — đọc dòng `# <đường-dẫn> → …` ở `.gitignore` của chính commit này (khớp ĐƯỜNG DẪN ĐẦY ĐỦ, nên
    khai chìa mới và commit chìa đó cùng một lượt vẫn qua) — và file trong `allow_paths` của policy;
  · dạng khoá ĐẶC TRƯNG (khoá riêng PEM, ghp_…, AIza…, ya29.…, GOCSPX-…, sk-…, JWT…) → CHẶN, mã thoát 3;
  · dạng "tên mật khẩu = giá-trị-trông-như-thật" (kể cả `DB_PASSWORD`, `clientSecret`, `mat_khau`, URL có user:mật-khẩu) → chỉ
    NHẮC, dễ báo nhầm nên không chặn; không in ký tự nào của giá trị;
  · dòng có `secret-ok:` được bỏ qua (ví dụ minh hoạ cố ý); giá trị giữ chỗ (xxxxx, <…>, your-…, example…) không tính; ảnh nhúng
    base64 được gỡ trước khi quét (khoá đứng sau ảnh trên cùng dòng vẫn bị thấy); khoá đứng sau chuỗi `\\n` / `\\t` trong JSON
    cũng bị thấy (kể cả `\\u0027`, `\\x27`, `%27`, `ghp\\_…`); dòng dài hơn 20.000 ký tự được quét theo cửa sổ chứ không bỏ qua;
  · commit sửa chính cổng này (`scripts/secret_scan.py`, `config/secret_scan_policy.json`) phải qua `--selftest`, thất bại → CHẶN: một
    lỗi gõ trong policy không được lặng lẽ tắt cổng cho cả team (fail-open chỉ dành cho lỗi hạ tầng, không dành cho cổng hỏng).
Luật + danh sách mẫu: `config/secret_scan_policy.json` (sửa JSON, không sửa mã; mỗi mẫu khai `anchors` để lọc nhanh).

CHẠY Ở ĐÂU: `.githooks/pre-commit` → `--git-pre-commit` — phủ MỌI nguồn commit (Claude Code, terminal, IDE, Codex), không chỉ
phiên có hook. Mã thoát: 0 qua · 3 CHẶN (pre-commit chỉ tôn trọng mã 3) · mã khác = lỗi hạ tầng → bị bỏ qua.

FAIL-OPEN nhưng KHÔNG im lặng: không có git / policy hỏng / `git diff` lỗi / quá giờ / diff quá lớn → vẫn cho commit đi, nhưng
nói rõ trên stderr phần nào KHÔNG được quét. Mọi giá trị in ra đều bị che, không bao giờ in nguyên chuỗi khoá.

Không phủ: commit dùng `--no-verify` hoặc máy chưa trỏ `core.hooksPath` (cổng nhánh chặn `--no-verify` ở phiên có hook), khoá nằm trong
MESSAGE commit, commit tạo bằng rebase / cherry-pick / revert / am / merge không xung đột (git không chạy pre-commit cho chúng), file chỉ có
ở `skip_globs`. Commit kết thúc một merge CÓ xung đột thì phần của nhánh kia cũng tính là dòng thêm (so với HEAD): khoá cũ của nhánh kia bị
chặn lại — xử lý bằng `secret-ok:` hoặc sổ khoá. Đổi tên thuần (R100) không có dòng nào nên không bị quét lại.

Dùng:
    python scripts/secret_scan.py --git-pre-commit      # (.githooks/pre-commit) quét index
    python scripts/secret_scan.py --selftest
"""
from __future__ import annotations

import codecs
import fnmatch
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

POLICY_REL = Path("config") / "secret_scan_policy.json"
LEDGER_RE = re.compile(r"^#\s*(\S+)\s*(?:→|->)")
HUNK_RE = re.compile(r"^@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
BINARY_RE = re.compile(r'^Binary files (?:/dev/null|"?a/.*?"?) and (?:/dev/null|"?b/(?P<path>.*?)"?) differ$')
# Chuỗi thoát nằm trong chuỗi JSON/mã/URL: `\n` `\t` (hai ký tự: gạch chéo + chữ), `\u0027` (PowerShell 5.1 `ConvertTo-Json` viết dấu `'` như
# vậy), `\x27`, `%27`. Khoá đứng ngay sau chúng không có biên từ nên phải đổi thành khoảng trắng trước khi quét.
LITERAL_ESC_RE = re.compile(r"\\(?:[nrtfv]|u[0-9A-Fa-f]{4}|x[0-9A-Fa-f]{2})|%[0-9A-Fa-f]{2}")
ESCAPED_PUNCT_RE = re.compile(r"\\(?=[_\-])")                   # `ghp\_…` (markdown escape): bỏ gạch chéo, giữ ký tự
DATA_URI_RE = re.compile(r"data:[A-Za-z0-9.+/\-]{1,100};base64,[A-Za-z0-9+/=_\-]{40,}")
RAW_B64_RE = re.compile(r"[A-Za-z0-9+/]{200,}={0,2}")
PRIVATE_KEY_BLOB_RE = re.compile(rb"PRIVATE KEY(?: BLOCK)?-----|Private-Lines:")


# ── policy ──────────────────────────────────────────────────────────────────────────────────

def _strings(data: dict, key: str, problems: list[str]) -> list[str]:
    v = data.get(key, [])
    if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
        problems.append(f"`{key}` phải là danh sách chuỗi")
        return []
    return list(v)


BROAD_GLOBS = {"*", "**", "**/*", "*/**", "/**", ".", "./**"}


def _globs(data: dict, key: str, problems: list[str]) -> list[str]:
    """Như `_strings` nhưng bỏ mục QUÁ RỘNG (`*`, `**`…): một mục như vậy trong skip_globs/allow_paths tắt cổng cho cả repo."""
    out = []
    for g in _strings(data, key, problems):
        if g.strip() in BROAD_GLOBS:
            problems.append(f"`{key}` có mục quá rộng `{g}` (tắt cổng cho cả repo) — bỏ qua mục này")
        else:
            out.append(g)
    return out


def _positive(data: dict, key: str, default: float, problems: list[str]) -> float:
    v = data.get(key, default)
    try:
        f = float(v)
    except (TypeError, ValueError):
        f = 0.0
    if f <= 0:
        problems.append(f"`{key}` = {v!r} không hợp lệ — dùng mặc định {default}")
        return float(default)
    return f


class Policy:
    def __init__(self, data: dict):
        self.problems: list[str] = []
        pr = self.problems
        self.enabled = bool(data.get("enabled", True))
        self.ledger_file = str(data.get("ledger_file") or ".gitignore")
        inline = data.get("inline_allow")
        if not isinstance(inline, str) or len(inline.strip()) < 4 or not re.search(r"[^A-Za-z0-9]", inline):
            pr.append("`inline_allow` rỗng, quá ngắn hoặc chỉ gồm chữ-số (một từ thường gặp sẽ tắt cổng ở mọi dòng chứa nó) — dùng mặc định `secret-ok:`")
            inline = "secret-ok:"
        self.inline_allow = inline
        self.allow_paths = _globs(data, "allow_paths", pr)
        self.skip_globs = _globs(data, "skip_globs", pr)
        self.bulk_globs = _globs(data, "bulk_globs", pr)
        for g in self.skip_globs + self.bulk_globs:
            if g.startswith(":"):
                pr.append(f"glob `{g}` không được kèm magic pathspec (viết trần, cổng tự thêm `:(exclude,glob)`)")
        self.key_names = [n.lower() for n in _strings(data, "key_file_names", pr)]
        self.binary_key_names = [n.lower() for n in _strings(data, "binary_key_names", pr)]
        self.skip_binary_exts = {e.lower() for e in _strings(data, "skip_binary_extensions", pr)}
        for e in self.skip_binary_exts:
            if not e.startswith("."):
                pr.append(f"`skip_binary_extensions` có mục `{e}` không bắt đầu bằng dấu chấm")
        # (id, regex, lý do, anchors) — mẫu hỏng chỉ làm rụng chính mẫu đó (kèm cảnh báo), không tắt cả policy
        self.block = []
        for p in data.get("block_patterns", []):
            try:
                self.block.append((p["id"], re.compile(p["re"]), p.get("why", ""), tuple(p.get("anchors") or ())))
            except Exception as exc:
                pr.append(f"mẫu chặn `{p.get('id', '?')}` hỏng ({exc.__class__.__name__}: {exc}) — bỏ qua mẫu này")
        if not self.block:
            pr.append("`block_patterns` rỗng — cổng không chặn được gì")
        # (id, regex, lý do, nhãn hiển thị, đòi giá trị trông như thật, anchors viết thường)
        self.warn = []
        for p in data.get("warn_patterns", []):
            try:
                rx = re.compile(p["re"])
                if "value" not in rx.groupindex:
                    pr.append(f"mẫu nhắc `{p['id']}` thiếu nhóm `(?P<value>…)` — bỏ qua mẫu này")
                    continue
                self.warn.append((p["id"], rx, p.get("why", ""), p.get("label", ""), bool(p.get("needs_mixed_value", False)),
                                  tuple(a.lower() for a in (p.get("anchors") or ()))))
            except Exception as exc:
                pr.append(f"mẫu nhắc `{p.get('id', '?')}` hỏng ({exc.__class__.__name__}: {exc}) — bỏ qua mẫu này")
        self.block_prefilter = self._prefilter([a for _i, _r, _w, anc in self.block for a in anc],
                                               all(anc for _i, _r, _w, anc in self.block), 0)
        self.warn_prefilter = self._prefilter([a for *_x, anc in self.warn for a in anc],
                                              all(anc for *_x, anc in self.warn), re.IGNORECASE)
        self.placeholder = re.compile(data["placeholder_re"]) if data.get("placeholder_re") else None
        self.block_placeholder = re.compile(data["block_placeholder_re"]) if data.get("block_placeholder_re") else None
        self.reference_value = re.compile(data["reference_value_re"]) if data.get("reference_value_re") else None
        self.window_chars = int(_positive(data, "window_chars", 20000, pr))
        self.window_overlap = int(min(_positive(data, "window_overlap", 300, pr), self.window_chars // 2))
        self.max_bytes = int(_positive(data, "max_diff_bytes", 40_000_000, pr))
        self.max_seconds = _positive(data, "max_seconds", 12, pr)
        self.bulk_max_bytes = int(_positive(data, "bulk_max_diff_bytes", 20_000_000, pr))
        self.bulk_max_seconds = _positive(data, "bulk_max_seconds", 8, pr)
        self.max_rescan_bytes = int(_positive(data, "max_rescan_bytes", 5_000_000, pr))
        self.max_report = int(_positive(data, "max_report", 12, pr))

    @staticmethod
    def _prefilter(literals: list[str], complete: bool, flags: int):
        """Một regex gộp mọi neo: dòng không chứa neo nào thì khỏi chạy cả chục regex. Có mẫu không khai neo → không lọc."""
        if not complete or not literals:
            return None
        lits = sorted(set(literals), key=len, reverse=True)
        return re.compile("|".join(re.escape(a) for a in lits), flags)


def load_policy(root: Path = ROOT) -> Policy | None:
    try:
        return Policy(json.loads((root / POLICY_REL).read_text(encoding="utf-8-sig")))
    except Exception as exc:
        print(f"[secret-scan] KHÔNG đọc được {POLICY_REL.as_posix()} ({exc.__class__.__name__}: {exc}) — commit này KHÔNG được quét bí mật.",
              file=sys.stderr)
        return None


# ── quét một dòng ───────────────────────────────────────────────────────────────────────────

def mask(value: str) -> str:
    """Khoá có tiền tố cố định (ghp_, AIza…): 4 ký tự đầu chỉ là tiền tố. Không dùng cho giá trị mật khẩu."""
    return f"{value[:4]}…({len(value)} ký tự)"


def mixed(value: str) -> bool:
    """Giá trị trông như mật khẩu thật: có chữ và có (chữ số hoặc ký tự đặc biệt NGOÀI `_ . -`).

    Chỉ chữ + `_`/`.`/`-` là tên biến/hằng/hàm (load_app_credentials, APP-SECRET, client.get…), không phải mật khẩu.
    """
    has_alpha = any(c.isalpha() for c in value)
    has_other = any(c.isdigit() or (not c.isalnum() and c not in "_.-") for c in value)
    return has_alpha and has_other


def ledger_names(text: str) -> tuple[set[str], set[str]]:
    """(đường dẫn đầy đủ, tên file trần) khai trong sổ khoá — dòng `# <đường-dẫn> → <dùng cho việc gì>`.

    Mục có dấu `/` chỉ khớp ĐÚNG đường dẫn đó; mục không có `/` mà có đuôi (`ten.json`) khớp theo tên file ở mọi thư mục; mục
    không có `/` lẫn đuôi (chữ thường trong chú thích như `# lưu ý → …`) không tính."""
    full: set[str] = set()
    bare: set[str] = set()
    for ln in text.splitlines():
        m = LEDGER_RE.match(ln.strip())
        if m:
            p = m.group(1).strip("`'\"")
            if "/" in p:
                full.add(p)
            elif "." in p:
                bare.add(p)
    return full, bare


def is_exempt(path: str, pol: Policy, ledger: tuple[set[str], set[str]]) -> bool:
    full, bare = ledger
    if path in full or path.rsplit("/", 1)[-1] in bare:
        return True                                   # chìa chủ ý commit, đã khai trong sổ khoá
    return any(fnmatch.fnmatchcase(path, pat) for pat in pol.allow_paths)


def normalize(line: str) -> str:
    """Gỡ phần làm nhiễu trước khi quét: `\\n`, `\\t`, `\\u0027`, `%27`… trong chuỗi JSON/URL thành khoảng trắng (không thì khoá đứng ngay sau chúng
    không có biên từ), ảnh nhúng base64 thành `data:…` (không thì khoá giả nằm trong ảnh, và khoá THẬT đứng sau ảnh vẫn bị thấy)."""
    if "\\" in line or "%" in line:
        line = ESCAPED_PUNCT_RE.sub("", LITERAL_ESC_RE.sub(" ", line))
    if "base64," in line:
        line = DATA_URI_RE.sub("data:…", line)
    if len(line) >= 200:
        line = RAW_B64_RE.sub(lambda m: "…" if ("+" in m.group(0) or "/" in m.group(0)) else m.group(0), line)
    return line


def windows(text: str, size: int, overlap: int):
    if len(text) <= size:
        yield text
        return
    step = max(size - overlap, 1)
    for i in range(0, len(text), step):
        yield text[i:i + size]
        if i + size >= len(text):
            break


def scan_text(text: str, pol: Policy) -> tuple[list[tuple[str, str, str]], list[tuple[str, str, str]]]:
    """→ (chặn, nhắc) cho MỘT đoạn văn bản đã chuẩn hoá; mỗi phần tử (id mẫu, giá trị đã che, lý do)."""
    blocks: list[tuple[str, str, str]] = []
    warns: list[tuple[str, str, str]] = []
    if pol.block_prefilter is None or pol.block_prefilter.search(text):
        for pid, rx, why, anchors in pol.block:
            if anchors and not any(a in text for a in anchors):
                continue
            for m in rx.finditer(text):                   # mọi khớp, không chỉ khớp đầu: giữ chỗ đứng trước không che khoá thật
                s = m.group(0)
                if pid != "private-key" and pol.block_placeholder and pol.block_placeholder.search(s):
                    continue
                blocks.append((pid, "(khoá riêng — không in)" if pid == "private-key" else mask(s), why))
                break
    if pol.warn and (pol.warn_prefilter is None or pol.warn_prefilter.search(text)):
        low = text.lower()
        for pid, rx, why, label, need_mixed, anchors in pol.warn:
            if anchors and not any(a in low for a in anchors):
                continue
            for m in rx.finditer(text):
                val = m.group("value")
                if pol.placeholder and (pol.placeholder.search(val) or pol.placeholder.search(m.group(0))):
                    continue
                if need_mixed and not mixed(val):
                    continue
                if text[m.end("value"):m.end("value") + 1] in ("(", "[", "."):
                    continue                              # lời gọi hàm / truy cập thuộc tính, không phải giá trị
                if pol.reference_value and pol.reference_value.match(val):
                    continue                              # tham chiếu biến/hàm/URL, không phải giá trị
                name = label or (m.groupdict().get("name") or "").strip() or pid
                warns.append((pid, f"{name} = (…{len(val)} ký tự, không in giá trị)", why))
                break
    return blocks, warns


def scan_line(line: str, pol: Policy) -> tuple[list[tuple[str, str, str]], list[tuple[str, str, str]]]:
    """→ (chặn, nhắc) cho một dòng THÊM."""
    if pol.inline_allow in line:
        return [], []
    blocks: list[tuple[str, str, str]] = []
    warns: list[tuple[str, str, str]] = []
    for chunk in windows(normalize(line), pol.window_chars, pol.window_overlap):
        b, w = scan_text(chunk, pol)
        blocks += [x for x in b if x not in blocks]
        warns += [x for x in w if x not in warns]
    return blocks, warns


# ── đọc diff ────────────────────────────────────────────────────────────────────────────────

def _clean_path(p: str) -> str:
    p = p.split("\t")[0].strip().strip('"')
    return p[2:] if p.startswith("b/") else p


def parse_added(diff_text: str, binary_out: list[str] | None = None):
    """Duyệt diff -U0 → (đường-dẫn, số-dòng, nội-dung) của từng dòng THÊM.

    Đếm dòng theo tiêu đề hunk (`@@ -a,b +c,d @@`) thay vì đoán theo dấu đầu dòng: dòng nội dung bắt đầu bằng `++ `
    (diff in `+++ …`) không bị đọc nhầm thành tiêu đề file. Cắt dòng chỉ ở `\\n` (không dùng splitlines: nó cắt cả ở CR, VT, FF,
    U+2028… làm phần sau mất dấu `+`). File git coi là nhị phân → ghi đường dẫn vào `binary_out`."""
    path: str | None = None
    lineno = 0
    rem = add = 0
    for raw in diff_text.split("\n"):
        if rem > 0 or add > 0:
            if raw.startswith("\\"):
                continue                                  # `\ No newline at end of file`
            if rem > 0 and raw.startswith("-"):
                rem -= 1
                continue
            if add > 0 and raw.startswith("+"):
                add -= 1
                if path is not None:
                    yield path, lineno, raw[1:].rstrip("\r")
                lineno += 1
                continue
            rem = add = 0                                 # hunk kết thúc sớm bất thường (diff bị cắt): đọc dòng này như tiêu đề
        m = HUNK_RE.match(raw)
        if m:
            rem = int(m.group(1)) if m.group(1) is not None else 1
            lineno = int(m.group(2))
            add = int(m.group(3)) if m.group(3) is not None else 1
            continue
        if raw.startswith("diff --git "):
            path = None
        elif raw.startswith("+++ "):
            p = raw[4:].split("\t")[0].strip()
            path = None if p == "/dev/null" else _clean_path(p)
        else:
            b = BINARY_RE.match(raw)
            if b and b.group("path") and binary_out is not None:
                binary_out.append(b.group("path"))


def run_diff(root: Path, pathspecs: list[str], max_bytes: int, max_seconds: float) -> tuple[str, bool, str]:
    """Diff -U0 của index theo pathspec. Trả (văn bản, bị cắt vì quá lớn/quá giờ, lỗi: '' nếu git chạy được)."""
    cmd = ["git", "-c", "core.quotepath=false", "diff", "--cached", "-U0", "--no-color", "--no-ext-diff", "--no-textconv",
           "--find-renames=100%", "--diff-filter=ACMRT", "--ignore-submodules=all", "--src-prefix=a/", "--dst-prefix=b/",
           "--", *pathspecs]
    t0 = time.time()
    chunks: list[bytes] = []
    total = 0
    truncated = killed = False
    with tempfile.TemporaryFile() as errf:
        proc = subprocess.Popen(cmd, cwd=str(root), stdout=subprocess.PIPE, stderr=errf)
        try:
            while True:
                buf = proc.stdout.read(1 << 20)
                if not buf:
                    break
                chunks.append(buf)
                total += len(buf)
                if total > max_bytes or time.time() - t0 > max_seconds:
                    truncated = killed = True
                    proc.kill()
                    break
        finally:
            try:
                proc.stdout.close()
            except Exception:
                pass
            proc.wait()
        err = ""
        if proc.returncode not in (0, None) and not killed:
            errf.seek(0)
            first = (errf.read().decode("utf-8", errors="replace").strip().splitlines() or [""])[0]
            err = f"mã {proc.returncode}: {first}"
    return b"".join(chunks).decode("utf-8", errors="replace"), truncated, err


def staged_ledger(root: Path, pol: Policy) -> tuple[set[str], set[str]]:
    """Sổ khoá của CHÍNH commit này (bản trong index), lùi về bản trong thư mục làm việc."""
    try:
        p = subprocess.run(["git", "show", f":{pol.ledger_file}"], cwd=str(root), capture_output=True, timeout=15)
        if p.returncode == 0 and p.stdout:
            return ledger_names(p.stdout.decode("utf-8", errors="replace"))
    except Exception:
        pass
    try:
        return ledger_names((root / pol.ledger_file).read_text(encoding="utf-8", errors="replace"))
    except Exception:
        return set(), set()


def staged_name_status(root: Path) -> list[tuple[str, str]] | None:
    try:
        p = subprocess.run(["git", "-c", "core.quotepath=false", "diff", "--cached", "--name-status", "-z", "--find-renames=100%",
                            "--diff-filter=ACMRT"], cwd=str(root), capture_output=True, timeout=60)
    except Exception:
        return None
    if p.returncode != 0:
        return None
    parts = p.stdout.decode("utf-8", errors="replace").split("\0")
    out: list[tuple[str, str]] = []
    i = 0
    while i < len(parts) - 1:
        status = parts[i]
        if not status:
            i += 1
            continue
        step = 3 if status[0] in "RC" else 2              # đổi tên/sao chép có hai đường dẫn: lấy đường dẫn MỚI
        if i + step - 1 < len(parts):
            out.append((status[0], parts[i + step - 1]))
        i += step
    return out


def read_blob(root: Path, path: str, limit: int) -> bytes | None:
    """Nội dung file trong index (tối đa `limit` byte); None nếu không đọc được."""
    try:
        proc = subprocess.Popen(["git", "show", f":{path}"], cwd=str(root), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    except Exception:
        return None
    try:
        return proc.stdout.read(limit)
    finally:
        try:
            proc.kill()
        except Exception:
            pass
        try:
            proc.stdout.close()
        except Exception:
            pass
        proc.wait()


def decode_text_guess(data: bytes) -> str | None:
    """Giải mã file git coi là nhị phân nhưng thật ra là văn bản (UTF-16 do PowerShell/Notepad); None = nhị phân thật."""
    if data.startswith(codecs.BOM_UTF16_LE) or data.startswith(codecs.BOM_UTF16_BE):
        return data.decode("utf-16", errors="replace")
    if data.startswith(codecs.BOM_UTF8):
        data = data[3:]
    head = data[:4000]
    if b"\x00" in head:
        if len(head) >= 4 and head[1:2] == b"\x00" and head[0:1] != b"\x00":
            return data.decode("utf-16-le", errors="replace")
        if len(head) >= 4 and head[0:1] == b"\x00" and head[1:2] != b"\x00":
            return data.decode("utf-16-be", errors="replace")
        return None
    return data.decode("utf-8", errors="replace")


# ── quét index ──────────────────────────────────────────────────────────────────────────────

class Scan:
    def __init__(self) -> None:
        self.blocks: list[tuple] = []        # (đường-dẫn, dòng, id mẫu, giá trị đã che, lý do)
        self.warns: list[tuple] = []
        self.notes: list[str] = []           # điều KHÔNG được quét / lỗi hạ tầng — in ra stderr
        self.files: set[str] = set()         # file đã quét ít nhất một dòng


def scan_diff_text(diff_text: str, pol: Policy, ledger: tuple[set[str], set[str]], deadline: float):
    """→ (chặn, nhắc, file đã quét, file nhị phân theo git, bị cắt vì quá giờ)."""
    blocks: list[tuple] = []
    warns: list[tuple] = []
    files: set[str] = set()
    binary: list[str] = []
    exempt_cache: dict[str, bool] = {}
    n = 0
    for path, lineno, line in parse_added(diff_text, binary):
        skip = exempt_cache.get(path)
        if skip is None:
            skip = exempt_cache[path] = is_exempt(path, pol, ledger)
        if skip:
            continue
        files.add(path)
        b, w = scan_line(line, pol)
        blocks += [(path, lineno, *x) for x in b]
        warns += [(path, lineno, *x) for x in w]
        n += 1
        if n % 500 == 0 and time.time() > deadline:
            return blocks, warns, files, binary, True
    return blocks, warns, files, binary, False


def key_file_findings(root: Path, pol: Policy, entries: list[tuple[str, str]], ledger: tuple[set[str], set[str]]) -> list[tuple]:
    """File khoá riêng mới/đã sửa mà chưa khai sổ khoá → chặn theo TÊN (git coi `.p8` là nhị phân nên không có dòng để quét)."""
    out: list[tuple] = []
    for status, path in entries:
        base = path.rsplit("/", 1)[-1].lower()
        if not any(fnmatch.fnmatchcase(base, n) for n in pol.key_names) or is_exempt(path, pol, ledger):
            continue
        private = any(fnmatch.fnmatchcase(base, n) for n in pol.binary_key_names)
        if not private:
            data = read_blob(root, path, 262_144)
            private = data is not None and bool(PRIVATE_KEY_BLOB_RE.search(data))
        if private:
            out.append((path, 0, "private-key-file", "(file khoá riêng — không in nội dung)",
                        f"file khoá riêng {'mới thêm' if status == 'A' else 'đã sửa'} mà chưa khai trong sổ khoá `{pol.ledger_file}`"))
    return out


def rescan_binary(root: Path, pol: Policy, paths: list[str], ledger: tuple[set[str], set[str]], deadline: float):
    """File git coi là nhị phân nhưng đuôi không thuộc `skip_binary_extensions` (UTF-16 do PowerShell, file chấm, không đuôi…) → đọc lại
    CẢ file từ index; nhị phân thật (có NUL không giải mã được) bị bỏ qua. → (chặn, nhắc, ghi chú)."""
    blocks: list[tuple] = []
    warns: list[tuple] = []
    notes: list[str] = []
    for path in paths:
        if os.path.splitext(path)[1].lower() in pol.skip_binary_exts or is_exempt(path, pol, ledger):
            continue
        if time.time() > deadline:
            notes.append("quá giờ khi đọc lại các file git coi là nhị phân — phần còn lại KHÔNG được quét.")
            break
        data = read_blob(root, path, pol.max_rescan_bytes + 1)
        if data is None:
            continue
        if len(data) > pol.max_rescan_bytes:
            notes.append(f"{path} (git coi là nhị phân) quá lớn để đọc lại — KHÔNG được quét.")
            continue
        text = decode_text_guess(data)
        if text is None:
            continue
        for i, line in enumerate(text.split("\n"), start=1):
            b, w = scan_line(line.rstrip("\r"), pol)
            blocks += [(path, i, *x) for x in b]
            warns += [(path, i, *x) for x in w]
    return blocks, warns, notes


def scan_staged(root: Path, pol: Policy) -> Scan:
    res = Scan()
    ledger = staged_ledger(root, pol)
    binary_paths: list[str] = []

    def phase(label: str, pathspecs: list[str], max_bytes: int, max_seconds: float) -> None:
        text, truncated, err = run_diff(root, pathspecs, max_bytes, max_seconds)
        if err:
            res.notes.append(f"`git diff` ({label}) lỗi — {err}; phần này của commit KHÔNG được quét bí mật.")
            return
        b, w, files, bins, cut = scan_diff_text(text, pol, ledger, time.time() + max_seconds)
        res.blocks += b
        res.warns += w
        res.files |= files
        binary_paths.extend(bins)
        if truncated or cut:
            res.notes.append(f"diff ({label}) quá lớn hoặc quá giờ — chỉ quét phần đầu, phần còn lại KHÔNG được quét bí mật.")

    excluded = [":(exclude,glob)" + g for g in pol.skip_globs + pol.bulk_globs]
    phase("code, tài liệu, cấu hình", ["."] + excluded, pol.max_bytes, pol.max_seconds)
    if pol.bulk_globs:
        phase("Raw Data, Audited", [":(glob)" + g for g in pol.bulk_globs] + [":(exclude,glob)" + g for g in pol.skip_globs],
              pol.bulk_max_bytes, pol.bulk_max_seconds)

    entries = staged_name_status(root)
    if entries is None:
        res.notes.append("`git diff --name-status` lỗi — bỏ qua kiểm file khoá riêng theo tên.")
    else:
        res.blocks += key_file_findings(root, pol, entries, ledger)
    if binary_paths:
        b, w, notes = rescan_binary(root, pol, binary_paths, ledger, time.time() + pol.max_seconds)
        res.blocks += b
        res.warns += w
        res.notes += notes
        res.files.update(x[0] for x in b + w)
    return res


def report(res: Scan, pol: Policy) -> None:
    def lines(items: list[tuple]) -> list[str]:
        out = [f"  - {p}{':' + str(n) if n else ''} [{pid}] {val} — {why}" for p, n, pid, val, why in items[:pol.max_report]]
        if len(items) > pol.max_report:
            out.append(f"  … và {len(items) - pol.max_report} chỗ nữa")
        return out

    if res.blocks:
        print("[secret-scan] CHẶN — commit có dạng khoá/token thật (dòng THÊM, hoặc file khoá riêng chưa khai sổ khoá):")
        print("\n".join(lines(res.blocks)))
        print("Gỡ giá trị khỏi file (đọc từ biến môi trường / tên chìa trong sổ khoá) rồi `git add` lại. Là ví dụ cố ý "
              "(không phải khoá thật) thì thêm `secret-ok: <lý do>` vào dòng đó (mọi khoá trên dòng sẽ được bỏ qua). Là chìa CHỦ Ý commit để zero-setup thì "
              "khai một dòng `# <đường dẫn> → <dùng cho việc gì>` vào sổ khoá ở `.gitignore` trong cùng commit (cách này tắt "
              "quét cả file — chỉ dùng cho chìa thật sự). Nếu đây là khoá thật đã từng đẩy lên remote hoặc dán vào chat: xoay khoá.")
    if res.warns:
        print(f"[secret-scan] NHẮC — {len(res.warns)} chỗ giống mật khẩu/khoá được gán giá trị (không chặn, kiểm lại):")
        print("\n".join(lines(res.warns)))


GATE_FILES = ("scripts/secret_scan.py", POLICY_REL.as_posix())


def _selftest_failures() -> str | None:
    """Chạy --selftest (im lặng); trả các dòng FAIL nếu thất bại, None nếu đạt."""
    buf = io.StringIO()
    saved = sys.stdout
    sys.stdout = buf
    try:
        rc = selftest()
    finally:
        sys.stdout = saved
    if rc == 0:
        return None
    return "\n".join(ln for ln in buf.getvalue().splitlines() if "FAIL" in ln)[:2000] or "selftest thất bại"


def git_pre_commit() -> int:
    try:
        pol = load_policy()
        if pol is None or not pol.enabled:
            return 0
        for problem in pol.problems:
            print(f"[secret-scan] policy bất thường: {problem}", file=sys.stderr)
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8",
                             errors="replace", timeout=10).stdout.strip()
        root = Path(top) if top else ROOT
        if not os.environ.get("SECRET_SCAN_SELFTEST") and any(p in GATE_FILES for _st, p in (staged_name_status(root) or [])):
            os.environ["SECRET_SCAN_SELFTEST"] = "1"          # chặn đệ quy: selftest tự gọi git_pre_commit trong kho thử
            try:
                failed = _selftest_failures()
            finally:
                os.environ.pop("SECRET_SCAN_SELFTEST", None)
            if failed:
                print("[secret-scan] CHẶN — commit này sửa chính cổng quét bí mật nhưng `python scripts/secret_scan.py --selftest` "
                      "THẤT BẠI (một policy/mã hỏng sẽ tắt cổng cho cả team):")
                print(failed)
                return 3
        res = scan_staged(root, pol)
        for note in res.notes:
            print(f"[secret-scan] {note}", file=sys.stderr)
        report(res, pol)
        return 3 if res.blocks else 0
    except Exception as exc:                            # fail-open nhưng không im lặng
        print(f"[secret-scan] lỗi hạ tầng ({exc.__class__.__name__}: {exc}) — commit này KHÔNG được quét bí mật.", file=sys.stderr)
        return 0


# ── selftest ────────────────────────────────────────────────────────────────────────────────

def selftest() -> int:
    bad = 0

    def check(name: str, cond: bool) -> None:
        nonlocal bad
        if cond:
            print(f"  ok    {name}")
        else:
            bad += 1
            print(f"  FAIL  {name}")

    pol = load_policy()
    check("policy đọc được, mọi mẫu biên dịch được và không có điểm bất thường",
          pol is not None and len(pol.block) >= 10 and len(pol.warn) >= 2 and not pol.problems)
    if pol is None:
        return 1
    check("mọi mẫu CHẶN và NHẮC đều khai anchors (bộ lọc nhanh sinh từ policy, không gõ cứng trong mã)",
          pol.block_prefilter is not None and pol.warn_prefilter is not None)

    # Chuỗi thử được ghép lúc chạy để file này không tự chứa khoá giả hoàn chỉnh.
    b36 = "aB3dE5gH7jK9" * 3
    gh = "gh" + "p_" + b36
    aiza = "AI" + "za" + "SyD4eF6gH8iJ0kL2mN4oP6qR8sT0uV2wX4y"
    aiza_dash = "AI" + "za" + "SyD4eF6gH8iJ0kL2mN4oP6qR8sT0uV2wX4" + "-"
    key_hdr = "-----BEGIN " + "RSA PRIVATE KEY-----"
    jwt = "ey" + "J" + "hbGciOiJIUzI1NiIsInR5cCI6" + "." + "ey" + "J" + "zdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6" + "." + "SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV"
    tokens = {
        "github-token": gh, "google-api-key": aiza, "private-key": key_hdr, "jwt": jwt,
        "github-pat": "github" + "_pat_" + "aB3dE5gH7jK9" * 5,
        "bearer-token": "Bearer " + "aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dE3fG5hJ7k",
        "google-oauth-access": "ya" + "29." + "a0AfH6SMBxQz8tK4mP2nR7vL9cW3yU5eD1gJ6hB8",
        "google-oauth-client-secret": "GOC" + "SPX-" + "aB3dE5gH7jK9mN1pQ3sT5vW7yZ9b",
        "google-oauth-refresh": "1/" + "/0" + "aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dE3fG5hJ7kLm",
        "llm-api-key": "s" + "k-" + "aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dE3fG5hJ7kL9m",
        "openrouter-key": "s" + "k-or-v1-" + "0123456789abcdef" * 4,
        "hex-api-key": "s" + "k-" + "0123456789abcdef" * 2,
        "huggingface-token": "h" + "f_" + "aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dE3f",
        "groq-key": "gs" + "k_" + "aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dE3fG5hJ7k",
        "xai-key": "xa" + "i-" + "aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dE3fG5hJ7kL9mN2pQ4rS6",
        "perplexity-key": "pp" + "lx-" + "aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dE3fG5hJ7k",
        "aws-access-key": "AK" + "IA" + "Q7R2T9X4M1N8B5V3",
        "slack-token": "xo" + "xb-" + "1234567890-abcdefghijKLMNOP",
        "stripe-live-key": "s" + "k_live_" + "aB3dE5gH7jK9mN1pQ3sT5vW7",
        "meta-access-token": "EA" + "A" + "aB3dE5gH7jK9" * 5,
        "telegram-bot-token": "123456789:" + "A" + "A" + "aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dE3",
        "sendgrid-key": "S" + "G." + "aB3dE5gH7jK9mN1pQ3sT5v" + "." + ("aB3dE5gH7jK9" * 4)[:43],
        "slack-webhook": "https://hooks." + "slack.com/services/T0123ABCDE/B0123ABCDE/" + "aB3dE5gH7jK9mN1pQ3sT5vW7",
        "discord-webhook": "https://disc" + "ord.com/api/webhooks/" + "123456789012345678/" + ("aB3dE5gH7jK9" * 6)[:64],
        "npm-token": "np" + "m_" + "aB3dE5gH7jK9" * 3,
        "pypi-token": "py" + "pi-AgEIcHlwaS5vcmc" + "aB3dE5gH7jK9" * 5,
        "azure-account-key": "Account" + "Key=" + "aB3dE5gH7jK9" * 6 + "==",
    }
    for pid, tok in tokens.items():
        b, _w = scan_line(f"cấu hình: {tok}", pol)
        check(f"chặn {pid}", any(x[0] == pid for x in b))
    missing = {p[0] for p in pol.block} - set(tokens)
    check(f"mọi mẫu CHẶN của policy đều có ca thử ở đây (thiếu: {sorted(missing) or 'không'})", not missing)

    for name, line, want in [
        ("khoá GOCSPX trần, không kèm chữ nào khác", tokens["google-oauth-client-secret"], "google-oauth-client-secret"),
        ("khoá đứng ngay sau chuỗi `\\n` trong JSON", '{"text": "dòng một\\n' + gh + '"}', "github-token"),
        ("khoá đứng ngay sau chuỗi `\\t` trong JSON", '{"text": "cột\\t' + aiza + '"}', "google-api-key"),
        ("khoá AIza kết thúc bằng dấu gạch ngang", 'key="' + aiza_dash + '"', "google-api-key"),
        ("khoá sau `\\u0027` (PowerShell 5.1 ConvertTo-Json viết dấu nháy đơn như vậy)", '{"cmd":"export T=\\u0027' + gh + '\\u0027"}', "github-token"),
        ("khoá sau `\\x27`", "T=\\x27" + gh, "github-token"),
        ("khoá sau `%27` trong URL", "https://x.test/?q=%27" + gh, "github-token"),
        ("khoá có gạch chéo markdown trước dấu gạch dưới", "token: gh" + "p" + "\\" + "_" + "aB3dE5gH7jK9" * 3, "github-token"),
        ("bearer viết thường", "authorization: " + tokens["bearer-token"].replace("Bearer", "bearer"), "bearer-token"),
        ("khoá thật đứng sau giữ chỗ trên cùng dòng", "ví dụ " + "gh" + "p_" + "x" * 36 + " còn khoá thật: " + gh, "github-token"),
        ("khoá sau ảnh nhúng base64", '<img src="data:image/png;base64,' + "iVBORw0KGgoAAAANSUhEUgAA" * 6 + '"> ' + gh, "github-token"),
        ("khoá ở cuối dòng 24.000 ký tự", "a " * 12000 + gh + " b" * 50, "github-token"),
    ]:
        b, _w = scan_line(line, pol)
        check(f"chặn: {name}", any(x[0] == want for x in b))

    for name, line in [
        ("giữ chỗ ghp_xxxx", "token = gh" + "p_" + "x" * 36), ("giữ chỗ bearer xxxx", "Authorization: Bearer " + "x" * 50),
        ("ví dụ có example", "key = AI" + "za" + "SyEXAMPLE" + "A" * 26), ("dòng có secret-ok:", f"{gh}  # secret-ok: ví dụ minh hoạ"),
        ("dòng thường", "def ghi_log(token_count): return token_count + 1"),
        ("ảnh base64 chứa chuỗi giống meta token", "data:image/png;base64," + "A" * 20 + "EA" + "A" + "aB3dE5gH7jK9" * 6 + "="),
        ("băm SHA-256", "sha256: " + "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"),
        ("UUID", "id: 3a7bd3e2-360a-4f3c-9b0e-6a7f1c2d3e4f"), ("ID Google Sheet", "sheet 1BGcxQ7s2oTn8cK5HbLmN3pQ4rS6tU8vW0xY2zA4bC6d"),
        ("Bearer theo sau là đường dẫn dài không có chữ số", "Bearer " + "scripts/archive/community/some_long_module_name_here_x/y"),
    ]:
        b, w = scan_line(line, pol)
        check(f"KHÔNG báo: {name}", not b and not w)

    pw = "Zx9f3kLm2Qp7"
    for name in ["password", "DB_PASSWORD", "MYSQL_ROOT_PASSWORD", "GOOGLE_CLIENT_SECRET", "db_password", "adminPassword", "x_api_key",
                 "secretKey", "AppSecret", "META_APP_SECRET", "GITHUB_TOKEN", "refresh_token", "mat_khau", "mật khẩu", "client_secret",
                 "access_token", "OPENAI_API_KEY", "AWS_SECRET_ACCESS_KEY", "applovin_report_key", "REPORT_KEY", "account_key"]:
        for form in (f'{name} = "{pw}"', f'"{name}": "{pw}"', f"{name}: {pw}"):
            b, w = scan_line(form, pol)
            check(f"nhắc (không chặn): {form[:34].replace(pw, '<giá-trị>')}",
                  not b and any(x[0] == "secret-assignment" for x in w))
    for scheme in ("postgres", "mysql", "redis", "mongodb+srv", "ftp", "https"):
        b, w = scan_line(f"{scheme}://admin:{pw}@db.internal/x", pol)
        check(f"nhắc: URL {scheme}:// có user:mật-khẩu", not b and any(x[0] == "url-credentials" for x in w))
    b, w = scan_line(f"redis://:{pw}@cache:6379", pol)
    check("nhắc: URL redis không có user", not b and any(x[0] == "url-credentials" for x in w))
    for line in ['password = os.environ["DB_PASSWORD"]', 'password: "<mật khẩu của bạn>"', "password = args.password",
                 'secret = "changeme123"', "mật khẩu mới phải dài hơn 8 ký tự", 'api_key = "your-api-key-here"',
                 "app_id, secret = load_app_credentials()", 'client_secret = client.get("client_secret")',
                 'access_token: "AT-OLD-TOKENVALUE"', 'TOKEN_URL = "https://oauth2.googleapis.com/token"', "max_tokens = 4096",
                 "token = get_token(user)", "tokens: List[str] = []", "csrf_token_name = tokenName",
                 "https://example.com/path:80/x", "git@github.com:org/repo.git"]:
        b, w = scan_line(line, pol)
        check(f"KHÔNG nhắc: {line[:48]}", not b and not w)
    shown = repr(scan_line(f"DB_PASSWORD = {pw}", pol)) + repr(scan_line(f"t = {gh}", pol))
    check("giá trị không bị lộ khi in (mật khẩu không in ký tự nào, khoá chỉ in tiền tố)",
          pw[:4] not in shown and gh not in shown)

    full, bare = ledger_names("# config/a-credentials.json → dùng cho X\nrandom\n#config/k.p8 -> y\n# ten-tran.json → z\n# lưu-ý → w\n")
    check("sổ khoá đọc đúng dòng `# đường-dẫn → …` (đường dẫn đầy đủ tách khỏi tên trần; chữ không đuôi trong chú thích không tính)",
          full == {"config/a-credentials.json", "config/k.p8"} and bare == {"ten-tran.json"})
    led = (full, bare)
    check("file trong sổ khoá được miễn, file cùng TÊN ở thư mục khác thì không",
          is_exempt("config/a-credentials.json", pol, led) and not is_exempt("docs/a-credentials.json", pol, led))
    check("mục sổ khoá không có `/` khớp theo tên ở mọi thư mục", is_exempt("x/y/ten-tran.json", pol, led))
    check("allow_paths khớp đường dẫn đầy đủ", is_exempt("config/gcal-oauth-client.json", pol, (set(), set())))

    check("parse_added: dòng nội dung `++ …` không bị đọc thành tiêu đề file",
          [x for x in parse_added("diff --git a/f b/f\n--- a/f\n+++ b/f\n@@ -0,0 +1,2 @@\n+++ ghi chú\n+token\n")] ==
          [("f", 1, "++ ghi chú"), ("f", 2, "token")])
    bins: list[str] = []
    list(parse_added("diff --git a/b.md b/b.md\nnew file mode 100644\nBinary files /dev/null and b/b.md differ\n", bins))
    check("parse_added: ghi nhận file git coi là nhị phân", bins == ["b.md"])
    check("decode_text_guess: UTF-16 có BOM và không BOM", decode_text_guess("token: x\n".encode("utf-16")) == "﻿token: x\n"
          or "token: x" in (decode_text_guess("token: x\n".encode("utf-16")) or ""))
    check("decode_text_guess: nhị phân thật → None", decode_text_guess(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00") is None)

    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "r"
        repo.mkdir()
        try:
            subprocess.run(["git", "init", "-q"], cwd=str(repo), check=True, capture_output=True, timeout=30)
        except Exception:
            print("  (bỏ qua phần kho git thử: không chạy được git init)")
            print(f"[secret-scan] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
            return 1 if bad else 0

        def put(rel: str, text: str | bytes) -> None:
            p = repo / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(text, bytes):
                p.write_bytes(text)
            else:
                p.write_text(text, encoding="utf-8")

        pem = key_hdr + "\nMIIBVQIBADANBgkqhkiG9w0BAQEFAASCAT8wggE7AgEAAkEA\n" + "-----END " + "RSA PRIVATE KEY-----\n"
        put("docs/a.md", f"ghi chú\ntoken: {gh}\n")                                  # CHẶN
        put("docs/b.md", f"++ ghi chú\ntoken: {gh}\n")                                # CHẶN (dòng `++ ` không che được)
        put("docs/cr.md", f"dòng một\rtoken: {gh}\r".encode("utf-8"))                 # CHẶN (xuống dòng kiểu CR)
        put("docs/ff.md", f"a\x0cb\x0b\n{gh}\n")                                      # CHẶN (ký tự ngắt trang/dòng)
        put("Makefile", f"TOKEN={gh}\n")                                              # CHẶN (file không đuôi)
        put(".npmrc", f"//registry.example.org/:_authToken={gh}\n")                   # CHẶN (file chấm)
        put("noext", f"{gh}\n")                                                       # CHẶN
        put("docs/utf16.md", codecs.BOM_UTF16_LE + f"token: {gh}\n".encode("utf-16-le"))   # CHẶN (git coi là nhị phân)
        put("cfg/x16.go", codecs.BOM_UTF16_LE + f"token: {gh}\n".encode("utf-16-le"))        # CHẶN (UTF-16, đuôi ngoài danh sách văn bản cũ)
        put("ops/Procfile", codecs.BOM_UTF16_LE + f"web: x {gh}\n".encode("utf-16-le"))      # CHẶN (UTF-16, không đuôi)
        put("cfg/.dotfile", codecs.BOM_UTF16_LE + f"k={gh}\n".encode("utf-16-le"))           # CHẶN (UTF-16, file chấm)
        put("img/x.png", b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" + gh.encode())               # im (nhị phân thật, đuôi đã biết)
        put("products/Z/Raw Data/x.md", f"{gh}\n")                                    # CHẶN (lượt Raw Data)
        put("docs/f-credentials.json", json.dumps({"api_key": aiza}) + "\n")          # CHẶN (cùng tên chìa đã khai, KHÁC thư mục)
        put("config/new.pem", pem)                                                    # CHẶN (khoá riêng, chưa khai)
        put("config/AuthKey_NEW.p8", pem)                                             # CHẶN (khoá riêng, chưa khai)
        put("keys/id_rsa", "-----BEGIN " + "OPENSSH PRIVATE KEY-----\nb3BlbnNzaC1rZXk=\n")   # CHẶN (không đuôi)
        put("keys/store.p12", b"\x30\x82\x01\x00binary")                              # CHẶN (kho khoá nhị phân)
        put("config/pub.pem", "-----BEGIN PUBLIC KEY-----\nMFkwEwYHKoZI\n-----END PUBLIC KEY-----\n")   # im (khoá công khai)
        put("config/declared.p8", pem)                                                # im (khai ở sổ khoá)
        put("config/f-credentials.json", json.dumps({"api_key": aiza}) + "\n")        # im (khai ở sổ khoá)
        put("config/gcal-oauth-client.json", json.dumps({"client_secret": tokens["google-oauth-client-secret"]}) + "\n")  # im (allow_paths)
        put("scripts/c.py", f'DB_PASSWORD = "{pw}"\n')                                # nhắc
        put("scripts/d.py", 'password = os.environ["X"]\n')                           # im
        put("products/Z/Raw Data/y.csv", f"{gh}\n")                                   # im (CSV)
        put("data/y.csv", f"{gh}\n")                                                  # im (CSV)
        put("docs/g.md", f"{gh} secret-ok: ví dụ\n")                                  # im
        put(".gitignore", "# config/f-credentials.json → khoá thử trong selftest\n# config/declared.p8 → khoá thử trong selftest\n")
        subprocess.run(["git", "add", "-A", "-f"], cwd=str(repo), check=True, capture_output=True, timeout=60)
        res = scan_staged(repo, pol)
        got = {x[0] for x in res.blocks}
        want = {"docs/a.md", "docs/b.md", "docs/cr.md", "docs/ff.md", "Makefile", ".npmrc", "noext", "docs/utf16.md",
                "cfg/x16.go", "ops/Procfile", "cfg/.dotfile",
                "products/Z/Raw Data/x.md", "docs/f-credentials.json", "config/new.pem", "config/AuthKey_NEW.p8", "keys/id_rsa",
                "keys/store.p12"}
        check(f"kho thử: đúng các file này bị CHẶN (thừa: {sorted(got - want) or 'không'}; thiếu: {sorted(want - got) or 'không'})", got == want)
        check("kho thử: scripts/c.py chỉ bị NHẮC (file đã bị chặn có thể kèm nhắc), không có ghi chú lỗi",
              {x[0] for x in res.warns} - got == {"scripts/c.py"} and "scripts/c.py" not in got and not res.notes)
        check("kho thử: file khoá công khai, file khai sổ khoá, allow_paths, CSV, secret-ok: đều qua",
              not ({"config/pub.pem", "config/declared.p8", "config/f-credentials.json", "config/gcal-oauth-client.json",
                    "products/Z/Raw Data/y.csv", "data/y.csv", "docs/g.md", "scripts/d.py", "img/x.png"} & got))
        buf = io.StringIO()
        saved_out, saved_cwd = sys.stdout, os.getcwd()
        os.chdir(repo)
        sys.stdout = buf
        try:
            rc = git_pre_commit()
        finally:
            sys.stdout = saved_out
            os.chdir(saved_cwd)
        check("git_pre_commit trả mã 3 khi có khoá thật", rc == 3)
        check("báo cáo không in nguyên chuỗi khoá nào", gh not in buf.getvalue() and aiza not in buf.getvalue() and pw not in buf.getvalue())

        raw = json.loads((ROOT / POLICY_REL).read_text(encoding="utf-8-sig"))
        tiny = Policy({**raw, "max_seconds": 0.0001, "bulk_max_seconds": 0.0001})
        put("docs/big.md", "dòng thường không có gì cả\n" * 3000)
        subprocess.run(["git", "add", "-A", "-f"], cwd=str(repo), check=True, capture_output=True, timeout=60)
        res2 = scan_staged(repo, tiny)
        check("quá giờ → in rõ phần KHÔNG được quét (không im lặng)", any("quá lớn hoặc quá giờ" in n for n in res2.notes))

    with tempfile.TemporaryDirectory() as tmp4:
        r4 = Path(tmp4) / "r"
        r4.mkdir()
        saved_cwd4 = os.getcwd()
        try:
            def git4(*a: str) -> None:
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a],
                               cwd=str(r4), check=True, capture_output=True, timeout=60)

            git4("init", "-q")
            (r4 / "docs").mkdir()
            (r4 / "docs" / "old.md").write_text(f"token: {gh}\n", encoding="utf-8")
            git4("add", "-A", "-f")
            git4("commit", "-q", "-m", "x", "--no-verify")
            git4("mv", "docs/old.md", "docs/new.md")
            res4 = scan_staged(r4, pol)
            check("đổi tên thuần (R100) file đã có sẵn dòng giống khoá → KHÔNG bị chặn lại", not res4.blocks and not res4.notes)
            (r4 / "docs" / "new.md").write_text(f"token: {gh}\nthêm dòng: {aiza}\n", encoding="utf-8")
            git4("add", "-A", "-f")
            res5 = scan_staged(r4, pol)
            check("đổi tên kèm sửa nội dung → vẫn quét (bị chặn)", {x[0] for x in res5.blocks} == {"docs/new.md"})

            git4("reset", "-q")
            (r4 / "config").mkdir()
            (r4 / "config" / "secret_scan_policy.json").write_text((ROOT / POLICY_REL).read_text(encoding="utf-8-sig"), encoding="utf-8")
            git4("add", "-f", "config/secret_scan_policy.json")
            real_selftest = globals()["selftest"]
            guard = os.environ.pop("SECRET_SCAN_SELFTEST", None)        # chạy từ chính cổng thì biến này đang đặt: bỏ tạm để thử đường kiểm file cổng
            os.chdir(r4)
            globals()["selftest"] = lambda: 1                           # giả lập selftest thất bại
            buf4, out4 = io.StringIO(), sys.stdout
            sys.stdout = buf4
            try:
                rc_gate = git_pre_commit()
            finally:
                sys.stdout = out4
                globals()["selftest"] = real_selftest
                os.chdir(saved_cwd4)
                if guard is not None:
                    os.environ["SECRET_SCAN_SELFTEST"] = guard
            check("commit sửa chính cổng mà --selftest thất bại → CHẶN (mã 3)", rc_gate == 3 and "THẤT BẠI" in buf4.getvalue())
        except Exception as exc:
            os.chdir(saved_cwd4)
            check(f"phần đổi tên + commit sửa cổng chạy được (lỗi {exc.__class__.__name__}: {exc})", False)

    with tempfile.TemporaryDirectory() as tmp2:
        res3 = scan_staged(Path(tmp2), pol)
        check("không phải kho git / `git diff` lỗi → báo rõ trên notes, không kết luận 'sạch' im lặng",
              any("lỗi" in n for n in res3.notes) and not res3.blocks)
    broken = Policy({"block_patterns": [], "inline_allow": " ", "max_seconds": 0, "skip_globs": [":(exclude)x"]})
    check("policy gõ nhầm (không mẫu, inline_allow là dấu cách, max_seconds=0, glob kèm magic) → liệt kê đủ điểm bất thường",
          len(broken.problems) >= 4 and broken.inline_allow == "secret-ok:")

    broken2 = Policy({"block_patterns": [{"id": "ok", "re": "abc", "anchors": ["abc"]}, {"id": "hong", "re": "(", "anchors": ["("]}],
                      "allow_paths": ["*"], "skip_globs": ["**"], "inline_allow": "token"})
    check("mẫu regex hỏng chỉ rụng chính nó; glob quá rộng và inline_allow là một từ thường bị gỡ kèm cảnh báo",
          [p[0] for p in broken2.block] == ["ok"] and broken2.allow_paths == [] and broken2.skip_globs == []
          and broken2.inline_allow == "secret-ok:" and len(broken2.problems) >= 4)

    print(f"[secret-scan] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


def _entry() -> int:
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--selftest":
        return selftest()
    if arg == "--git-pre-commit":
        return git_pre_commit()
    print(__doc__)
    return 0


if __name__ == "__main__":
    raise SystemExit(_entry())
