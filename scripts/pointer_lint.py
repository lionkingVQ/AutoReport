#!/usr/bin/env python3
"""Dò con trỏ gãy trong tài liệu tầng generic — skill/agent/rule trỏ vào file không tồn tại.

Vì sao có script này (docs/plan-product-agnostic-migration.md, P0-3):
audit đếm được ≥8 con trỏ gãy, trong đó 2 cái làm skill paid-ads kết luận "không có data"
rồi đi kéo lại thứ đã có — tức đốt thời gian mỗi phiên. Không có cơ chế thì chúng tái sinh.

Ba họ kiểm:
  (a) con trỏ file  — chuỗi trong backtick CÓ dấu '/', phân giải theo nhiều gốc
  (b) neo mục `§`   — `file.md §Tên mục` → mở file đích kiểm heading có tồn tại
  (c) DEPRECATED    — file tồn tại nhưng tự khai DEPRECATED ở đầu

Chính sách "tên file trần" (vd `asc_pull.py`, không có '/'): coi là HỢP LỆ, phân giải theo
basename toàn repo. Lý do ghi trong config/pointer_lint.json._policy.
NGOẠI LỆ: tên file trần KÈM neo `§` vẫn phải kiểm mục — xem `is_anchored_bare_name`.

Chỉ dùng thư viện chuẩn Python (zero-setup).

CLI:
    python scripts/pointer_lint.py                    # báo con trỏ gãy MỚI (so baseline)
    python scripts/pointer_lint.py --all              # báo tất cả, kể cả trong baseline
    python scripts/pointer_lint.py --update-baseline  # chốt danh sách hiện tại
    python scripts/pointer_lint.py --selftest         # chạy gold set 20 mẫu verify tay

Exit code: 0 = không có con trỏ gãy mới; 1 = có; 2 = lỗi cấu hình.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

CONFIG_REL = "config/pointer_lint.json"
BASELINE_REL = "config/pointer_baseline.json"
GOLDSET_REL = "config/pointer_goldset.json"

BACKTICK_RE = re.compile(r"`([^`\n]{2,200})`")
ANCHOR_RE = re.compile(r"^(?P<path>[^\s§]+?)\s*§\s*(?P<anchor>.+)$")
HEADING_RE = re.compile(r"^#{1,6}\s+(.*)$", re.M)
DEPRECATED_RE = re.compile(r"(?i)\bDEPRECATED\b")
BARE_NAME_RE = re.compile(r"^[A-Za-z0-9._-]+\.[A-Za-z0-9]{1,6}$")
# Cắt neo tại dấu câu đầu tiên khi so lần hai — neo viết kèm văn xuôi
# (`CLAUDE.md §Git: không bỏ qua hook`) khớp heading `## Git` nhưng không khớp cả câu.
ANCHOR_TRIM_RE = re.compile(r"\s*[:;,—–(].*$")


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


def load_json(path: Path, default=None):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception:
        return default


def glob_re(pat: str):
    i, n, out = 0, len(pat), ["^"]
    while i < n:
        if pat.startswith("**/", i):
            out.append("(?:.*/)?"); i += 3
        elif pat.startswith("**", i):
            out.append(".*"); i += 2
        elif pat[i] == "*":
            out.append("[^/]*"); i += 1
        elif pat[i] == "?":
            out.append("[^/]"); i += 1
        else:
            out.append(re.escape(pat[i])); i += 1
    out.append("$")
    return re.compile("".join(out))


def collect_docs(root: Path, cfg: dict) -> list:
    inc = [glob_re(g) for g in cfg.get("scan_globs", [])]
    exc = [glob_re(g) for g in cfg.get("exclude_globs", [])]
    docs = []
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = Path(dirpath).relative_to(root).as_posix()
        if rel_dir == ".":
            rel_dir = ""
        dirnames[:] = [d for d in dirnames if d not in {".git", "node_modules", "__pycache__", "worktrees"}]
        for fn in filenames:
            rel = f"{rel_dir}/{fn}" if rel_dir else fn
            if any(rx.match(rel) for rx in exc):
                continue
            if any(rx.match(rel) for rx in inc):
                docs.append(rel)
    return sorted(docs)


def build_basename_index(root: Path) -> dict:
    """Map basename → có tồn tại ở đâu đó trong repo (bỏ vùng rác)."""
    idx = {}
    skip_dirs = {".git", "node_modules", "__pycache__", "worktrees", ".venv"}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        for fn in filenames:
            idx.setdefault(fn, Path(dirpath).relative_to(root).as_posix())
    return idx


def is_pointer_candidate(s: str, cfg: dict) -> bool:
    if any(tok in s for tok in cfg.get("skip_if_contains", [])):
        return False
    if any(s.startswith(p) for p in cfg.get("skip_prefixes", [])):
        return False
    if "/" not in s:
        return False  # tên file trần → chính sách: hợp lệ, không kiểm
    # đường dẫn CÓ khoảng trắng vẫn hợp lệ ("Raw Data/..."), nhưng văn xuôi thì không
    if len(s.split()) > int(cfg.get("max_words", 6)) or re.search(r"\s/|/\s", s):
        return False
    if s.endswith("/"):
        return False  # nhắc tên thư mục theo lối viết tắt, không phải con trỏ
    if not re.search(r"\.[A-Za-z0-9]{1,6}$", s):
        return False  # không có phần mở rộng → không coi là con trỏ
    for pat in cfg.get("skip_patterns", []):
        if re.search(pat, s):
            return False  # mẫu điền trong template
    return True


def is_anchored_bare_name(s: str, cfg: dict) -> bool:
    """Tên file trần KÈM neo `§` — nhánh riêng, vẫn phải kiểm mục.

    Vì sao tách nhánh: `is_pointer_candidate` trả False ngay ở `"/" not in s` (chính sách
    tên-file-trần), nên con trỏ dạng `CLAUDE.md §Data Registry` bị bỏ qua HOÀN TOÀN — kể cả
    khi mục đó đã bị xoá khỏi CLAUDE.md. Đo 26/08/2026: cổng in `BROKEN: 0` trong khi 5 con
    trỏ trong backtick trỏ vào mục không còn tồn tại (4 cái trỏ `CLAUDE.md §Data Registry`,
    mục này bị rút khỏi CLAUDE.md từ lượt 23/08).

    Chính sách tên-file-trần giữ nguyên cho con trỏ KHÔNG neo (đích có thật ở đâu đó trong
    repo là đủ); có neo thì phải mở file đích kiểm heading, vì neo mới là phần chết trước
    mỗi lần nén tài liệu.
    """
    if any(tok in s for tok in cfg.get("skip_if_contains", [])):
        return False
    if any(s.startswith(p) for p in cfg.get("skip_prefixes", [])):
        return False
    for pat in cfg.get("skip_patterns", []):
        if re.search(pat, s):
            return False
    return bool(BARE_NAME_RE.match(s))


def _verticals() -> list:
    """Ngành đã khai (chiều `language` trong config/projects.json). Lỗi → rỗng (fail-open)."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from registry import _load  # noqa: E402
        projects = (_load("projects.json").get("projects") or {}).values()
        return sorted({str((p.get("taxonomy") or {}).get("language") or "").strip()
                       for p in projects} - {""})
    except Exception:
        return []


