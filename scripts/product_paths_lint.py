#!/usr/bin/env python3
"""Kiểm TĨNH cách script dùng bộ giải đường dẫn theo sản phẩm — không chạy script nào.

Vì sao kiểm tĩnh (bài học 21/08/2026): soi script bằng cách chạy `--help` là sai — nhiều
script trong repo không dùng argparse nên `--help` bị bỏ qua và script CHẠY THẬT. Trong đó
có script quét `Raw Data/` đổi xlsx sang csv rồi XOÁ xlsx. Nhập module cũng không an toàn
vì các script kiểu "toàn bộ logic ở cấp module". Vì vậy cổng này chỉ đọc AST.

Tám lỗi nó bắt:
  P1  dùng `raw_dir` / `reports_dir` / ... mà chưa import bộ giải.
  P2  dùng `PROJECT` / `FP` trước khi gán (codemod chèn hằng sai thứ tự → NameError lúc chạy).
  P3  còn gõ cứng `"Raw Data"` / `Path("Raw Data/...")` ở tầng script (trừ vùng miễn trừ).
  P4  còn mã dự án gõ cứng trong tên file (`{mã}_...`) thay vì lấy từ registry.
  P5  còn trỏ cứng brand/asset sản phẩm (`references/product-info`) thay vì product_info_dir().
  P6  script khai đa-sản-phẩm mà quên `code=` (xem `multi_product_scripts`).
  P7  còn bố cục CŨ: nối mã sản phẩm vào SAU thư mục dùng chung (`Raw Data/<mã>/…`) thay vì
      `products/<mã>/Raw Data/…`.
  P8  mẫu tên file dữ liệu KHÔNG chừa chỗ cho mã sản phẩm, trong khi chính repo đã đặt tên
      họ dữ liệu đó có mã ở nơi khác (bên ghi đóng mã vào tên, bên đọc quét `*` → đọc nhầm
      hoặc không thấy file nào sau khi đổi tên).

Chỉ dùng thư viện chuẩn (giữ zero-setup).

Mã thoát: 1 nếu có vi phạm trên file ĐANG ĐƯỢC GIT THEO DÕI, 0 nếu sạch. Vi phạm nằm trong
file chưa được git theo dõi (chỉ sống trên một máy) chỉ được in dưới dạng GHI CHÚ và không
làm đỏ cổng — bản người khác pull về không có file đó nên bắt đỏ là báo động giả.

CLI:
    python scripts/product_paths_lint.py            # kiểm toàn bộ scripts/
    python scripts/product_paths_lint.py --json
"""
from __future__ import annotations

import argparse
import ast
import io
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from registry import repo_root  # noqa: E402

RESOLVER_NAMES = {
    "raw_dir", "reports_dir", "audited_dir", "finalized_dir", "kb_dir",
    "product_info_dir", "portfolio_dir", "shared_kb_dir", "file_prefix",
    "paid_spine_path", "paid_spine_read_path", "paid_spine_legacy_path", "focus",
}

# Bộ giải trả về THƯ MỤC của sản phẩm (đã nằm dưới products/<mã>/). Nối thêm mã sản phẩm
# vào sau chúng = bố cục cũ lồng hai lần. `portfolio_dir`/`shared_kb_dir` cố ý không có ở
# đây: hai tầng đó không thuộc sản phẩm nào nên chia theo mã là hợp lệ.
DIR_RESOLVERS = {
    "raw_dir", "reports_dir", "audited_dir", "finalized_dir", "kb_dir", "product_info_dir",
}

# Vùng miễn trừ: chính hạ tầng phạm vi, và các cổng coi "Raw Data/" là MẪU SO KHỚP
# (chuỗi để đối chiếu đường dẫn) chứ không phải đường dẫn để mở file.
EXEMPT = {
    "scripts/product.py",
    "scripts/product_init.py",
    "scripts/products_lint.py",
    "scripts/product_paths_lint.py",
    "scripts/for_each_product.py",
    "scripts/golden_run.py",
    "scripts/migrate_to_products.py",
    "scripts/registry.py",
    "scripts/lib/product.mjs",
    "scripts/lib/agnostic_tokens.py",
    "scripts/report_lint.py",
    "scripts/repo_consistency_guard.py",
    "scripts/visualizer_gate_guard.py",
    "scripts/policy_guard.py",
    "scripts/test_policy_guard.py",
    "scripts/pointer_lint.py",
    "scripts/agnostic_census.py",
    "scripts/agnostic_guard.py",
    "scripts/data_registry_scan.py",
    "scripts/setup_check.py",
    # Cổng lây nhiễm dữ liệu: ca thử của nó dựng TÊN FILE GIẢ ("QA_busMetrics_…",
    # "paid_ads_QZZ_all_cleaned.csv") để kiểm chính bộ nhận diện mã trong tên file. Đếm
    # chúng là cổng này bắt cổng kia đang làm đúng việc của nó — 4/15 phát hiện là dương
    # tính giả kiểu đó, và báo động giả dạy người ta bỏ qua cảnh báo thật.
    "scripts/product_data_scope_lint.py",
}

