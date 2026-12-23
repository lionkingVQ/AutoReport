#!/usr/bin/env python3
"""Cổng BỐ CỤC REPO — file mới phải nằm đúng chỗ theo kiến trúc; lệch thì TỰ DỜI nếu chắc chắn, không thì CHẶN.

VÌ SAO (sự cố 13/11/2026, knowledge-base/methodology/process-incidents.md — Incident #19):
gốc repo có 7 nhóm file sai chỗ mà không cổng nào báo:
  1. Gộp nhánh cũ (PR #2, 03/11/2026): file tạo trên nhánh cá nhân TRƯỚC đợt chuyển sang bố cục
     đa sản phẩm (21–22/08/2026) giữ nguyên đường dẫn cũ — git chỉ tự dời file đã có lúc tách
     nhánh. Kết quả: `Raw Data/Campaign/…`, `Raw Data/Market Metrics/2026/…`, `proposals/`… ở gốc.
  2. Đường dẫn có dấu cách bị cắt (09/11/2026): một lệnh không bọc ngoặc kép biến
     `products/<MÃ>/Raw Data/GA4/x.csv` thành hai mảnh và sinh FILE RỖNG `products/<MÃ>/Raw` +
     `Data/GA4/x.csv` — 24 file rỗng lọt vào git.
  3. Thư mục không phải dữ liệu (trang web của một sản phẩm) đặt thẳng ở gốc vì chưa có chỗ khai.
Cổng cũ `product_data_scope_lint.py` chỉ soi BÊN TRONG `products/<MÃ>/`, nên cả ba lớp lọt qua.

LUẬT (không gõ cứng ở đây — đọc lúc chạy):
  · `config/repo_layout.json` — mục được phép ở gốc repo và ở cấp đầu `products/<MÃ>/`.
  · `config/data_scopes.json` — dữ liệu nào được ở gốc (họ scope=vertical/global, global_output_dirs,
    knowledge_base_shared); scope=product → `products/<MÃ>/`; scope=portfolio → `Portfolio/`.
    CÙNG nguồn với bộ định tuyến ghi `scripts/product.py`, nên cổng và bộ ghi không thể lệch nhau.

TỰ SỬA (chỉ hai lớp CHẮC CHẮN đúng — `auto_fix` trong repo_layout.json):
  · file RỖNG có tên là mảnh của một đường dẫn có dấu cách → xoá (không mất gì: bản thật nằm ở đường dẫn đủ);
  · dữ liệu riêng sản phẩm ở gốc mà TÊN FILE mang đúng MỘT mã sản phẩm đã khai → dời vào
    `products/<MÃ>/<cùng đường dẫn>`; dữ liệu scope=portfolio ở gốc → dời vào `Portfolio/`.
Còn lại (không suy ra được chủ) → CHẶN và in gợi ý chỗ đúng — đoán sai chỗ còn tệ hơn để lạc.

BA TẦNG CHẠY, CÙNG MỘT HÀM `classify()`:
  · `.githooks/pre-commit` + `.githooks/pre-merge-commit` (`--git-pre-commit`): soi file MỚI trong
    commit (kể cả file nhánh khác mang vào khi gộp), tự dời/xoá rồi để commit đi tiếp; còn vi phạm
    không tự sửa được → mã 3 = CHẶN. Git đọc lại index sau hook nên phần đã dời vào đúng commit.
  · `.githooks/post-merge` (`--git-post-merge`): gộp tiến thẳng / pull không tạo commit nên không qua
    hai hook trên → chỉ NHẮC kèm lệnh sửa (không tự đổi cây làm việc: máy chạy tự động pull rồi
    thấy thay đổi lạ là hỏng lượt pull sau).
  · Hook Claude Code (chuỗi `write` của hook_dispatch.py): `Write` tạo file MỚI sai chỗ → CHẶN kèm
    đường dẫn đúng, để file được tạo đúng chỗ ngay từ đầu.

Mã thoát chế độ git: 0 = qua · 3 = CHẶN · mã khác = cổng hỏng (hook bỏ qua, fail-open).

Dùng:
    python scripts/repo_layout_guard.py                  # soi cả cây (index), in bảng vi phạm
    python scripts/repo_layout_guard.py --json           # cho repo_consistency_guard
    python scripts/repo_layout_guard.py --fix            # diễn tập: in việc sẽ dời/xoá
    python scripts/repo_layout_guard.py --fix --apply    # dời/xoá thật (git mv / git rm), chưa commit
    python scripts/repo_layout_guard.py --selftest       # ca thử phân loại + ca thử git trong repo tạm
    python scripts/repo_layout_guard.py --hook < event.json   # chạy cổng Write bằng tay (bản tin PreToolUse)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
BLOCK = 3

LAYOUT_REL = "config/repo_layout.json"
SCOPES_REL = "config/data_scopes.json"
PROJECTS_REL = "config/projects.json"
TAXONOMY_REL = "config/taxonomy.json"

# Vùng dữ liệu chỉ có nghĩa BÊN TRONG một sản phẩm — gặp ở gốc là dữ liệu sản phẩm đi lạc.
PRODUCT_ONLY_AREAS = ("Finalized", "product-info")


# ------------------------------------------------------------------ khai báo

def load_ctx(root: Path) -> dict:
    def j(rel: str) -> dict:
        return json.loads((root / rel).read_text(encoding="utf-8"))

    layout = j(LAYOUT_REL)
    scopes = j(SCOPES_REL)
    projects = j(PROJECTS_REL)
    try:
        tax = j(TAXONOMY_REL)
    except Exception:
        tax = {}
    projs = projects.get("projects") or {}
    codes = sorted(str(c) for c in projs)
    vertical_of = {}
    for c, v in projs.items():
        lang = ((v or {}).get("taxonomy") or {}).get("language")
        if lang:
            vertical_of[str(c)] = str(lang)
    verticals = set((((tax.get("dimensions") or {}).get("language") or {}).get("values") or {}))
    verticals |= set(vertical_of.values())
    return {"layout": layout, "scopes": scopes, "codes": codes,
            "vertical_of": vertical_of, "verticals": verticals}


def _names(spec) -> set:
    if isinstance(spec, dict):
        return {k for k in spec if not k.startswith("_")}
    return set(spec or [])


def _family_scope_at(scopes: dict, family: str, sub: str) -> tuple:
    """Bản sao logic `product._family_scope_at` trên khai báo truyền vào (để selftest dùng khai báo giả)."""
    fams = scopes.get("families") or {}
    spec = fams.get(family)
    default = str(scopes.get("default_scope") or "product")
    if spec is None:
        return default, ""
    sub = sub.replace("\\", "/").strip("/")
    for pat, sc in (spec.get("overrides") or {}).items():
        p = str(pat).replace("\\", "/").strip("/")
        if sub == p or sub.startswith(p + "/"):
            return str(sc), p
    return str(spec.get("scope") or default), ""


def code_in_name(name: str, codes) -> str | None:
    """Mã sản phẩm trong TÊN FILE — đúng một mã mới tính (hai mã = không biết của ai)."""
    stem = name.rsplit(".", 1)[0]
    toks = {t.upper() for t in re.split(r"[_\-. ]+", stem) if t}
    hits = [c for c in codes if c.upper() in toks]
    return hits[0] if len(hits) == 1 else None


# ------------------------------------------------------------------ phân loại

def _v(path: str, kind: str, msg: str, fix=None) -> dict:
    return {"path": path, "kind": kind, "msg": msg, "fix": fix}


HINT = ("Chỗ đúng: dữ liệu/báo cáo riêng một sản phẩm → `products/<MÃ>/<vùng>/…`; dữ liệu ngành → "
        "`Raw Data/<họ>/<ngành>/…`; so ngang nhiều sản phẩm → `Portfolio/…`; thư mục mới thật sự cần ở "
        "gốc → khai vào `config/repo_layout.json` kèm lý do.")


def _root_product(path: str, ctx: dict, why: str) -> dict:
    parts = path.split("/")
    code = code_in_name(parts[-1], ctx["codes"])
    auto = (ctx["layout"].get("auto_fix") or {}).get("product_by_filename_code", True)
    if code and auto:
        dst = f"products/{code}/{path}"
        return _v(path, "root-product-data",
                  f"{why} — tên file mang mã {code} → dời vào `{dst}`", ("move", dst))
    return _v(path, "root-product-data",
              f"{why}, và tên file không mang đúng một mã sản phẩm nên không tự dời được. {HINT}")


def classify(path: str, ctx: dict, empty: bool = False, space_paths=()) -> dict | None:
    """Trả None nếu `path` (tương đối gốc repo, dấu /) đúng chỗ; ngược lại trả mô tả vi phạm."""
    path = path.replace("\\", "/").strip("/")
    parts = path.split("/")
    L, S = ctx["layout"], ctx["scopes"]
    autofix = L.get("auto_fix") or {}

    if empty and space_paths and autofix.get("fragment_empty_files", True):
        probe = " " + path + " "
        for q in space_paths:
            if q != path and probe in (" " + q + " "):
                return _v(path, "fragment",
                          f"file RỖNG là mảnh của đường dẫn có dấu cách `{q}` (lệnh không bọc ngoặc kép) → xoá",
                          ("delete",))

    root_dirs = _names((L.get("root_allowed") or {}).get("dirs"))
    root_files = _names((L.get("root_allowed") or {}).get("files"))
    area_files = _names((L.get("area_root_files_allowed") or {}).get("names"))
    top = parts[0]

    if len(parts) == 1:
        if top in root_files or top in root_dirs:
            return None
        return _v(path, "unknown-root", f"file `{top}` không được phép ở gốc repo. {HINT}")

    if top not in root_dirs:
        if top in PRODUCT_ONLY_AREAS:
            return _root_product(path, ctx, f"`{top}/` chỉ có nghĩa bên trong `products/<MÃ>/`")
        return _v(path, "unknown-root", f"thư mục `{top}/` không được khai ở gốc repo. {HINT}")

    if top == "products":
        code = parts[1]
        if code not in ctx["codes"]:
            return _v(path, "product-undeclared",
                      f"`products/{code}/` không phải mã sản phẩm đã khai trong config/projects.json "
                      "(thêm sản phẩm: docs/add-new-product.md)")
        if len(parts) == 2:
            return None
        pt = L.get("product_top_allowed") or {}
        entry = parts[2]
        if len(parts) == 3:
            if entry in _names(pt.get("files")) or entry in _names(pt.get("dirs")):
                return None
            return _v(path, "product-top",
                      f"file `{entry}` nằm thẳng ở cấp đầu `products/{code}/` — đặt vào một trong: "
                      + ", ".join(sorted(_names(pt.get("dirs")))))
        if entry not in _names(pt.get("dirs")):
            return _v(path, "product-top",
                      f"`products/{code}/{entry}/` không phải vùng được khai ở cấp đầu sản phẩm — dùng một trong: "
                      + ", ".join(sorted(_names(pt.get("dirs"))))
                      + " (thêm vùng mới = khai vào config/repo_layout.json → product_top_allowed)")
        return None

    if top == "Raw Data":
        if len(parts) == 2:
            if parts[1] in area_files:
                return None
            return _root_product(path, ctx, "file nằm thẳng dưới `Raw Data/` ở gốc")
        family, rest = parts[1], parts[2:]
        scope, matched = _family_scope_at(S, family, "/".join(rest))
        if scope == "global":
            return None
        if scope == "vertical":
            head = [x for x in matched.split("/") if x]
            nxt = rest[len(head)] if len(rest) > len(head) + 1 else None
            if nxt in ctx["verticals"]:
                return None
            base = "/".join(["Raw Data", family] + head)
            code = code_in_name(parts[-1], ctx["codes"])
            vert = ctx["vertical_of"].get(code) if code else None
            if vert and autofix.get("product_by_filename_code", True):
                dst = "/".join(["Raw Data", family] + head + [vert] + rest[len(head):])
                return _v(path, "root-vertical-missing",
                          f"dữ liệu dọc ngành thiếu nhánh ngành sau `{base}/` — tên file mang mã {code} "
                          f"(ngành {vert}) → dời vào `{dst}`", ("move", dst))
            return _v(path, "root-vertical-missing",
                      f"dữ liệu dọc ngành phải nằm dưới `{base}/<ngành>/…` (ngành hợp lệ: "
                      f"{', '.join(sorted(ctx['verticals']))}); không suy ra được ngành từ tên file.")
        if scope == "portfolio":
            if (L.get("auto_fix") or {}).get("portfolio_dirs", True):
                return _v(path, "root-portfolio-data",
                          "dữ liệu khai scope=portfolio → dời vào `Portfolio/`", ("move", "Portfolio/" + path))
            return _v(path, "root-portfolio-data", "dữ liệu khai scope=portfolio phải nằm dưới `Portfolio/`")
        return _root_product(path, ctx, f"họ `{family}` khai scope=product nên không được ở `Raw Data/` gốc")

    if top in ("Audited", "Reports"):
        if len(parts) == 2 and parts[1] in area_files:
            return None
        for d in S.get("global_output_dirs") or []:
            d = str(d).replace("\\", "/").strip("/")
            if path.startswith(d + "/"):
                return None
        for d in S.get("portfolio_dirs") or []:
            d = str(d).replace("\\", "/").strip("/")
            if path.startswith(d + "/"):
                return _v(path, "root-portfolio-data",
                          "vùng so ngang nhiều sản phẩm → dời vào `Portfolio/`", ("move", "Portfolio/" + path))
        return _root_product(path, ctx,
                             f"`{top}/` ở gốc chỉ chứa vùng khai ở data_scopes.json → global_output_dirs")

    if top == "knowledge-base":
        if len(parts) == 2 and parts[1] in area_files:
            return None
        if parts[1] in set(S.get("knowledge_base_shared") or []):
            return None
        return _root_product(path, ctx,
                             "`knowledge-base/` ở gốc chỉ chứa nhánh dùng chung (data_scopes.json → "
                             "knowledge_base_shared)")

    return None


# ------------------------------------------------------------------ git

def _git(root: Path, *args, input_bytes: bytes | None = None):
    return subprocess.run(["git", *args], cwd=str(root), capture_output=True, input=input_bytes)


def _toplevel() -> Path:
    r = _git(REPO, "rev-parse", "--show-toplevel")
    out = r.stdout.decode("utf-8", "replace").strip()
    return Path(out) if r.returncode == 0 and out else REPO


def index_map(root: Path) -> dict:
    """{đường dẫn: sha} của index (stage 0)."""
    r = _git(root, "ls-files", "-s", "-z")
    out = {}
    for rec in r.stdout.decode("utf-8", "replace").split("\0"):
        if not rec:
            continue
        meta, _, path = rec.partition("\t")
        bits = meta.split()
        if len(bits) >= 3 and bits[2] == "0":
            out[path] = bits[1]
    return out


def tree_map(root: Path, rev: str) -> dict:
    r = _git(root, "ls-tree", "-r", "-z", rev)
    out = {}
    for rec in r.stdout.decode("utf-8", "replace").split("\0"):
        if not rec:
            continue
        meta, _, path = rec.partition("\t")
        bits = meta.split()
        if len(bits) >= 3:
            out[path] = bits[2]
    return out


def empty_sha(root: Path) -> str:
    r = _git(root, "hash-object", "-t", "blob", "--stdin", input_bytes=b"")
    return r.stdout.decode().strip()


def _parse_name_status(raw: bytes) -> list:
    toks = raw.decode("utf-8", "replace").split("\0")
    out, i = [], 0
    while i < len(toks):
        st = toks[i]
        if not st:
            i += 1
            continue
        if st[0] in "RC":
            if i + 2 < len(toks):
                out.append(toks[i + 2])
            i += 3
        else:
            if i + 1 < len(toks):
                out.append(toks[i + 1])
            i += 2
    return out


def staged_new_paths(root: Path) -> list:
    """File MỚI trong lần commit này so với HEAD (thêm / đổi tên) — kể cả file nhánh khác mang vào khi gộp."""
    has_head = _git(root, "rev-parse", "--verify", "-q", "HEAD").returncode == 0
    if not has_head:
        return list(index_map(root))
    r = _git(root, "diff", "--cached", "--name-status", "-z", "-M", "--diff-filter=AR", "HEAD")
    return _parse_name_status(r.stdout)


def _prune_empty_dirs(root: Path, rel: str) -> None:
    p = (root / rel).parent
    while p != root and p.is_dir():
        try:
            next(p.iterdir())
            return
        except StopIteration:
            try:
                p.rmdir()
            except OSError:
                return
            p = p.parent


def apply_fix(root: Path, v: dict, idx: dict) -> tuple:
    path, fix = v["path"], v["fix"]
    if not fix:
        return False, "không có cách tự sửa"
    if fix[0] == "delete":
        r = _git(root, "rm", "-q", "--cached", "--ignore-unmatch", "--", path)
        if r.returncode != 0:
            return False, r.stderr.decode("utf-8", "replace").strip()
        f = root / path
        try:
            if f.is_file() and f.stat().st_size == 0:
                f.unlink()
        except OSError:
            pass
        _prune_empty_dirs(root, path)
        idx.pop(path, None)
        return True, f"xoá `{path}` (file rỗng)"
    if fix[0] == "move":
        dst = fix[1]
        if dst in idx:
            if idx.get(dst) == idx.get(path):
                _git(root, "rm", "-q", "--cached", "--", path)
                try:
                    (root / path).unlink()
                except OSError:
                    pass
                _prune_empty_dirs(root, path)
                idx.pop(path, None)
                return True, f"xoá `{path}` (trùng byte với `{dst}` đã có)"
            return False, f"`{dst}` đã có file khác nội dung — phải xử lý tay"
        (root / dst).parent.mkdir(parents=True, exist_ok=True)
        r = _git(root, "mv", "--", path, dst)
        if r.returncode != 0:
            return False, r.stderr.decode("utf-8", "replace").strip()
        _prune_empty_dirs(root, path)
        idx[dst] = idx.pop(path, "")
        return True, f"`{path}` → `{dst}`"
    return False, f"kiểu sửa lạ {fix[0]!r}"


def scan(root: Path, paths=None, ctx=None, idx=None) -> list:
    ctx = ctx or load_ctx(root)
    idx = idx if idx is not None else index_map(root)
    esha = empty_sha(root)
    space_paths = [p for p in idx if " " in p]
    out = []
    for p in (paths if paths is not None else list(idx)):
        v = classify(p, ctx, empty=(idx.get(p) == esha), space_paths=space_paths)
        if v:
            out.append(v)
    return out


def git_gate(root: Path | None = None, label: str = "pre-commit") -> int:
    """Tầng git: soi file mới của commit, tự sửa phần chắc chắn, chặn phần còn lại."""
    root = root or _toplevel()
    if not (root / LAYOUT_REL).exists():
        return 0
    ctx = load_ctx(root)
    new = staged_new_paths(root)
    if not new:
        return 0
    idx = index_map(root)
    vs = scan(root, new, ctx, idx)
    if not vs:
        return 0
    fixed, failed = [], []
    for v in vs:
        if v["fix"]:
            ok, note = apply_fix(root, v, idx)
            (fixed if ok else failed).append((v, note))
        else:
            failed.append((v, ""))
    if fixed:
        print(f"[repo-layout] Đã tự xếp {len(fixed)} file về đúng chỗ trong commit này:", file=sys.stderr)
        for v, note in fixed[:40]:
            print(f"  · {note}", file=sys.stderr)
        if len(fixed) > 40:
            print(f"  · … (+{len(fixed) - 40} file)", file=sys.stderr)
    if failed:
        print(f"[repo-layout] CHẶN {label}: {len(failed)} file mới nằm sai chỗ, không tự xếp được:", file=sys.stderr)
        for v, note in failed[:40]:
            print(f"  ✗ {v['path']}\n      {v['msg']}" + (f" ({note})" if note else ""), file=sys.stderr)
        if len(failed) > 40:
            print(f"  ✗ … (+{len(failed) - 40} file)", file=sys.stderr)
        print("  Dời các file trên về đúng chỗ (git mv) rồi commit lại. Luật: config/repo_layout.json + "
              "config/data_scopes.json.", file=sys.stderr)
        return BLOCK
    return 0


def git_post_merge(root: Path | None = None) -> int:
    """Gộp tiến thẳng / pull không tạo commit → chỉ NHẮC, không đổi cây làm việc."""
    root = root or _toplevel()
    if not (root / LAYOUT_REL).exists():
        return 0
    if _git(root, "rev-parse", "--verify", "-q", "ORIG_HEAD").returncode != 0:
        return 0
    r = _git(root, "diff", "--name-status", "-z", "-M", "--diff-filter=AR", "ORIG_HEAD", "HEAD")
    new = _parse_name_status(r.stdout)
    if not new:
        return 0
    vs = scan(root, new, None, tree_map(root, "HEAD"))
    if vs:
        print(f"[repo-layout] NHẮC: lần gộp vừa rồi mang vào {len(vs)} file sai chỗ:", file=sys.stderr)
        for v in vs[:20]:
            print(f"  · {v['path']} — {v['msg']}", file=sys.stderr)
        print("  Tự xếp phần chắc chắn: `python scripts/repo_layout_guard.py --fix --apply` rồi commit.", file=sys.stderr)
    return 0


# ------------------------------------------------------------------ hook Claude Code

def _rel_in_repo(file_path: str, root: Path) -> str | None:
    try:
        p = Path(file_path)
        if not p.is_absolute():
            p = root / p
        rel = os.path.relpath(os.path.normcase(str(p.resolve())), os.path.normcase(str(root.resolve())))
    except Exception:
        return None
    if rel.startswith("..") or os.path.isabs(rel):
        return None
    # relpath trên chữ thường (normcase) → lấy lại chữ hoa/thường thật từ đường dẫn gốc
    full = str(Path(file_path) if Path(file_path).is_absolute() else root / file_path).replace("\\", "/")
    tail = full[-len(rel):] if len(rel) <= len(full) else rel
    return tail.replace("\\", "/")


def main() -> int:
    """PreToolUse(Write): tạo file MỚI sai chỗ → deny kèm đường dẫn đúng."""
    try:
        raw = sys.stdin.read()
        event = json.loads(raw) if raw.strip() else {}
        if not isinstance(event, dict) or event.get("tool_name") != "Write":
            return 0
        fp = (event.get("tool_input") or {}).get("file_path") or ""
        if not fp or Path(fp).exists():
            return 0
        root = REPO
        if not (root / LAYOUT_REL).exists():
            return 0
        rel = _rel_in_repo(fp, root)
        if not rel:
            return 0
        v = classify(rel, load_ctx(root))
        if not v:
            return 0
        if _git(root, "check-ignore", "-q", "--", rel).returncode == 0:
            return 0  # vùng gitignore (tmp/, cache) — không vào git, không canh
        dst = v["fix"][1] if v["fix"] and v["fix"][0] == "move" else None
        reason = (f"⛔ [repo-layout] `{rel}` nằm SAI CHỖ theo kiến trúc repo: {v['msg']}"
                  + (f"\n→ Ghi vào `{dst}` thay vì đường dẫn này." if dst else "")
                  + "\nLuật: config/repo_layout.json (gốc repo + cấp đầu sản phẩm) · config/data_scopes.json "
                    "(dữ liệu nào được ở gốc). Đường dẫn dữ liệu trong tài liệu là TƯƠNG ĐỐI với "
                    "`products/<MÃ>/` (phép đổi gốc, CLAUDE.md).")
        try:
            from hook_gate import deny_payload
            payload = deny_payload(reason)
        except Exception:
            payload = {"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                              "permissionDecision": "deny",
                                              "permissionDecisionReason": reason}}
        print(json.dumps(payload, ensure_ascii=False))
        return 0
    except Exception:
        return 0  # fail-open


# ------------------------------------------------------------------ selftest

def _fake_ctx() -> dict:
    return {
        "layout": {
            "root_allowed": {"dirs": {"products": "", "Portfolio": "", "scripts": "", "Raw Data": "",
                                      "Audited": "", "Reports": "", "knowledge-base": "", "config": ""},
                             "files": {"README.md": "", "setup.py": ""}},
            "area_root_files_allowed": {"names": ["README.md", ".gitkeep"]},
            "product_top_allowed": {"dirs": {"Raw Data": "", "Audited": "", "Reports": "", "Finalized": "",
                                             "knowledge-base": "", "product-info": "", "scripts": "", "web": ""},
                                    "files": ["README.md", ".gitkeep"]},
            "auto_fix": {"fragment_empty_files": True, "product_by_filename_code": True, "portfolio_dirs": True},
        },
        "scopes": {
            "default_scope": "product",
            "families": {"GA4": {"scope": "product"}, "Campaign": {"scope": "product"},
                         "Market Metrics": {"scope": "vertical"}, "FX": {"scope": "global"},
                         "Social Data": {"scope": "product", "overrides": {"research_voice": "vertical",
                                                                           "reddit": "global"}},
                         "UA": {"scope": "product", "overrides": {"Paid Ads/ASA Portfolio": "portfolio"}}},
            "global_output_dirs": ["Audited/market-trends", "Reports/Research"],
            "portfolio_dirs": ["Audited/asa-portfolio"],
            "knowledge_base_shared": ["methodology", "vertical"],
        },
        "codes": ["XA", "XB", "X9"],
        "vertical_of": {"XA": "art", "XB": "ja", "X9": "en"},
        "verticals": {"art", "ja", "en", "multi"},
    }


def _selftest_classify() -> list:
    ctx = _fake_ctx()
    real = ["products/XA/Raw Data/GA4/adhoc/x_XA_1.csv", "products/XA/Raw Data/UA/Paid Ads/Meta/m_XA.csv"]
    cases = [
        # (đường dẫn, rỗng?, kind mong đợi hoặc None, fix mong đợi)
        ("Data/GA4/adhoc/x_XA_1.csv", True, "fragment", ("delete",)),
        ("products/XA/Raw", True, "fragment", ("delete",)),
        ("Data/UA/Paid", True, "fragment", ("delete",)),
        ("Ads/Meta/m_XA.csv", True, "fragment", ("delete",)),
        ("Data/GA4/adhoc/x_XA_1.csv", False, "unknown-root", None),        # không rỗng → không phải mảnh
        ("Raw Data/GA4/daily/ga4_daily_XA_2026.csv", False, "root-product-data",
         ("move", "products/XA/Raw Data/GA4/daily/ga4_daily_XA_2026.csv")),
        ("Raw Data/Campaign/UGC/VN_AFF.csv", False, "root-product-data", None),
        ("Raw Data/GA4/x_XA_XB.csv", False, "root-product-data", None),  # hai mã → không đoán
        ("Raw Data/Market Metrics/ja/2026/st.csv", False, None, None),
        ("Raw Data/Market Metrics/2026/SensorTower/st.csv", False, "root-vertical-missing", None),
        ("Raw Data/Market Metrics/2026/st_XB.csv", False, "root-vertical-missing",
         ("move", "Raw Data/Market Metrics/ja/2026/st_XB.csv")),
        ("Raw Data/Social Data/research_voice/ja/id/c.csv", False, None, None),
        ("Raw Data/Social Data/reddit/x.csv", False, None, None),
        ("Raw Data/Social Data/comments_VN_owned.json", False, "root-product-data", None),
        ("Raw Data/FX/usdvnd_daily.csv", False, None, None),
        ("Raw Data/UA/Paid Ads/ASA Portfolio/a.csv", False, "root-portfolio-data",
         ("move", "Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/a.csv")),
        ("Raw Data/README.md", False, None, None),
        ("Raw Data/[x] design.png", False, "root-product-data", None),
        ("Audited/market-trends/a.csv", False, None, None),
        ("Audited/asa-portfolio/b.csv", False, "root-portfolio-data", ("move", "Portfolio/Audited/asa-portfolio/b.csv")),
        ("Audited/Social Data/research_voice/ja/c.csv", False, "root-product-data", None),
        ("Reports/Research/r.md", False, None, None),
        ("Finalized/aso/x_XB.png", False, "root-product-data", ("move", "products/XB/Finalized/aso/x_XB.png")),
        ("knowledge-base/methodology/a.md", False, None, None),
        ("knowledge-base/actions/global.md", False, "root-product-data", None),
        ("site-web/index.html", False, "unknown-root", None),
        ("My Abby_Skill Campaign.png", False, "unknown-root", None),
        ("README.md", False, None, None),
        ("Portfolio/Audited/x.csv", False, None, None),
        ("scripts/x.py", False, None, None),
        ("products/XA/web/index.html", False, None, None),
        ("products/XB/Onboarding/a.md", False, "product-top", None),
        ("products/XB/notes.md", False, "product-top", None),
        ("products/XB/README.md", False, None, None),
        ("products/ZZ/Raw Data/x.csv", False, "product-undeclared", None),
    ]
    fails = []
    for path, empty, kind, fix in cases:
        v = classify(path, ctx, empty=empty, space_paths=real)
        got_kind = v["kind"] if v else None
        got_fix = v["fix"] if v else None
        if got_kind != kind or (kind and got_fix != fix):
            fails.append(f"{path} (rỗng={empty}): mong {kind}/{fix}, ra {got_kind}/{got_fix}")
    return fails


def _selftest_git() -> list:
    """Repo tạm thật: stage file sai chỗ → git_gate tự dời/xoá phần chắc chắn, chặn phần còn lại."""
    if not shutil.which("git"):
        return []
    fails = []
    tmp = Path(tempfile.mkdtemp(prefix="repo_layout_selftest_"))
    try:
        def g(*a):
            return _git(tmp, *a)
        g("init", "-q")
        g("config", "user.email", "selftest@example.invalid")
        g("config", "user.name", "selftest")
        g("config", "core.hooksPath", ".no-hooks")
        g("config", "core.autocrlf", "false")
        ctx = _fake_ctx()
        (tmp / "config").mkdir()
        (tmp / LAYOUT_REL).write_text(json.dumps(ctx["layout"]), encoding="utf-8")
        (tmp / SCOPES_REL).write_text(json.dumps(ctx["scopes"]), encoding="utf-8")
        projects = {"projects": {c: {"taxonomy": {"language": ctx["vertical_of"][c]}} for c in ctx["codes"]}}
        (tmp / PROJECTS_REL).write_text(json.dumps(projects), encoding="utf-8")
        (tmp / TAXONOMY_REL).write_text(json.dumps({"dimensions": {"language": {"values": {"multi": {}}}}}),
                                        encoding="utf-8")
        real = tmp / "products/XA/Raw Data/GA4/adhoc/x_XA_1.csv"
        real.parent.mkdir(parents=True)
        real.write_text("a,b\n1,2\n", encoding="utf-8")
        g("add", "-A")
        g("commit", "-q", "-m", "init")
        # lượt 1: mảnh rỗng + dữ liệu có mã → tự sửa hết, commit qua
        frag = tmp / "Data/GA4/adhoc/x_XA_1.csv"
        frag.parent.mkdir(parents=True)
        frag.write_bytes(b"")
        (tmp / "products/XA/Raw").write_bytes(b"")
        stray = tmp / "Raw Data/GA4/daily/ga4_daily_XA_2026.csv"
        stray.parent.mkdir(parents=True)
        stray.write_text("d\n1\n", encoding="utf-8")
        g("add", "-A")
        rc = git_gate(tmp)
        idx = index_map(tmp)
        if rc != 0:
            fails.append(f"git lượt 1: mong mã 0, ra {rc}")
        if "Data/GA4/adhoc/x_XA_1.csv" in idx or "products/XA/Raw" in idx:
            fails.append("git lượt 1: mảnh rỗng vẫn còn trong index")
        if frag.exists():
            fails.append("git lượt 1: mảnh rỗng vẫn còn trên đĩa")
        if "products/XA/Raw Data/GA4/daily/ga4_daily_XA_2026.csv" not in idx:
            fails.append("git lượt 1: file có mã XA chưa được dời vào products/XA/")
        if "Raw Data/GA4/daily/ga4_daily_XA_2026.csv" in idx:
            fails.append("git lượt 1: bản ở gốc vẫn còn trong index")
        g("commit", "-q", "-m", "lượt 1")
        # lượt 2: dữ liệu không suy ra được chủ → CHẶN, không đụng gì
        odd = tmp / "Raw Data/Campaign/UGC/VN_AFF.csv"
        odd.parent.mkdir(parents=True)
        odd.write_text("x\n", encoding="utf-8")
        g("add", "-A")
        rc = git_gate(tmp)
        if rc != BLOCK:
            fails.append(f"git lượt 2: mong mã {BLOCK} (chặn), ra {rc}")
        if "Raw Data/Campaign/UGC/VN_AFF.csv" not in index_map(tmp):
            fails.append("git lượt 2: cổng tự ý dời file không suy ra được chủ")
    except Exception as exc:  # pragma: no cover
        fails.append(f"git selftest lỗi: {exc!r}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return fails


def selftest() -> int:
    import io
    from contextlib import redirect_stderr
    fails = _selftest_classify()
    with redirect_stderr(io.StringIO()):
        fails += _selftest_git()
    # cây thật: khai báo đọc được
    try:
        load_ctx(REPO)
    except Exception as exc:
        fails.append(f"không đọc được khai báo thật: {exc!r}")
    if fails:
        print("[repo-layout] selftest: FAIL")
        for f in fails:
            print("  ✗ " + f)
        return 1
    print("[repo-layout] selftest: PASS")
    return 0


# ------------------------------------------------------------------ CLI

def cli() -> int:
    ap = argparse.ArgumentParser(description="Cổng bố cục repo")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--fix", action="store_true", help="dời/xoá phần chắc chắn (mặc định diễn tập)")
    ap.add_argument("--apply", action="store_true", help="dùng với --fix: làm thật")
    ap.add_argument("--git-pre-commit", action="store_true")
    ap.add_argument("--git-pre-merge-commit", action="store_true")
    ap.add_argument("--git-post-merge", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(errors="replace")
    except Exception:
        pass
    if a.selftest:
        return selftest()
    try:
        if a.git_pre_commit:
            return git_gate(label="commit")
        if a.git_pre_merge_commit:
            return git_gate(label="merge")
        if a.git_post_merge:
            return git_post_merge()
    except Exception as exc:  # cổng hỏng → hook bỏ qua (fail-open)
        print(f"[repo-layout] cổng lỗi hạ tầng, bỏ qua: {exc!r}", file=sys.stderr)
        return 1
    root = _toplevel()
    idx = index_map(root)
    vs = scan(root, None, None, idx)
    if a.json:
        print(json.dumps({"violations": vs}, ensure_ascii=False))
        return 0
    if a.fix:
        done = 0
        for v in vs:
            if not v["fix"]:
                continue
            if a.apply:
                ok, note = apply_fix(root, v, idx)
                print(("✓ " if ok else "✗ ") + note)
                done += ok
            else:
                print(f"(diễn tập) {v['path']} → {v['fix'][1] if v['fix'][0] == 'move' else 'xoá'}")
        left = [v for v in vs if not v["fix"]]
        if left:
            print(f"\nCòn {len(left)} file không tự xếp được (phải dời tay):")
            for v in left:
                print(f"  · {v['path']} — {v['msg']}")
        return 0
    if not vs:
        print("[repo-layout] OK — mọi file đúng chỗ theo config/repo_layout.json + config/data_scopes.json.")
        return 0
    by_kind = {}
    for v in vs:
        by_kind.setdefault(v["kind"], []).append(v)
    print(f"[repo-layout] {len(vs)} file sai chỗ:")
    for kind, rows in by_kind.items():
        print(f"\n## {kind} ({len(rows)})")
        for v in rows[:60]:
            fx = (" → " + v["fix"][1]) if v["fix"] and v["fix"][0] == "move" else (" → xoá" if v["fix"] else "")
            print(f"  · {v['path']}{fx}")
        if len(rows) > 60:
            print(f"  · … (+{len(rows) - 60})")
    return 1


if __name__ == "__main__":
    # hook_dispatch.py gọi thẳng main() (chuỗi `write`); chạy tay thì luôn là CLI. `--hook` = chạy main() bằng tay.
    if "--hook" in sys.argv[1:]:
        sys.exit(main())
    sys.exit(cli())