_ROOTS_CACHE: list | None = None


def _resolve_roots(cfg: dict) -> list:
    """Danh sách gốc phân giải con trỏ, có mở rộng `{product}` theo registry.

    Vì sao (kế hoạch đa sản phẩm): tri thức và báo cáo dời vào `products/<MÃ>/`, nhưng
    hàng trăm con trỏ trong tài liệu skill viết `knowledge-base/strategy/...` — và viết
    như vậy là ĐÚNG NGHĨA: "trong KB của sản phẩm đang xét". Thêm `products/{product}`
    vào danh sách gốc giữ cho những con trỏ đó phân giải được, thay vì phải sửa hàng trăm
    file tài liệu (và làm mất luôn tính đa sản phẩm của chúng).

    Không đọc được registry → dùng nguyên danh sách khai trong config (fail-open: cổng
    này chỉ để soi tài liệu, không được tự chặn vì lỗi phụ).
    """
    global _ROOTS_CACHE
    if _ROOTS_CACHE is not None:
        return _ROOTS_CACHE
    raw = cfg.get("resolve_roots", [""])
    codes: list = []
    if any("{product}" in str(r) for r in raw):
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            from registry import project_codes  # noqa: E402
            codes = project_codes(active_only=True) or project_codes()
        except Exception:
            codes = []
    verts = _verticals() if any("{vertical}" in str(r) for r in raw) else []
    out: list = []
    for r in raw:
        r = str(r)
        if "{product}" in r:
            for c in codes:
                out.append(r.replace("{product}", c))
        elif "{vertical}" in r:
            for v in verts:
                out.append(r.replace("{vertical}", v))
        else:
            out.append(r)
    _ROOTS_CACHE = out
    return out


_ALIAS_CACHE: dict | None = None