# Mức NHẮC: lớp phát hiện còn nợ tồn đọng, in ra đầy đủ nhưng KHÔNG nhuộm đỏ cổng.
# Phải khớp `warn_checks` mà `repo_consistency_guard.check_product_paths_lint` đang dùng —
# hai đường chạy cùng một bộ luật mà cho hai mã thoát khác nhau thì không ai biết tin bên nào.
WARN_CHECKS = {"P8"}

# Chỉ bắt ĐÚNG ba khuôn dựng đường dẫn từ gốc repo. Không bắt bare literal "Raw Data":
# `raw_dir("Social Data", "Raw Data", ...)` là hợp lệ — trong `Social Data/` có thật một
# thư mục con tên `Raw Data`, bắt cả nó là báo động giả.
RAW_LITERAL_RX = re.compile(
    r'[A-Za-z_][A-Za-z0-9_]*\s*/\s*"Raw Data"'          # BASE / "Raw Data" / ...
    r'|Path\(\s*"Raw Data'                                # Path("Raw Data/...")
    r'|os\.path\.join\(\s*[A-Za-z_][A-Za-z0-9_]*\s*,\s*"Raw Data"'  # os.path.join(BASE, "Raw Data", ...)
)
PROJECT_CODE_IN_NAME_RX = re.compile(r'["\'](?:[A-Z0-9]{2,4})_(?:busMetrics|marketMetrics|kw|salesPkg|iosPrice|powerbi)')

# P5 — brand/asset của sản phẩm: trỏ cứng vào `references/product-info` là mọi creative của
# sản phẩm khác mang brand SAI (không crash, chỉ sai). Phải đi qua product_info_dir().
PRODUCT_INFO_RX = re.compile(
    r'[A-Za-z_][A-Za-z0-9_]*\s*/\s*"references"\s*/\s*"product-info"'
    r'|Path\(\s*"references/product-info'
    r'|path\.join\(\s*[A-Za-z_][A-Za-z0-9_]*\s*,\s*"references"\s*,\s*"product-info"'
)

# ── P7: bố cục thư mục con theo mã sản phẩm kiểu cũ ────────────────────────────
# Thư mục DÙNG CHUNG mà bố cục cũ hay nối mã vào sau. `products` cố ý vắng mặt:
# `products/<mã>/Raw Data/…` chính là bố cục ĐÚNG.
SHARED_ROOT_RX = r'(?:Raw Data|Reports|Audited|Finalized|knowledge-base|product-info|Portfolio)'
# Chỗ dành cho mã sản phẩm khi nó là biến/f-string.
CODE_SLOT_RX = r'\{[^{}/]*(?:\bfp\b|prefix|code|project|product)[^{}/]*\}'
# Tên biến/hàm thường giữ mã sản phẩm — dùng cho nhánh AST.
CODE_NAMES = {"PROJECT", "CODE", "code", "project", "product_code", "PROJECT_CODE", "proj", "_project"}
CODE_CALLS = {"focus", "project_code", "main_product"}

# ── P8: mẫu tên file dữ liệu thiếu chỗ cho mã sản phẩm ─────────────────────────
# Chỉ soi file DỮ LIỆU (.json bị loại: `paid_ads_engines.json` là cấu hình dùng chung,
# không phải dữ liệu của một sản phẩm).
DATA_FILE_EXT = (".csv", ".xlsx", ".xls", ".tsv", ".parquet")
# Không đặt độ dài tối thiểu: bỏ qua chuỗi ngắn (`"UA"`) làm lệch cặp nháy, và tên file
# ngay sau đó bị nuốt mất — lỗi này đã bắt được lúc chạy thử.
STRING_LITERAL_RX = re.compile(r'"([^"\n]{0,200})"' + r"|'([^'\n]{0,200})'" + r'|`([^`\n]{0,200})`')
# Chỗ dành cho mã sản phẩm NGAY TRONG tên file: `{FP}`, `{code}`, `{project_token}`,
# `(?P<code>…)`, hoặc lớp ký tự bắt mã trong regex.
NAME_CODE_SLOT_RX = re.compile(
    r'\$?\{[^{}]*(?:\bfp\b|prefix|code|project|product)[^{}]*\}'
    r'|\(\?P<code>'
    r'|\[A-Za-z0-9\]\{',
    re.I,
)
# Mã sản phẩm cũng có thể được nối vào TRƯỚC chuỗi: `re.escape(file_prefix(P)) + r"busMetrics_…"`.
NAME_CODE_PREFIXED_RX = re.compile(r'file_prefix\s*\(|\bFP\b')
# Bỏ phần đầu là placeholder/neo regex để hai cách viết cùng một họ dữ liệu quy về một khoá.
LEADING_SLOT_RX = re.compile(r'^(?:\^|\$?\{[^{}]*\}|\(\?P<[^>]*>[^)]*\))+_?')
STATIC_TOKEN_RX = re.compile(r'^[A-Za-z][A-Za-z0-9]*$')


_MPS_CACHE: set | None = None
_CODES_CACHE: list | None = None
_LEGACY_SUBDIR_RX_CACHE: re.Pattern | None = None


def _multi_product_scripts() -> set:
    """Tên script được khai là xử lý nhiều sản phẩm trong cùng một tiến trình."""
    global _MPS_CACHE
    if _MPS_CACHE is not None:
        return _MPS_CACHE
    try:
        cfg = json.loads((repo_root() / "config" / "data_scopes.json").read_text(encoding="utf-8-sig"))
        _MPS_CACHE = set(cfg.get("multi_product_scripts") or [])
    except Exception:
        _MPS_CACHE = set()
    return _MPS_CACHE


def declared_codes() -> list:
    """Mã sản phẩm ĐÃ KHAI trong config/projects.json.

    Bắt mã theo khuôn "hai tới tám chữ hoa" là hỏng: `Raw Data/UA/`, `Raw Data/FX/`,
    `Raw Data/GA4/` đều trông y hệt một mã sản phẩm. Chỉ danh sách khai báo mới phân biệt
    được thư mục nghiệp vụ với mã sản phẩm.
    """
    global _CODES_CACHE
    if _CODES_CACHE is not None:
        return _CODES_CACHE
    try:
        from registry import project_codes
        _CODES_CACHE = sorted(project_codes())
    except Exception:
        _CODES_CACHE = []
    return _CODES_CACHE


def _legacy_subdir_rx() -> re.Pattern | None:
    """`Raw Data/MA/…`, `Reports/{code}/…` — mã sản phẩm nối SAU thư mục dùng chung."""
    global _LEGACY_SUBDIR_RX_CACHE
    if _LEGACY_SUBDIR_RX_CACHE is not None:
        return _LEGACY_SUBDIR_RX_CACHE
    codes = declared_codes()
    alts = [CODE_SLOT_RX]
    if codes:
        alts.append(r'(?:' + "|".join(re.escape(c) for c in codes) + r')')
    _LEGACY_SUBDIR_RX_CACHE = re.compile(
        SHARED_ROOT_RX + r'[/\\](?:' + "|".join(alts) + r')(?=[/\\"\'`])'
    )
    return _LEGACY_SUBDIR_RX_CACHE


def _is_code_expr(node: ast.AST) -> bool:
    """Biểu thức này có phải là MÃ SẢN PHẨM không (biến quen tên, lời gọi chốt, hằng đã khai)."""
    if isinstance(node, ast.Name) and node.id in CODE_NAMES:
        return True
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in CODE_CALLS:
        return True
    if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value in declared_codes():
        return True
    return False