def _path_aliases(cfg: dict) -> dict:
    """Bảng đổi tiền tố đường dẫn, đã mở rộng `{product}` theo registry."""
    global _ALIAS_CACHE
    if _ALIAS_CACHE is not None:
        return _ALIAS_CACHE
    raw = cfg.get("path_aliases") or {}
    codes: list = []
    if any("{product}" in str(v) for vals in raw.values() for v in vals):
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            from registry import project_codes  # noqa: E402
            codes = project_codes(active_only=True) or project_codes()
        except Exception:
            codes = []
    verts = _verticals() if any("{vertical}" in str(v) for vals in raw.values() for v in vals) else []
    out: dict = {}
    for old, news in raw.items():
        expanded = []
        for n in news:
            n = str(n)
            if "{product}" in n:
                expanded += [n.replace("{product}", c) for c in codes]
            elif "{vertical}" in n:
                expanded += [n.replace("{vertical}", v) for v in verts]
            else:
                expanded.append(n)
        out[str(old)] = expanded
    _ALIAS_CACHE = out
    return out


def resolve(root: Path, doc_rel: str, target: str, cfg: dict):
    """Trả (found, resolved_rel|None)."""
    target = target.rstrip("/")
    doc_dir = str(Path(doc_rel).parent).replace("\\", "/")
    cands = []
    if doc_dir and doc_dir != ".":
        cands.append(f"{doc_dir}/{target}")
        # thư mục skill (2 cấp trên references/)
        parts = doc_dir.split("/")
        for up in range(1, min(4, len(parts)) + 1):
            cands.append("/".join(parts[:-up] + [target]) if parts[:-up] else target)
    for r in _resolve_roots(cfg):
        cands.append(f"{r}/{target}" if r else target)
    # Bảng đổi tiền tố: đường dẫn cũ trong tài liệu → chỗ mới sau khi dời theo sản phẩm.
    for old, news in _path_aliases(cfg).items():
        if target.startswith(old):
            tail = target[len(old):]
            for new in news:
                cands.append(f"{new}{tail}")
    for c in cands:
        # CHỈ bỏ tiền tố "./" — KHÔNG dùng lstrip("./") vì nó ăn luôn dấu chấm
        # của ".claude/..." và biến mọi đường dẫn dot-folder thành gãy giả.
        c = re.sub(r"^(?:\./)+", "", c)
        c = re.sub(r"(?<!^)/{2,}", "/", c)
        p = root / c
        if p.exists():
            return True, c
    return False, None


def check_anchor(root: Path, target_rel: str, anchor: str, lenient: bool = False) -> bool:
    """Neo `§X` có khớp heading nào trong file đích không.

    `lenient=True`: nếu cả neo không khớp thì thử lại với phần trước dấu câu đầu tiên.
    Chỉ dùng cho nhánh tên-file-trần mới mở — neo ở đó hay viết kèm văn xuôi
    (`§Git: không bỏ qua hook`), so nguyên câu sẽ báo gãy GIẢ dù heading `## Git` có thật.
    """
    try:
        text = (root / target_rel).read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return True  # không đọc được → không kết luận
    heads = [h.strip().lower() for h in HEADING_RE.findall(text)]
    forms = [anchor.strip().lower().lstrip("§").strip()]
    if lenient:
        short = ANCHOR_TRIM_RE.sub("", forms[0]).strip()
        if short and short != forms[0]:
            forms.append(short)
    for form in forms:
        for h in heads:
            if form in h:
                return True
    return False


def is_deprecated(root: Path, target_rel: str) -> bool:
    try:
        head = (root / target_rel).read_text(encoding="utf-8", errors="ignore")[:600]
    except Exception:
        return False
    return bool(DEPRECATED_RE.search(head))


def allowed(target: str, cfg: dict) -> bool:
    for rule in cfg.get("allowlist", []):
        if rule.get("target_contains", "\x00") in target:
            return True
    return False