def _family_key(literal: str) -> str:
    """Khoá HỌ DỮ LIỆU của một tên file: hai đoạn tĩnh đầu tiên sau khi bỏ placeholder.

    `{FP}busMetrics_JP_iOS_2025.csv` và `{code}_busMetrics_VN_Adr_2026.csv` cùng ra
    `busmetrics`; `paid_ads_fb_cleaned.csv` và `paid_ads_{code}_{ch}_cleaned.csv` cùng ra
    `paid_ads`. Nhờ vậy repo tự khai họ nào đã đóng mã vào tên, không phải liệt kê tay.
    """
    base = re.split(r'[/\\]', literal)[-1]
    base = LEADING_SLOT_RX.sub("", base)
    toks = []
    for tok in base.split("_"):
        tok = tok.split(".")[0]
        if not STATIC_TOKEN_RX.match(tok):
            break
        toks.append(tok.lower())
        if len(toks) == 2:
            break
    return "_".join(toks)


def _data_name_literals(line: str):
    """Trả (literal, đã_có_chỗ_cho_mã) cho mọi chuỗi trông như TÊN FILE DỮ LIỆU trên dòng."""
    out = []
    for m in STRING_LITERAL_RX.finditer(line):
        lit = next((g for g in m.groups() if g is not None), None)
        if not lit or " " in lit or "_" not in lit:
            continue
        if not lit.lower().endswith(DATA_FILE_EXT):
            continue
        before = line[max(0, m.start() - 40):m.start()]
        slotted = bool(NAME_CODE_SLOT_RX.search(lit)) or bool(NAME_CODE_PREFIXED_RX.search(before))
        out.append((lit, slotted))
    return out


def keyed_families(sources) -> set:
    """Họ dữ liệu mà repo ĐÃ đóng mã sản phẩm vào tên ở ít nhất một chỗ."""
    keyed = set()
    for rel, src in sources:
        for line in src.split("\n"):
            stripped = line.lstrip()
            if stripped.startswith(("#", "//", "*")):
                continue
            for lit, slotted in _data_name_literals(line):
                if slotted:
                    fam = _family_key(lit)
                    if fam:
                        keyed.add(fam)
    return keyed


def _module_level_names(tree: ast.Module) -> dict:
    """{tên: dòng gán đầu tiên} cho phép gán ở cấp module."""
    out: dict = {}
    for node in tree.body:
        targets = []
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
            targets = [node.target]
        for t in targets:
            if isinstance(t, ast.Name) and t.id not in out:
                out[t.id] = node.lineno
    return out


def _imported_names(tree: ast.Module) -> set:
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            for a in node.names:
                names.add(a.asname or a.name)
        elif isinstance(node, ast.Import):
            for a in node.names:
                names.add((a.asname or a.name).split(".")[0])
    return names


def _line_checks(rel: str, src: str, families: set | None = None) -> list:
    """Kiểm theo DÒNG — dùng được cho cả Python và JavaScript."""
    findings = []
    if rel in EXEMPT:
        return findings
    legacy_rx = _legacy_subdir_rx()
    # P8 chỉ báo khi CHÍNH FILE NÀY không có chỗ nào đóng mã cho họ đó: đọc tên cũ ngay
    # bên cạnh tên mới là nhánh lùi có chủ ý (`paid_spine_read_path`), không phải lỗi.
    slotted_here = set()
    if families:
        for line in src.split("\n"):
            for lit, slotted in _data_name_literals(line):
                if slotted:
                    fam = _family_key(lit)
                    if fam:
                        slotted_here.add(fam)
    for i, line in enumerate(src.split("\n"), 1):
        stripped = line.lstrip()
        if stripped.startswith(("#", "//", "*")) or "agnostic-ok:" in line:
            continue
        if RAW_LITERAL_RX.search(line):
            findings.append(("P3", i, f"còn gõ cứng đường dẫn dữ liệu: {line.strip()[:90]}"))
        if PROJECT_CODE_IN_NAME_RX.search(line):
            findings.append(("P4", i, f"còn mã dự án trong tên file: {line.strip()[:90]}"))
        if PRODUCT_INFO_RX.search(line):
            findings.append((
                "P5", i,
                f"còn trỏ cứng brand/asset sản phẩm (dùng product_info_dir()): {line.strip()[:90]}",
            ))
        if legacy_rx is not None and legacy_rx.search(line):
            findings.append((
                "P7", i,
                "bố cục cũ — mã sản phẩm nối SAU thư mục dùng chung (đúng: products/<mã>/…): "
                f"{line.strip()[:90]}",
            ))
        if families:
            for lit, slotted in _data_name_literals(line):
                if slotted:
                    continue
                fam = _family_key(lit)
                if not fam or fam not in families or fam in slotted_here:
                    continue
                findings.append((
                    "P8", i,
                    f"mẫu tên file `{lit}` không chừa chỗ cho mã sản phẩm, trong khi họ "
                    f"`{fam}` ở nơi khác đã đóng mã vào tên",
                ))
    return findings


def lint_file(rel: str, src: str, families: set | None = None) -> list:
    # File JavaScript: chỉ kiểm theo dòng. `ast` của Python không parse được `.mjs`, và
    # coi mọi file .mjs là "cú pháp lỗi" thì cổng thành vô dụng vì toàn báo động giả.
    if rel.endswith((".mjs", ".js")):
        return _line_checks(rel, src, families)

    findings = []
    try:
        tree = ast.parse(src)
    except SyntaxError as exc:
        return [("P0", getattr(exc, "lineno", 0), f"cú pháp lỗi: {exc.msg}")]

    imported = _imported_names(tree)
    # Hàm định nghĩa NGAY trong file cũng tính là "có" — bản thân scripts/product.py định
    # nghĩa chính các hàm này, không phải đi import.
    imported |= {
        n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    assigned = _module_level_names(tree)
    used_resolver = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in RESOLVER_NAMES:
            used_resolver.add(node.func.id)

    # P1 — dùng bộ giải mà chưa import
    for name in sorted(used_resolver - imported):
        findings.append(("P1", 0, f"dùng `{name}()` nhưng chưa import từ product"))

    # P2 — dùng PROJECT/FP ở cấp module TRƯỚC dòng gán
    for const in ("PROJECT", "FP"):
        if const not in assigned:
            continue
        def_line = assigned[const]
        for node in tree.body:
            for sub in ast.walk(node):
                if isinstance(sub, ast.Name) and sub.id == const and sub.lineno < def_line:
                    findings.append((
                        "P2", sub.lineno,
                        f"dùng `{const}` ở dòng {sub.lineno} nhưng chỉ được gán ở dòng {def_line} "
                        "→ NameError ngay khi nhập module",
                    ))
                    break

    # P7 (nhánh AST) — nối mã sản phẩm vào SAU thư mục đã thuộc sản phẩm, hoặc nhét mã vào
    # ô THAM SỐ ĐẦU (là ô thư mục con). Cả hai đều ra products/<mã>/…/<mã>/… hoặc
    # products/<focus>/…/<mã khác>/… — dữ liệu hai sản phẩm nằm lẫn mà không lỗi.
    if rel not in EXEMPT:
        for node in ast.walk(tree):
            if (isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
                    and isinstance(node.left, ast.Call)
                    and isinstance(node.left.func, ast.Name)
                    and node.left.func.id in DIR_RESOLVERS
                    and _is_code_expr(node.right)):
                findings.append((
                    "P7", node.lineno,
                    f"`{node.left.func.id}() / <mã sản phẩm>` — thư mục đã thuộc sản phẩm rồi, "
                    "nối mã lần nữa là bố cục cũ",
                ))
            if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                    and node.func.id in DIR_RESOLVERS and node.args
                    and _is_code_expr(node.args[0])):
                findings.append((
                    "P7", node.lineno,
                    f"`{node.func.id}(<mã sản phẩm>, …)` — mã sản phẩm đi vào ô THƯ MỤC CON; "
                    "chọn sản phẩm phải dùng `code=`",
                ))

    # P6 — script khai ĐA SẢN PHẨM phải truyền `code=` vào MỌI lời gọi bộ giải.
    # Đây là script được phép đọc nhiều sản phẩm trong cùng một tiến trình; quên `code=`
    # nghĩa là lặng lẽ lấy dữ liệu của sản phẩm đang focus cho TẤT CẢ các sản phẩm — bảng
    # so ngang sẽ ra N dòng giống nhau và trông hoàn toàn hợp lệ.
    if Path(rel).name in _multi_product_scripts():
        for node in ast.walk(tree):
            if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)):
                continue
            # `portfolio_dir` / `shared_kb_dir` vốn KHÔNG thuộc sản phẩm nào (tầng danh mục
            # và tri thức dùng chung) nên không nhận `code=` — đòi chúng là báo động giả.
            if node.func.id not in RESOLVER_NAMES or node.func.id in (
                "focus", "portfolio_dir", "shared_kb_dir",
            ):
                continue
            if not any(kw.arg == "code" for kw in (node.keywords or [])):
                findings.append((
                    "P6", node.lineno,
                    f"`{node.func.id}()` trong script đa-sản-phẩm mà KHÔNG truyền `code=` — "
                    "sẽ lấy dữ liệu của sản phẩm đang focus cho mọi sản phẩm",
                ))

    if rel in EXEMPT:
        return [f for f in findings if f[0] in ("P0", "P1", "P2", "P6")]

    findings += _line_checks(rel, src, families)
    return findings