def scan(root: Path, cfg: dict) -> list:
    docs = collect_docs(root, cfg)
    findings = []
    bare_idx: dict | None = None
    for doc in docs:
        try:
            text = (root / doc).read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        lines = text.split("\n")
        for lineno, line in enumerate(lines, 1):
            for raw in BACKTICK_RE.findall(line):
                s = raw.strip()
                anchor = None
                m = ANCHOR_RE.match(s)
                if m:
                    s, anchor = m.group("path").strip(), m.group("anchor").strip()
                bare_anchored = bool(anchor) and is_anchored_bare_name(s, cfg)
                if not bare_anchored and not is_pointer_candidate(s, cfg):
                    continue
                if allowed(s, cfg):
                    continue
                found, resolved = resolve(root, doc, s, cfg)
                if not found and bare_anchored:
                    # Tên file trần: phân giải theo basename toàn repo (đúng chính sách đã khai)
                    if bare_idx is None:
                        bare_idx = build_basename_index(root)
                    where = bare_idx.get(s)
                    if where is not None:
                        found, resolved = True, (f"{where}/{s}" if where else s)
                if not found and bare_anchored:
                    findings.append({"doc": doc, "line": lineno, "target": f"{s} §{anchor}", "kind": "missing"})
                    continue
                if found and bare_anchored:
                    if resolved.endswith(".md") and not check_anchor(root, resolved, anchor, lenient=True):
                        findings.append({"doc": doc, "line": lineno, "target": f"{s} §{anchor}", "kind": "anchor"})
                    continue
                if not found:
                    findings.append({"doc": doc, "line": lineno, "target": s, "kind": "missing"})
                    continue
                if anchor and resolved and resolved.endswith(".md") and not check_anchor(root, resolved, anchor):
                    findings.append({"doc": doc, "line": lineno, "target": f"{s} §{anchor}", "kind": "anchor"})
                elif resolved and resolved.endswith(".md") and is_deprecated(root, resolved):
                    findings.append({"doc": doc, "line": lineno, "target": s, "kind": "deprecated"})
    return findings


def key(f: dict) -> str:
    return f"{f['doc']}|{f['target']}|{f['kind']}"


def selftest(root: Path, cfg: dict) -> int:
    gold = load_json(root / GOLDSET_REL)
    if not gold:
        print(f"[pointer-lint] Chưa có {GOLDSET_REL}", file=sys.stderr)
        return 2
    ok = bad = 0
    for case in gold.get("cases", []):
        target = case["target"]
        expect = case["expect"]          # "ok" | "missing"
        doc = case.get("from_doc", "CLAUDE.md")
        if not is_pointer_candidate(target, cfg):
            actual = "ok"  # tên file trần / không phải con trỏ → theo chính sách là hợp lệ
        else:
            found, _ = resolve(root, doc, target, cfg)
            actual = "ok" if found else "missing"
        if actual == expect:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL  {target}  (chờ {expect}, thực {actual})  [{case.get('note','')}]")
    print(f"[pointer-lint] gold set: {ok}/{ok + bad} PASS")
    return 0 if bad == 0 else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Dò con trỏ gãy trong tài liệu tầng generic")
    ap.add_argument("--all", action="store_true", help="in tất cả, kể cả cái đã có trong baseline")
    ap.add_argument("--update-baseline", action="store_true")
    ap.add_argument("--selftest", action="store_true", help="chạy gold set")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    root = repo_root()
    cfg = load_json(root / CONFIG_REL)
    if cfg is None:
        print(f"[pointer-lint] Không đọc được {CONFIG_REL}", file=sys.stderr)
        return 2

    if args.selftest:
        return selftest(root, cfg)

    findings = scan(root, cfg)

    if args.update_baseline:
        payload = {
            "_doc": "Con trỏ gãy đã biết tại thời điểm chốt mốc — pointer_lint chỉ báo cái MỚI. Sinh bởi scripts/pointer_lint.py --update-baseline.",
            "count": len(findings),
            "known": sorted(key(f) for f in findings),
        }
        (root / BASELINE_REL).write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[pointer-lint] Đã chốt mốc: {len(findings)} con trỏ gãy")
        return 0

    baseline = load_json(root / BASELINE_REL, {"known": []})
    known = set(baseline.get("known", []))
    show = findings if args.all else [f for f in findings if key(f) not in known]

    if args.json:
        print(json.dumps({"total": len(findings), "new": len(show), "findings": show}, ensure_ascii=False, indent=2))
        return 1 if show else 0

    if not show:
        print(f"BROKEN: 0 (tổng đã biết: {len(findings)})")
        return 0
    by_kind = {}
    for f in show:
        by_kind.setdefault(f["kind"], []).append(f)
    label = {"missing": "đích không tồn tại", "anchor": "mục § không tồn tại trong file đích", "deprecated": "đích tự khai DEPRECATED"}
    for kind, items in by_kind.items():
        print(f"— {label.get(kind, kind)} ({len(items)}) —")
        for f in items:
            print(f"  {f['doc']}:{f['line']}  →  {f['target']}")
    print(f"BROKEN: {len(show)}" + ("" if args.all else f" (mới; tổng {len(findings)})"))
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