def tracked_paths(root: Path):
    """Tập file git đang theo dõi (đường dẫn tương đối, dấu /). None nếu không hỏi được git."""
    try:
        proc = subprocess.run(
            ["git", "ls-files", "-z"], cwd=str(root), capture_output=True, timeout=30,
        )
        if proc.returncode != 0:
            return None
        return {p.decode("utf-8", "replace") for p in proc.stdout.split(b"\0") if p}
    except Exception:
        return None


def collect(root: Path):
    """Đọc mọi script cần kiểm MỘT lần — luật P8 cần biết cả repo trước khi kết luận từng file."""
    sources = []
    for p in sorted(list(root.glob("scripts/**/*.py")) + list(root.glob("scripts/**/*.mjs"))):
        rel = p.relative_to(root).as_posix()
        if "/archive/" in rel or "/dist/" in rel or "node_modules" in rel:
            continue
        sources.append((rel, io.open(p, encoding="utf-8", errors="replace").read()))
    return sources


UNTRACKED_NOTE = (
    "file chưa được git theo dõi (chỉ sống trên máy này) — KHÔNG tính vào cổng đỏ vì bản "
    "người khác pull về không có file đó"
)


def main() -> int:
    ap = argparse.ArgumentParser(description="Kiểm tĩnh cách dùng bộ giải đường dẫn sản phẩm")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    root = repo_root()
    sources = collect(root)
    families = keyed_families(sources)
    tracked = tracked_paths(root)

    rows, notes = [], []
    for rel, src in sources:
        untracked = tracked is not None and rel not in tracked
        for code, line, msg in lint_file(rel, src, families):
            row = {"check": code, "file": rel, "line": line, "message": msg,
                   "blocking": not untracked}
            if untracked:
                row["note"] = UNTRACKED_NOTE
                notes.append(row)
            else:
                rows.append(row)

    n_files = len(sources)
    if args.json:
        print(json.dumps(rows + notes, ensure_ascii=False, indent=2))
        return 1 if any(r["check"] not in WARN_CHECKS for r in rows) else 0

    if not rows and not notes:
        print(f"[paths-lint] OK — {n_files} script, không chỗ nào gõ cứng đường dẫn dữ liệu.")
        return 0
    block_rows = [r for r in rows if r["check"] not in WARN_CHECKS]
    warn_rows = [r for r in rows if r["check"] in WARN_CHECKS]
    if block_rows:
        print(f"[paths-lint] {len(block_rows)} vấn đề CHẶN / {n_files} script:", file=sys.stderr)
        for r in block_rows:
            loc = f":{r['line']}" if r["line"] else ""
            print(f"  [{r['check']}] {r['file']}{loc}: {r['message']}", file=sys.stderr)
    if warn_rows:
        print(f"[paths-lint] {len(warn_rows)} NHẮC (nợ tồn đọng, không chặn) / {n_files} script:",
              file=sys.stderr)
        for r in warn_rows:
            loc = f":{r['line']}" if r["line"] else ""
            print(f"  [{r['check']}·nhắc] {r['file']}{loc}: {r['message']}", file=sys.stderr)
    if notes:
        print(f"[paths-lint] {len(notes)} ghi chú — {UNTRACKED_NOTE}:", file=sys.stderr)
        for r in notes:
            loc = f":{r['line']}" if r["line"] else ""
            print(f"  [{r['check']}·ghi-chú] {r['file']}{loc}: {r['message']}", file=sys.stderr)
    if not block_rows:
        print(f"[paths-lint] OK — {n_files} script; không có vi phạm mức CHẶN.")
    return 1 if block_rows else 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(main())
