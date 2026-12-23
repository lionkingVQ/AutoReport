#!/usr/bin/env python3
"""Bộ giải PHẠM VI SẢN PHẨM — trả lời hai câu: "đang làm cho sản phẩm nào" và "file nằm ở đâu".

Vì sao có module này (kế hoạch đa sản phẩm, G1-2):
`scripts/registry.py` đã trả được định danh app theo mã dự án, nhưng ĐƯỜNG DẪN dữ liệu
thì 87 script tự gõ cứng (`ROOT / "Raw Data" / ...`, và mã dự án nhúng thẳng vào tên file).
Thêm sản phẩm thứ hai vào cùng repo mà không có một bộ giải đường dẫn thì hai chuyện xảy
ra, cả hai đều KHÔNG crash:
  1. Sản phẩm B ghi lên file của sản phẩm A (tên file không có mã sản phẩm).
  2. Script tìm ở đường cũ, không thấy, trả rỗng — báo cáo thiếu thị trường mà không ai biết.

Nguyên tắc:
  * **Đổi gốc, không thêm chiều.** Script chỉ đổi `ROOT / "Raw Data"` thành `raw_dir(...)`;
    mọi thứ khác giữ nguyên. Nhờ vậy tài liệu skill viết `Raw Data/...` vẫn đúng nghĩa
    ("trong phạm vi sản phẩm đang xét").
  * **Fail-loud.** Thiếu khai báo → báo lỗi rõ. TUYỆT ĐỐI không mượn giá trị của sản
    phẩm khác, không âm thầm trả về đường dẫn ở gốc.
  * **Một sản phẩm không phải trả giá.** Đúng một sản phẩm active → không cần cờ, không
    cần biến môi trường, không bị hỏi.
  * **Dừng giữa đường vẫn chạy.** `config/data_scopes.json` có cờ `migrated` theo TỪNG
    vùng; vùng chưa dời thì trả đường dẫn cũ.

Chỉ dùng thư viện chuẩn (giữ zero-setup).

Dùng:
    import sys; sys.path.insert(0, "scripts")
    from product import raw_dir, reports_dir, kb_dir, focus, ctx

    raw_dir("Business Metrics")                 # products/<MÃ>/Raw Data/Business Metrics
    raw_dir("Market Metrics", "2026")           # Raw Data/Market Metrics/2026  (scope=vertical)
    reports_dir("UA", code=other)                # products/<MÃ>/Reports/UA của sản phẩm khác
    ctx(code).field("asc_app_id")               # qua registry, fail-loud

CLI (tự kiểm nhanh):
    python scripts/product.py                   # selftest
    python scripts/product.py --show            # in bảng đường dẫn của sản phẩm đang focus
    python scripts/product.py --json            # máy đọc (để bản Node so chéo)
"""
from __future__ import annotations

import json
import os
import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import registry as _registry  # noqa: E402  (đặt sau sys.path là có chủ ý)
from registry import (  # noqa: E402
    RegistryError,
    announce_product_fallback,
    argv_product,
    product_code_shape,
    project,
    project_codes,
    project_field,
    repo_root,
    resolve_product_code,
)

SCOPES_REL = "config/data_scopes.json"
PROJECTS_REL = "config/projects.json"
TAXONOMY_REL = "config/taxonomy.json"

PRODUCTS_DIR = "products"
PORTFOLIO_DIR = "Portfolio"

# Vùng dữ liệu: tên thư mục ở gốc  ↔  khoá cờ trong data_scopes.json.migrated
AREAS = {
    "raw": "Raw Data",
    "audited": "Audited",
    "reports": "Reports",
    "finalized": "Finalized",
    "kb": "knowledge-base",
    "product_info": "product-info",
}


class ProductError(RegistryError):
    """Lỗi phạm vi sản phẩm — kế thừa RegistryError để mọi except cũ vẫn bắt được."""


class ProductAmbiguous(ProductError):
    """Nhiều sản phẩm active mà lệnh không nói rõ làm cho sản phẩm nào."""


class ProductNotDeclared(ProductError):
    """Mã sản phẩm chưa khai trong config/projects.json."""


class DataScopeError(ProductError):
    """Họ dữ liệu chưa khai phạm vi trong config/data_scopes.json."""


# ----------------------------------------------------------------- khai báo

@lru_cache(maxsize=None)
def _scopes() -> dict:
    path = repo_root() / SCOPES_REL
    if not path.exists():
        raise DataScopeError(
            f"Không tìm thấy {SCOPES_REL}. File khai báo phạm vi dữ liệu PHẢI được commit "
            "— thiếu nó thì mọi đường dẫn đều là phỏng đoán."
        )
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise DataScopeError(f"Không đọc được {SCOPES_REL}: {exc}") from exc


@lru_cache(maxsize=None)
def _taxonomy_cfg() -> dict:
    path = repo_root() / TAXONOMY_REL
    if not path.exists():
        raise ProductError(
            f"Không tìm thấy {TAXONOMY_REL}. File khai các chiều phân loại danh mục PHẢI được commit."
        )
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise ProductError(f"Không đọc được {TAXONOMY_REL}: {exc}") from exc


def _projects_cfg() -> dict:
    """Registry dự án — ĐỌC QUA `registry._load` để chỉ có MỘT bản nhớ đệm.

    Trước đây module này tự đọc lại `config/projects.json` và tự nhớ đệm: hai bản nhớ đệm
    của cùng một file thì mô phỏng/ghi đè ở một bên không thấy ở bên kia, và hai bộ chốt
    sản phẩm trôi khỏi nhau ngay trong một lượt chạy.
    """
    try:
        return _registry._load("projects.json")
    except Exception as exc:
        raise ProductError(f"Không đọc được {PROJECTS_REL}: {exc}") from exc


def is_migrated(area_key: str) -> bool:
    """Vùng dữ liệu đã dời sang products/<MÃ>/ chưa. Vùng lạ → báo lỗi, không đoán."""
    if area_key not in AREAS:
        raise ProductError(f"Vùng dữ liệu '{area_key}' không có trong danh sách: {', '.join(sorted(AREAS))}")
    flags = _scopes().get("migrated") or {}
    name = AREAS[area_key]
    if name not in flags:
        raise DataScopeError(
            f"{SCOPES_REL} thiếu cờ migrated['{name}']. Khai true/false trước khi dùng — "
            "không có giá trị mặc định để tránh đọc sai chỗ mà không báo."
        )
    return bool(flags[name])


# ------------------------------------------------------- sản phẩm đang xét

def _argv_product() -> str | None:
    """Cờ --product/-P trên dòng lệnh. Giữ tên cũ, thân đã dời về registry (một bộ đọc)."""
    return argv_product()


def _validate(code: str, declared: dict) -> str:
    """Kiểm một mã sản phẩm TƯỜNG MINH: đúng hình dạng VÀ đã khai.

    Kiểm hình dạng là bắt buộc, không phải cho đẹp: mã đi thẳng vào `products/<MÃ>/…` nên
    `'../MA'` thoát khỏi cả cây products/ lẫn gốc repo mà không có lỗi nào (tầng dòng lệnh
    chặn được vì nó gọi focus(), nhưng tầng THƯ VIỆN — `raw_dir(..., code=...)` — thì không).
    """
    norm = product_code_shape(code)
    if norm is None:
        raise ProductNotDeclared(
            f"Mã sản phẩm '{code}' sai hình dạng — mã chỉ gồm chữ và số, 2–8 ký tự, KHÔNG "
            "được chứa ký tự đường dẫn ('/', '\\', '..') hay khoảng trắng: mã được ghép "
            f"thẳng vào `products/<MÃ>/…` nên mã lạ sẽ trỏ ra ngoài cây sản phẩm. "
            f"Mã hợp lệ: {', '.join(sorted(declared))}."
        )
    if norm not in declared:
        raise ProductNotDeclared(
            f"Mã sản phẩm '{norm}' chưa khai trong {PROJECTS_REL}. "
            f"Mã hợp lệ: {', '.join(sorted(declared))}."
        )
    return norm


def _norm_code(code: str | None) -> str | None:
    """Chuẩn hoá + kiểm mã do người gọi truyền vào. `None` giữ nguyên `None`.

    Cố ý KHÔNG gọi focus() khi code=None: có họ dữ liệu (scope=global) không thuộc sản phẩm
    nào, ép chốt sản phẩm ở đó sẽ báo lỗi oan.
    """
    if code is None:
        return None
    return _validate(code, _projects_cfg().get("projects") or {})


def focus() -> str:
    """Mã sản phẩm đang làm việc — CÙNG một bộ chốt với `registry.project_code()`.

    Thứ tự (thân nằm ở `registry.resolve_product_code`, dùng chung cho đường dẫn LẪN định
    danh app và token tên file):
      1. `--product/-P` trên dòng lệnh
      2. biến môi trường `PROJECT_CODE` (tên khai ở `env_overrides.project`)
      3. nếu đúng **MỘT** sản phẩm đang hoạt động → lấy mã đó (im lặng, không hỏi)
      4. nếu **NHIỀU** sản phẩm đang hoạt động và không có tín hiệu nào ở trên → lùi về
         `focus_project` **kèm dòng thông báo ra stderr** (không im lặng); đặt
         `strict_product_scope: true` trong registry thì bước này BÁO LỖI thay vì lùi
      5. nếu KHÔNG sản phẩm nào hoạt động → lùi về `focus_project` (repo chưa bật gì)

    Vì sao bước 4 như vậy (chỉnh 21/08/2026, khi sản phẩm thứ hai được bật thật):
    lớp lỗi phải diệt là **sai mà KHÔNG BÁO**, không phải "không có mặc định". Bản trước hoàn
    toàn chặn bước này, và hệ quả đo được là 77 script — gồm cả engine phân rã doanh thu — dừng
    lại đòi cờ ngay khi sản phẩm thứ hai bật lên, trong khi việc thường ngày vẫn là một sản
    phẩm. Nay: vẫn chạy, nhưng **nói ra** đang chạy cho sản phẩm nào và có mấy sản phẩm đang
    hoạt động; mã sản phẩm cũng đã nằm trong mọi đường dẫn kết quả. Ai cần cổng cứng thì bật
    `strict_product_scope`. Thao tác ĐẮT và KHÔNG ĐẢO NGƯỢC ĐƯỢC (đổi giá gói trên store) vẫn
    đòi mã tường minh ở chính chỗ đó — xem tools/play-mcp (`resolvePkgWrite`).

    Vì sao thân dời sang registry (22/08/2026): trước đây hàm này và `registry.project_code()`
    là HAI bộ chốt riêng, trả hai đáp án khác nhau trong cùng một lượt chạy — thư mục theo
    sản phẩm này, tên file và định danh app theo sản phẩm kia.
    """
    return _decide()["code"]


def _decide(strict: bool | None = None) -> dict:
    """Bản ghi quyết định chốt sản phẩm, đã đổi lỗi sang lớp lỗi của module này."""
    dec = resolve_product_code(strict=strict)
    problem = dec["problem"]
    if problem:
        kind, msg = problem
        raise (ProductAmbiguous if kind == "ambiguous" else ProductNotDeclared)(msg)
    announce_product_fallback(dec)
    return dec


def codes(spec: str | list | None = None) -> list:
    """Danh sách mã sản phẩm cần xử lý.

    spec: None → [focus()] · "all" → mọi mã đã khai · "active" → mã đang hoạt động ·
    "<MÃ>,<MÃ>" hoặc ["<MÃ>","<MÃ>"] → đúng các mã đó (validate từng mã).
    """
    if spec is None:
        return [focus()]
    if isinstance(spec, str):
        s = spec.strip()
        if s.lower() == "all":
            return project_codes()
        if s.lower() == "active":
            return project_codes(active_only=True)
        items = [x.strip().upper() for x in s.split(",") if x.strip()]
    else:
        items = [str(x).strip().upper() for x in spec if str(x).strip()]
    declared = _projects_cfg().get("projects") or {}
    # Kiểm cả HÌNH DẠNG lẫn ĐÃ KHAI — mã sai dạng ('../MA') lọt qua đây là lọt vào đường dẫn.
    bad = [c for c in items if product_code_shape(c) is None or c not in declared]
    if bad:
        raise ProductNotDeclared(
            f"Mã sản phẩm không dùng được (chưa khai trong {PROJECTS_REL}, hoặc sai hình "
            f"dạng — chỉ chữ và số, 2–8 ký tự, không ký tự đường dẫn): {', '.join(bad)}. "
            f"Mã hợp lệ: {', '.join(sorted(declared))}."
        )
    if not items:
        raise ProductError("Danh sách sản phẩm rỗng — nói rõ mã hoặc dùng 'active' / 'all'.")
    return items


# ------------------------------------------------------------- phân loại

def taxonomy(code: str | None = None) -> dict:
    """Giá trị phân loại của sản phẩm. Thiếu chiều BẮT BUỘC → báo lỗi rõ (không đoán)."""
    code = _norm_code(code) or focus()
    proj = project(code)
    tax = dict(proj.get("taxonomy") or {})
    dims = (_taxonomy_cfg().get("dimensions") or {})
    missing = []
    unknown = []
    for dim, spec in dims.items():
        val = str(tax.get(dim) or "").strip()
        if spec.get("required") and not val:
            missing.append(dim)
        if val and val not in (spec.get("values") or {}):
            unknown.append(f"{dim}={val}")
    for dim in tax:
        if dim not in dims and not dim.startswith("_"):
            unknown.append(f"chiều lạ '{dim}'")
    if missing or unknown:
        parts = []
        if missing:
            parts.append("thiếu chiều bắt buộc: " + ", ".join(missing))
        if unknown:
            parts.append("giá trị không hợp lệ: " + ", ".join(unknown))
        raise ProductError(
            f"Phân loại của sản phẩm '{code}' ({proj.get('name', '?')}) chưa đúng — " + " · ".join(parts) +
            f". Khai trong {PROJECTS_REL} theo các chiều đã định nghĩa ở {TAXONOMY_REL}."
        )
    return tax


def products_by(dimension: str, value: str, active_only: bool = False) -> list:
    """Mã các sản phẩm có `taxonomy[dimension] == value` — trục cắt của báo cáo danh mục."""
    dims = _taxonomy_cfg().get("dimensions") or {}
    if dimension not in dims:
        raise ProductError(
            f"Chiều phân loại '{dimension}' chưa khai trong {TAXONOMY_REL}. "
            f"Chiều hợp lệ: {', '.join(sorted(dims))}."
        )
    out = []
    for code in project_codes(active_only=active_only):
        tax = (project(code).get("taxonomy") or {})
        if str(tax.get(dimension) or "").strip() == str(value).strip():
            out.append(code)
    return out


# ------------------------------------------------------------- đường dẫn

def product_root(code: str | None = None) -> Path:
    # Kiểm mã TRƯỚC khi ghép: đây là chỗ mã biến thành đường dẫn, nên cũng là chỗ duy nhất
    # mã lạ có thể trỏ ra ngoài cây products/.
    return repo_root() / PRODUCTS_DIR / (_norm_code(code) or focus())


def portfolio_dir(kind: str = "", *parts, ensure: bool = False) -> Path:
    p = repo_root() / PORTFOLIO_DIR
    if kind:
        p = p / kind
    p = p.joinpath(*[str(x) for x in parts])
    if ensure:
        p.mkdir(parents=True, exist_ok=True)
    return p


def _area_dir(area_key: str, *parts, code: str | None = None, ensure: bool = False) -> Path:
    code = _norm_code(code)
    name = AREAS[area_key]
    if is_migrated(area_key):
        base = product_root(code) / name
    elif area_key == "product_info":
        base = repo_root() / "references" / name
    else:
        base = repo_root() / name
    p = base.joinpath(*[str(x) for x in parts])
    if ensure:
        p.mkdir(parents=True, exist_ok=True)
    return p


def _vertical_of(code: str | None = None) -> str:
    """Mã ngành của sản phẩm (chiều `language`) — dùng để chia dữ liệu dọc ngành.

    Chưa khai → BÁO LỖI. Không có giá trị mặc định: đoán ngành nghĩa là trộn dữ liệu đối thủ
    của hai ngành vào một thư mục, và bảng thị phần sẽ có app của ngành khác mà không ai biết.
    """
    code = _norm_code(code) or focus()
    lang = str((taxonomy(code) or {}).get("language") or "").strip()
    if not lang:
        raise ProductNotDeclared(
            f"Sản phẩm '{code}' chưa khai `taxonomy.language` trong {PROJECTS_REL} nên không biết "
            "dữ liệu dọc ngành của nó nằm ở nhánh nào. Khai chiều phân loại đó trước "
            f"(giá trị hợp lệ: {TAXONOMY_REL})."
        )
    return lang


def _family_scope_at(family: str, sub: str = "") -> tuple:
    """Trả (phạm vi, nhánh-con-khớp). Nhánh-con-khớp = tiền tố override đã trúng ("" nếu khai ở cấp họ).

    Cần biết CHỖ khai để chèn nhánh ngành đúng vị trí: ngay sau phần được khai là dọc ngành.
    """
    scopes = _scopes()
    fams = scopes.get("families") or {}
    spec = fams.get(family)
    if spec is None:
        default = scopes.get("default_scope")
        if not default:
            raise DataScopeError(
                f"Họ dữ liệu '{family}' chưa khai trong {SCOPES_REL} và cũng không có default_scope. "
                "Khai scope là product / vertical / global / portfolio."
            )
        return str(default), ""
    sub_norm = str(sub).replace("\\", "/").strip("/")
    for pat, sc in (spec.get("overrides") or {}).items():
        pat_norm = str(pat).replace("\\", "/").strip("/")
        if sub_norm == pat_norm or sub_norm.startswith(pat_norm + "/"):
            return str(sc), pat_norm
    return str(spec.get("scope") or scopes.get("default_scope") or "product"), ""


def _family_scope(family: str, sub: str = "") -> str:
    return _family_scope_at(family, sub)[0]



def assert_owner(path, code: str | None = None) -> Path:
    """Chặn ghi file mang mã sản phẩm KHÁC chủ thư mục. Trả lại chính `path` nếu hợp lệ.

    Vì sao cần (sự cố 14/09/2026): nhiều script chốt THƯ MỤC ra lúc nạp module bằng `focus()`
    rồi dựng TÊN FILE bằng mã sản phẩm lúc chạy. Hai lần giải "sản phẩm nào" độc lập nhau, nên
    một lệnh truyền `--product` khác sản phẩm đang focus sẽ ghi file mang tên sản phẩm A vào
    nhà sản phẩm B. Đo được: `meta_creative_snapshot_<MÃ>_*.csv` nằm trong 8 thư mục sản phẩm
    khác nhau, và file `<MÃ>_busMetrics_MeTotals_<năm>.csv` nằm trong 10 nhà.

    Cổng `scripts/product_data_scope_lint.py` bắt lỗi này SAU KHI đã ghi ra đĩa; hàm này chặn
    NGAY LÚC GHI, để script mới không đẻ thêm nợ.
    """
    import re as _re

    path = Path(path)
    owner = (_norm_code(code) or focus()).upper()
    declared = [str(c).upper() for c in (_projects_cfg().get("projects") or {})]
    stem = path.name.rsplit(".", 1)[0]
    tokens = {t.upper() for t in _re.split(r"[_\-. ]+", stem) if t}
    foreign = [c for c in declared if c in tokens and c != owner]
    if foreign:
        raise ProductError(
            f"Tên file mang mã sản phẩm {', '.join(foreign)} nhưng đang ghi cho sản phẩm {owner}: "
            f"{path}\n"
            "  Thư mục ra và tên file phải cùng một mã. Thường là do thư mục được chốt lúc nạp "
            "module bằng focus() còn tên file lấy mã lúc chạy — giải mã sản phẩm MỘT LẦN rồi "
            "dùng cho cả hai."
        )
    return path

def raw_dir(family: str = "", *parts, code: str | None = None, ensure: bool = False) -> Path:
    """Thư mục dữ liệu thô, ĐỊNH TUYẾN theo phạm vi khai trong config/data_scopes.json.

    family = thư mục cấp 1 dưới `Raw Data/` (vd "Business Metrics", "UA", "Market Metrics").
    Không truyền family → trả gốc `Raw Data` của sản phẩm (chỉ dùng khi thật cần quét cả cây).
    """
    code = _norm_code(code)
    if not family:
        return _area_dir("raw", code=code, ensure=ensure)
    sub = "/".join(str(x) for x in parts)
    scope, matched = _family_scope_at(family, sub)
    if scope == "product":
        return _area_dir("raw", family, *parts, code=code, ensure=ensure)
    if scope == "vertical":
        # Dữ liệu DỌC NGÀNH: ở gốc repo nhưng CHIA THEO NGÀNH. Không chia thì dữ liệu đối thủ
        # của ngành A và ngành B nằm chung một chỗ; bộ phân tích quét cả thư mục sẽ đưa app
        # ngành khác vào bảng thị phần mà không có cảnh báo nào (sai, không crash).
        # Nhánh ngành nằm NGAY SAU phần được khai là dọc ngành (cấp họ, hoặc nhánh con override).
        # Ngành lấy từ chiều `language` của sản phẩm — chưa khai thì báo lỗi, không đoán.
        head = [x for x in matched.split("/") if x]
        rest = [str(x) for x in parts][len(head):]
        p = repo_root() / AREAS["raw"] / family
        p = p.joinpath(*head, _vertical_of(code), *rest)
        if ensure:
            p.mkdir(parents=True, exist_ok=True)
        return p
    if scope == "global":
        p = repo_root() / AREAS["raw"] / family
        p = p.joinpath(*[str(x) for x in parts])
        if ensure:
            p.mkdir(parents=True, exist_ok=True)
        return p
    if scope == "portfolio":
        # Trước khi vùng Raw Data được dời, dữ liệu đa-sản-phẩm vẫn nằm ở chỗ cũ —
        # trả đường dẫn cũ để không đọc vào thư mục rỗng mà tưởng là "chưa có data".
        if not is_migrated("raw"):
            p = (repo_root() / AREAS["raw"] / family).joinpath(*[str(x) for x in parts])
            if ensure:
                p.mkdir(parents=True, exist_ok=True)
            return p
        return portfolio_dir(AREAS["raw"], family, *parts, ensure=ensure)
    raise DataScopeError(
        f"Phạm vi '{scope}' của họ dữ liệu '{family}' không hợp lệ trong {SCOPES_REL} "
        "— chỉ nhận product / vertical / global / portfolio."
    )


def reports_dir(dept: str = "", *parts, code: str | None = None, ensure: bool = False) -> Path:
    return _area_dir("reports", *( [dept] if dept else [] ), *parts, code=code, ensure=ensure)


def audited_dir(*parts, code: str | None = None, ensure: bool = False) -> Path:
    return _area_dir("audited", *parts, code=code, ensure=ensure)


def finalized_dir(*parts, code: str | None = None, ensure: bool = False) -> Path:
    return _area_dir("finalized", *parts, code=code, ensure=ensure)


def product_info_dir(*parts, code: str | None = None, ensure: bool = False) -> Path:
    return _area_dir("product_info", *parts, code=code, ensure=ensure)


def kb_dir(*parts, code: str | None = None, ensure: bool = False) -> Path:
    """Knowledge base của sản phẩm. Thư mục con dùng chung tự chuyển về gốc."""
    shared = set(_scopes().get("knowledge_base_shared") or [])
    if parts and str(parts[0]) in shared:
        p = repo_root() / AREAS["kb"]
        p = p.joinpath(*[str(x) for x in parts])
        if ensure:
            p.mkdir(parents=True, exist_ok=True)
        return p
    return _area_dir("kb", *parts, code=code, ensure=ensure)


def shared_kb_dir(*parts, ensure: bool = False) -> Path:
    p = (repo_root() / AREAS["kb"]).joinpath(*[str(x) for x in parts])
    if ensure:
        p.mkdir(parents=True, exist_ok=True)
    return p


def _global_output_dir(area_key: str, *parts, ensure: bool = False) -> Path:
    """Vùng KẾT QUẢ của họ dữ liệu scope=global — ở GỐC repo, không thuộc sản phẩm nào.

    Vì sao cần cửa riêng thay vì dùng audited_dir()/reports_dir(): hai cửa đó luôn trả về
    `products/<MÃ>/…`. Xu hướng thị trường đo XÃ HỘI của một thị trường — không có cột sản
    phẩm nào để đặt. Ép vào cây một sản phẩm là sai ngữ nghĩa VÀ buộc sản phẩm thứ hai đọc
    thư mục của sản phẩm thứ nhất (vi phạm luật KHÔNG MƯỢN). Portfolio/ cũng không đúng —
    nơi đó dành cho thứ có cột mã sản phẩm.

    Nhánh con phải được KHAI trong config/data_scopes.json → global_output_dirs; chưa khai
    thì báo lỗi, không đoán — để vùng gốc không lặng lẽ thành bãi chứa report vô chủ.
    """
    name = AREAS[area_key]
    sub = "/".join(str(x) for x in parts)
    declared = [str(x).replace("\\", "/").strip("/") for x in (_scopes().get("global_output_dirs") or [])]
    full = (name + ("/" + sub if sub else "")).replace("\\", "/")
    if not any(full == d or full.startswith(d + "/") for d in declared):
        raise DataScopeError(
            f"'{full}' chưa khai trong {SCOPES_REL} → global_output_dirs. Vùng gốc repo chỉ chứa "
            "kết quả KHÔNG thuộc sản phẩm nào; khai trước rồi mới ghi, để không có report vô chủ. "
            f"Đang khai: {', '.join(declared) or '(chưa có)'}."
        )
    p = (repo_root() / name).joinpath(*[str(x) for x in parts])
    if ensure:
        p.mkdir(parents=True, exist_ok=True)
    return p


def shared_audited_dir(*parts, ensure: bool = False) -> Path:
    """`Audited/<nhánh>/` ở gốc repo — kết quả phân tích của dữ liệu scope=global."""
    return _global_output_dir("audited", *parts, ensure=ensure)


def shared_reports_dir(*parts, ensure: bool = False) -> Path:
    """`Reports/<nhánh>/` ở gốc repo — báo cáo KHÔNG thuộc sản phẩm nào (xu hướng thị trường).

    Báo cáo ghi ở đây VẪN phải có trường `Sản phẩm` trong header, ghi rõ 'Không thuộc sản
    phẩm nào' — file bị copy ra khỏi thư mục là mất thông tin vị trí, và một báo cáo không
    nói nó thuộc về đâu là báo cáo vô chủ.
    """
    return _global_output_dir("reports", *parts, ensure=ensure)


def vertical_kb_dir(*parts, code: str | None = None, ensure: bool = False) -> Path:
    """Tri thức DỌC NGÀNH của sản phẩm — `knowledge-base/vertical/<ngành>/`.

    Ngành lấy từ chiều phân loại `language` của sản phẩm (config/projects.json → taxonomy).

    Vì sao có tầng này (kế hoạch đa sản phẩm, hạng mục 4): tri thức trong repo có ba loại,
    trước đây nằm lẫn một chỗ:
      * **riêng sản phẩm** — số liệu, hành động, định vị của chính app này;
      * **dọc ngành** — đối thủ, segment người học, nguồn nghiên cứu của cùng một ngành:
        hai app cùng ngành DÙNG CHUNG, và nếu để trong thư mục sản phẩm thì app thứ hai phải
        copy (rồi hai bản trôi khác nhau) hoặc đọc thư mục sản phẩm khác (vi phạm luật
        KHÔNG MƯỢN);
      * **phương pháp** — cách làm, bài học quy trình: dùng chung MỌI ngành → `methodology/`.

    Sản phẩm chưa khai `language` → BÁO LỖI, không đoán ngành.
    """
    code = _norm_code(code) or focus()
    lang = str((taxonomy(code) or {}).get("language") or "").strip()
    if not lang:
        raise ProductNotDeclared(
            f"Sản phẩm '{code}' chưa khai chiều phân loại `language` trong config/projects.json "
            "nên không biết nó thuộc ngành nào — không đoán được thư mục tri thức dọc ngành. "
            "Khai `taxonomy.language` (giá trị hợp lệ liệt kê ở config/taxonomy.json)."
        )
    return shared_kb_dir("vertical", lang, *parts, ensure=ensure)


def methodology_kb_dir(*parts, ensure: bool = False) -> Path:
    """Tri thức PHƯƠNG PHÁP — `knowledge-base/methodology/`, dùng chung mọi sản phẩm."""
    return shared_kb_dir("methodology", *parts, ensure=ensure)


def product_config(name: str, code: str | None = None) -> dict:
    """Đọc file THAM SỐ PHÂN TÍCH theo sản phẩm (phễu, aha, paywall, KPI, sổ link…).

    Hình thái file: ``{"_doc": …, "_default": {…}, "<MÃ>": {…}}``.
    Khối của mã được **merge nông** lên `_default` (khoá của mã thắng).

    Vì sao phải fail-loud khi thiếu khối của sản phẩm: đây là những định nghĩa RIÊNG của
    từng app — tên event GA4, ngưỡng aha, chuỗi bước paywall, sổ link đo lường. Cho sản
    phẩm mới lặng lẽ dùng khối của sản phẩm cũ thì nó tra event không tồn tại và **trả 0
    chứ không báo lỗi**: bảng phễu ra toàn số 0 trông như "user không đi tới bước đó".

    Ngoại lệ có chủ ý: file chỉ có `_default` (tham số thật sự dùng chung, ví dụ luật phân
    loại event chủ động/thụ động) → trả `_default` cho mọi sản phẩm.
    """
    path = repo_root() / "config" / name
    if not path.exists():
        raise ProductError(f"Không tìm thấy config/{name}.")
    try:
        raw = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise ProductError(f"Không đọc được config/{name}: {exc}") from exc

    code = _norm_code(code) or focus()
    base = dict(raw.get("_default") or {})
    if code in raw:
        merged = dict(base)
        merged.update(raw[code] or {})
        return merged
    if base:
        return base

    declared = [k for k in raw if not k.startswith("_")]
    raise ProductError(
        f"config/{name} chưa khai khối cho sản phẩm '{code}' (đang có: "
        f"{', '.join(sorted(declared)) or 'không có khối nào'}).\n"
        "Đây là tham số RIÊNG của từng sản phẩm (tên event, ngưỡng, chuỗi bước) — dùng "
        "khối của sản phẩm khác thì phân tích tra event không tồn tại và trả 0 chứ không "
        "báo lỗi. Khai khối cho sản phẩm này, hoặc khai `_default` nếu tham số thật sự dùng chung."
    )


def load_product_json(path, code: str | None = None) -> dict:
    """Đọc một file JSON tham số THEO ĐƯỜNG DẪN và giải khối theo sản phẩm.

    Dùng cho script vốn nhận `--config <đường dẫn>`: giữ nguyên giao diện dòng lệnh, chỉ
    đổi cách hiểu nội dung. File chưa bọc theo sản phẩm (không có `_default`, không có khối
    mã nào) → trả nguyên văn, để không phá script đang chạy.
    """
    p = Path(path)
    if not p.is_absolute():
        p = repo_root() / p
    try:
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise ProductError(f"Không đọc được {p}: {exc}") from exc
    if not isinstance(raw, dict):
        return raw

    declared = set((_projects_cfg().get("projects") or {}).keys())
    has_product_shape = ("_default" in raw) or any(k in declared for k in raw)
    if not has_product_shape:
        return raw
    return product_config(p.name, code)


def file_prefix(code: str | None = None) -> str:
    """Tiền tố mã sản phẩm cho tên file dữ liệu (thay mã dự án gõ cứng trong tên file)."""
    return f"{_norm_code(code) or focus()}_"


# ------------------------------------------------- file gộp paid ads (spine)

PAID_CHANNELS = ("asa", "fb", "gg", "tiktok")


def paid_spine_name(channel: str, code: str | None = None) -> str:
    """Tên file gộp paid ads CÓ mã sản phẩm.

    Vì sao phải có mã ở đây (kế hoạch đa sản phẩm, điểm ghi-đè-im-lặng số 3): bốn file
    `paid_ads_{asa,fb,gg,tiktok}_cleaned.csv` + `paid_ads_all_cleaned.csv` có tên CỐ ĐỊNH
    và do ba script khác nhau sở hữu. Kéo paid ads cho sản phẩm thứ hai là ghi thẳng lên
    file của sản phẩm thứ nhất — không lỗi, không cảnh báo, và repo đã có tiền lệ sự cố
    loại này (05/08/2026).
    """
    ch = str(channel).strip().lower()
    if ch not in PAID_CHANNELS and ch != "all":
        raise ProductError(
            f"Kênh paid ads '{channel}' không hợp lệ. Hợp lệ: {', '.join(PAID_CHANNELS)}, all."
        )
    return f"paid_ads_{_norm_code(code) or focus()}_{ch}_cleaned.csv"


def paid_spine_path(channel: str, code: str | None = None, ensure: bool = False) -> Path:
    """Đường dẫn GHI của file gộp paid ads (luôn dùng tên mới có mã sản phẩm)."""
    d = raw_dir("UA", "Paid Ads", "Cleaned", code=code, ensure=ensure)
    return d / paid_spine_name(channel, code)


def paid_spine_legacy_name(channel: str) -> str:
    """Tên CŨ (không mang mã sản phẩm) — chỉ dùng để ĐỌC trong kỳ chuyển tiếp.

    Tách riêng khỏi `paid_spine_legacy_path` cho bên nào đã tự có THƯ MỤC (ví dụ
    `campaign_sheet_fill.py` nhận `--raw-dir` từ người dùng) và chỉ cần cái TÊN.
    """
    return f"paid_ads_{str(channel).strip().lower()}_cleaned.csv"


def paid_spine_legacy_path(channel: str, code: str | None = None) -> Path:
    """Đường dẫn tên CŨ (không có mã sản phẩm) — chỉ dùng để ĐỌC trong kỳ chuyển tiếp."""
    return raw_dir("UA", "Paid Ads", "Cleaned", code=code) / paid_spine_legacy_name(channel)


def paid_spine_read_path(channel: str, code: str | None = None) -> Path:
    """Đường dẫn ĐỌC: tên mới nếu có, không thì lùi về tên cũ.

    Trả về đường dẫn tên MỚI khi cả hai đều không tồn tại — để thông điệp lỗi của script
    gọi nói đúng cái tên mà hệ thống mong đợi.
    """
    new = paid_spine_path(channel, code)
    if new.exists():
        return new
    old = paid_spine_legacy_path(channel, code)
    return old if old.exists() else new


# --------------------------------------------------------- tiện ích CLI

def add_product_args(parser) -> None:
    """Thêm --product/--products vào argparse, help sinh từ registry."""
    declared = sorted((_projects_cfg().get("projects") or {}))
    active = project_codes(active_only=True)
    parser.add_argument(
        "--product", "-P", default=None,
        help=f"Mã sản phẩm ({', '.join(declared)}). Bỏ trống = đang hoạt động: {', '.join(active) or 'chưa có'}",
    )
    parser.add_argument(
        "--products", default=None,
        help="Nhiều sản phẩm: danh sách mã cách nhau bằng dấu phẩy | 'active' | 'all'",
    )


class ProductContext:
    """Gói phạm vi của MỘT sản phẩm — dùng khi một tiến trình xử lý nhiều sản phẩm."""

    __slots__ = ("code",)

    def __init__(self, code: str):
        self.code = _validate(code, _projects_cfg().get("projects") or {})

    @property
    def name(self) -> str:
        return str(project(self.code).get("name") or self.code)

    @property
    def taxonomy(self) -> dict:
        return taxonomy(self.code)

    def field(self, name: str) -> str:
        return project_field(name, self.code)

    def prefix(self) -> str:
        return file_prefix(self.code)

    def raw_dir(self, family: str = "", *parts, ensure: bool = False) -> Path:
        return raw_dir(family, *parts, code=self.code, ensure=ensure)

    def reports_dir(self, dept: str = "", *parts, ensure: bool = False) -> Path:
        return reports_dir(dept, *parts, code=self.code, ensure=ensure)

    def audited_dir(self, *parts, ensure: bool = False) -> Path:
        return audited_dir(*parts, code=self.code, ensure=ensure)

    def finalized_dir(self, *parts, ensure: bool = False) -> Path:
        return finalized_dir(*parts, code=self.code, ensure=ensure)

    def kb_dir(self, *parts, ensure: bool = False) -> Path:
        return kb_dir(*parts, code=self.code, ensure=ensure)

    def product_info_dir(self, *parts, ensure: bool = False) -> Path:
        return product_info_dir(*parts, code=self.code, ensure=ensure)

    def __repr__(self) -> str:  # pragma: no cover
        return f"ProductContext({self.code})"


@lru_cache(maxsize=None)
def ctx(code: str | None = None) -> ProductContext:
    return ProductContext(_norm_code(code) or focus())


# --------------------------------------------------------------- selftest

def _paths_snapshot() -> dict:
    """Ảnh chụp đường dẫn (tương đối, dùng dấu /) để bản Node so chéo.

    Kèm NHÃN CHỐT SẢN PHẨM (`focus_source` / `focus_explicit` / `focus_ambiguous`): người
    đọc kết quả máy-đọc phải biết ngay sản phẩm này do người chạy chỉ định TƯỜNG MINH hay
    do hệ thống LÙI VỀ MẶC ĐỊNH. Trước đây tín hiệu đó chỉ nằm ở một dòng stderr — mà dòng
    đó tắt được bằng `PRODUCT_SCOPE_QUIET=1` và không bao giờ tới được nơi dùng kết quả.
    Nhãn nằm trong chính dữ liệu nên KHÔNG tắt được.
    """
    root = repo_root()

    def rel(p: Path) -> str:
        return Path(p).resolve().relative_to(root.resolve()).as_posix()

    dec = _decide()
    code = dec["code"]
    return {
        "focus": code,
        "focus_source": dec["source"],
        "focus_explicit": bool(dec["explicit"]),
        "focus_ambiguous": bool(dec["ambiguous"]),
        "focus_note": dec["note"] or "",
        "taxonomy": taxonomy(code),
        "migrated": {k: is_migrated(k) for k in AREAS},
        "paths": {
            "raw_bm": rel(raw_dir("Business Metrics")),
            "raw_market_metrics": rel(raw_dir("Market Metrics", "2026")),
            "raw_fx": rel(raw_dir("FX")),
            "raw_market_trends": rel(raw_dir("Market Trends")),
            "audited_global": rel(shared_audited_dir("market-trends")),
            "reports_global": rel(shared_reports_dir("Research")),
            "raw_asa_portfolio": rel(raw_dir("UA", "Paid Ads", "ASA Portfolio")),
            "raw_ua_aso": rel(raw_dir("UA", "ASO", "Play Console")),
            "reports_ua": rel(reports_dir("UA")),
            "audited": rel(audited_dir()),
            "finalized_aso": rel(finalized_dir("aso")),
            "kb_insights": rel(kb_dir("insights")),
            "kb_frameworks": rel(kb_dir("frameworks")),
            "kb_vertical": rel(vertical_kb_dir()),
            "kb_methodology": rel(methodology_kb_dir()),
            "product_info": rel(product_info_dir()),
            "portfolio_reports": rel(portfolio_dir("Reports")),
        },
        "prefix": file_prefix(code),
    }


def _selftest_cli() -> int:
    """Cổng tối thiểu mà AGENTS.md §13 bắt chạy — phải xanh được ở MỌI cấu hình repo.

    Trước 21/09/2026 `_selftest()` gọi thẳng `focus()`, nên từ lúc bật `strict_product_scope`
    với 15 sản phẩm đang hoạt động nó ném `ProductAmbiguous` ngay dòng đầu: cổng bắt buộc
    KHÔNG có cách nào xanh, ở bất kỳ cách gọi nào. Nay:
      · `--product <MÃ>` (hoặc `PROJECT_CODE`) → chạy đúng mã đó;
      · không chỉ định  → chạy LẦN LƯỢT mọi mã đang hoạt động. Đúng tinh thần AGENTS.md §7.3
        ("đụng nhiều sản phẩm phải chạy ít nhất hai mã"), và bắt được lớp lỗi mà một mã không
        bắt được: khai báo thiếu ở đúng một sản phẩm.
    """
    explicit = argv_product(sys.argv) or os.environ.get(
        (_projects_cfg().get("env_overrides") or {}).get("project") or "PROJECT_CODE")
    targets = [product_code_shape(explicit) or explicit] if explicit else project_codes(active_only=True)
    if not targets:
        print("[product] Không có sản phẩm nào đang hoạt động để tự kiểm.", file=sys.stderr)
        return 0

    env_key = (_projects_cfg().get("env_overrides") or {}).get("project") or "PROJECT_CODE"
    saved = os.environ.get(env_key)
    total = 0
    try:
        for code in targets:
            os.environ[env_key] = code
            _reset_caches()
            rc = _selftest(_tag=code)
            total += rc
    finally:
        if saved is None:
            os.environ.pop(env_key, None)
        else:
            os.environ[env_key] = saved
        _reset_caches()
    if len(targets) > 1:
        print(f"[product] selftest: {len(targets) - total}/{len(targets)} sản phẩm ĐẠT.")
    return 1 if total else 0


def _reset_caches() -> None:
    """Xoá mọi bộ nhớ đệm phụ thuộc mã sản phẩm — bắt buộc khi đổi mã giữa các vòng."""
    for fn in (_scopes, _taxonomy_cfg, ctx):
        try:
            fn.cache_clear()
        except Exception:
            pass
    try:
        _reg._load.cache_clear()
    except Exception:
        pass


def _selftest(_tag: str = "") -> int:
    fails = []
    root = repo_root()

    def check(label, got, want):
        if got != want:
            fails.append(f"{label}: {got}  (chờ: {want})")

    code = focus()
    snap = _paths_snapshot()

    # 1. Định tuyến theo phạm vi
    vert = taxonomy(code).get("language")
    check("Market Metrics ở gốc, CHIA theo ngành (vertical)", snap["paths"]["raw_market_metrics"],
          f"Raw Data/Market Metrics/{vert}/2026")
    check("FX phải ở gốc (global)", snap["paths"]["raw_fx"], "Raw Data/FX")
    check("ASA Portfolio (scope=portfolio)", snap["paths"]["raw_asa_portfolio"],
          "Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio" if is_migrated("raw")
          else "Raw Data/UA/Paid Ads/ASA Portfolio")
    check("frameworks phải ở gốc (dùng chung)", snap["paths"]["kb_frameworks"], "knowledge-base/frameworks")
    check("tri thức dọc ngành theo chiều ngôn ngữ", snap["paths"]["kb_vertical"],
          f"knowledge-base/vertical/{taxonomy(code).get('language')}")
    check("phương pháp dùng chung mọi ngành", snap["paths"]["kb_methodology"], "knowledge-base/methodology")

    # 2. Vùng chưa dời thì trả đường dẫn cũ — điều kiện để 'dừng giữa đường vẫn chạy'
    if not is_migrated("raw"):
        check("Raw Data chưa dời", snap["paths"]["raw_bm"], "Raw Data/Business Metrics")
    else:
        check("Raw Data đã dời", snap["paths"]["raw_bm"], f"products/{code}/Raw Data/Business Metrics")
    if not is_migrated("reports"):
        check("Reports chưa dời", snap["paths"]["reports_ua"], "Reports/UA")
    else:
        check("Reports đã dời", snap["paths"]["reports_ua"], f"products/{code}/Reports/UA")
    if not is_migrated("product_info"):
        check("product-info chưa dời", snap["paths"]["product_info"], "references/product-info")

    # 3. Phân loại: mọi sản phẩm ACTIVE phải khai đủ chiều bắt buộc
    for c in project_codes(active_only=True):
        try:
            taxonomy(c)
        except ProductError as exc:
            fails.append(f"phân loại sản phẩm {c}: {exc}")

    # 4. Trục cắt danh mục hoạt động
    try:
        tax = taxonomy(code)
        same = products_by("language", tax["language"])
        if code not in same:
            fails.append(f"products_by('language', '{tax['language']}') không chứa {code}")
    except ProductError as exc:
        fails.append(f"products_by: {exc}")

    # 5. Fail-loud: mã lạ, chiều lạ, họ dữ liệu lạ
    for label, fn, err in (
        ("mã sản phẩm lạ", lambda: codes("ZZ"), ProductNotDeclared),
        ("chiều phân loại lạ", lambda: products_by("khong_ton_tai", "x"), ProductError),
    ):
        try:
            fn()
            fails.append(f"{label}: phải báo lỗi mà lại chạy êm")
        except err:
            pass
        except Exception as exc:
            fails.append(f"{label}: sai loại lỗi ({type(exc).__name__}: {exc})")

    # 6. Bộ giải KHÔNG được tự tạo thư mục khi chỉ đọc
    probe = raw_dir("Business Metrics", "__probe_khong_duoc_tao__")
    if probe.exists():
        fails.append(f"đường dẫn thử đã tồn tại trên đĩa: {probe}")

    # 7. Diễn tập bố cục ĐÃ DỜI (không đụng đĩa): đường dẫn phải chuyển gốc đúng,
    #    và các vùng dùng chung phải ĐỨNG YÊN. Đây là bài kiểm cho trạng thái sau di trú.
    real = _scopes()
    sim = json.loads(json.dumps(real))
    sim["migrated"] = {k: True for k in sim.get("migrated", {})}
    _scopes.cache_clear()
    _orig = globals()["_scopes"]
    globals()["_scopes"] = lambda: sim
    try:
        expect = {
            "raw_bm": f"products/{code}/Raw Data/Business Metrics",
            "raw_market_metrics": f"Raw Data/Market Metrics/{taxonomy(code).get('language')}/2026",
            "raw_fx": "Raw Data/FX",
            "raw_market_trends": "Raw Data/Market Trends",
            "audited_global": "Audited/market-trends",
            "reports_global": "Reports/Research",
            "reports_ua": f"products/{code}/Reports/UA",
            "kb_insights": f"products/{code}/knowledge-base/insights",
            "kb_frameworks": "knowledge-base/frameworks",
            "product_info": f"products/{code}/product-info",
            "raw_asa_portfolio": "Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio",
        }
        got = _paths_snapshot()["paths"]
        for k, want in expect.items():
            check(f"[diễn tập đã-dời] {k}", got[k], want)
    finally:
        globals()["_scopes"] = _orig
        _scopes.cache_clear()

    # 8. So chéo với bản Node — hai bộ giải, một nguồn dữ liệu; trôi nhau là lỗi nặng
    #    (script .mjs đẩy ASO lên store thật, đọc sai thư mục = đẩy ảnh sai app).
    node_snap = None
    node_unpinned = None
    _node_err = None
    try:
        import shutil
        import subprocess
        if shutil.which("node"):
            mjs = str(root / "scripts" / "lib" / "product.mjs")

            def _node_json(args, env_extra=None, drop_env=()):
                env = dict(os.environ)
                for k in drop_env:
                    env.pop(k, None)
                env.update(env_extra or {})
                # encoding phải khai rõ: mặc định của Windows là cp1252, không đọc nổi tiếng
                # Việt trong kết quả của bản Node và làm cả phép so chéo im lặng bỏ qua.
                out = subprocess.run(["node", mjs, "--json", *args], capture_output=True,
                                     text=True, encoding="utf-8", errors="replace",
                                     timeout=60, cwd=str(root), env=env)
                if out.returncode != 0 or not out.stdout.strip():
                    return None
                return json.loads(out.stdout.strip())

            # (1) So chéo có CHỐT MÃ: truyền đúng mã Python vừa chốt, để phép so không phụ
            #     thuộc việc tiến trình Python được chốt bằng cách nào.
            node_snap = _node_json(["--product", code])
            # (2) KHÔNG chốt gì cả (bỏ luôn biến môi trường): lối ra máy-đọc vẫn phải NÓI RA
            #     rằng đây là mặc định, không phải lựa chọn của người chạy.
            node_unpinned = _node_json([], drop_env=("PROJECT_CODE",))
    except Exception as exc:  # pragma: no cover
        _node_err = exc
        print(f"[product] LƯU Ý: không so chéo được với bản Node ({exc})")
    if node_snap:
        for k, want in snap["paths"].items():
            got = (node_snap.get("paths") or {}).get(k)
            if got != want:
                fails.append(f"[so chéo Node] {k}: node={got} · python={want}")
        for key in ("focus", "taxonomy", "prefix"):
            if node_snap.get(key) != snap[key]:
                fails.append(f"[so chéo Node] {key}: node={node_snap.get(key)} · python={snap[key]}")
        if node_snap.get("focus_source") != "cli" or node_snap.get("focus_explicit") is not True:
            fails.append("[so chéo Node] chốt bằng cờ --product mà nhãn không ghi 'cli/tường minh': "
                         f"{node_snap.get('focus_source')} / {node_snap.get('focus_explicit')}")
        print(f"[product] so chéo bản Node: {len(snap['paths'])} đường dẫn khớp")
    elif _node_err is None:
        print("[product] LƯU Ý: bỏ qua so chéo bản Node (không gọi được node)")
    if node_unpinned is not None:
        for key in ("focus_source", "focus_explicit", "focus_note"):
            if key not in node_unpinned:
                fails.append(f"[Node --json] thiếu nhãn '{key}' — kết quả máy-đọc phải tự nói "
                             "sản phẩm được chốt tường minh hay lùi về mặc định")
        if node_unpinned.get("focus_explicit") is not False:
            fails.append("[Node --json] không ai chốt mà nhãn vẫn ghi 'tường minh': "
                         f"{node_unpinned.get('focus_source')}")

    print(f"[product] sản phẩm đang focus: {code} ({ctx(code).name}) · phân loại: {snap['taxonomy']}")
    for k, v in snap["paths"].items():
        print(f"[product]   {k:22s} → {v}")
    if fails:
        for f in fails:
            print(f"[product] FAIL: {f}", file=sys.stderr)
        return 1
    # Nhiều sản phẩm cùng hoạt động: mặc định LÙI về focus_project (kèm thông báo stderr);
    # bật strict_product_scope thì BÁO LỖI. Mô phỏng trong tiến trình, không sửa file thật.
    import registry as _reg
    _cfg = json.loads((repo_root() / PROJECTS_REL).read_text(encoding="utf-8-sig"))
    _spare = next((c for c, p in _cfg["projects"].items() if not p.get("active")), None)
    if _spare:
        _sim = json.loads(json.dumps(_cfg))
        _sim["projects"][_spare]["active"] = True
        _orig_load = _reg._load
        _orig_cfg = globals()["_projects_cfg"]
        _reg._load.cache_clear()
        _reg._load = lambda name: _sim if name == "projects.json" else _orig_load(name)
        globals()["_projects_cfg"] = lambda: _sim
        _saved_noticed = _reg._NOTICED
        # Nhánh này kiểm hành vi khi KHÔNG AI CHỈ ĐỊNH sản phẩm → phải gỡ mọi tín hiệu chỉ
        # định trước đã. Thiếu bước gỡ thì chạy với `--product`/`PROJECT_CODE` (đúng cách
        # AGENTS.md §13 bảo chạy) sẽ đo nhầm: env thắng, hàm không lùi về mặc định và cũng
        # không báo lỗi, rồi phép kiểm kết luận "cổng hỏng" trong khi cổng đúng.
        _saved_argv_fb = list(sys.argv)
        _env_key_fb = (_cfg.get("env_overrides") or {}).get("project") or "PROJECT_CODE"
        _saved_env_fb = os.environ.get(_env_key_fb)
        try:
            _reg._NOTICED = True  # đang tự kiểm thì không in dòng thông báo
            sys.argv = [sys.argv[0]]
            os.environ.pop(_env_key_fb, None)
            # Ép TẮT chế độ nghiêm ngặt cho hai phép dưới: chúng kiểm nhánh "lùi về mặc định",
            # nhánh đó chỉ tồn tại khi strict TẮT. Đọc giá trị thật của repo thì từ ngày bật
            # strict (hiện đang bật) hai phép này không bao giờ chạy tới — đúng kiểu phép kiểm
            # chết âm thầm. Phép kiểm phải tự dựng cả hai trạng thái rồi so, không phụ thuộc
            # repo đang cấu hình thế nào.
            _sim["strict_product_scope"] = False
            check("nhiều sản phẩm hoạt động → lùi về focus_project, KHÔNG chặn",
                  focus(), _sim["focus_project"])
            check("lùi về mặc định thì bộ chốt định danh app đi CÙNG một đáp án",
                  _reg.project_code(), _sim["focus_project"])
            _sim["strict_product_scope"] = True
            try:
                focus()
                check("bật strict_product_scope → phải BÁO LỖI", "không lỗi", "lỗi")
            except ProductAmbiguous:
                check("bật strict_product_scope → phải BÁO LỖI", "lỗi", "lỗi")
        finally:
            _reg._NOTICED = _saved_noticed
            _reg._load = _orig_load
            globals()["_projects_cfg"] = _orig_cfg
            _reg._load.cache_clear()
            sys.argv = _saved_argv_fb
            if _saved_env_fb is None:
                os.environ.pop(_env_key_fb, None)
            else:
                os.environ[_env_key_fb] = _saved_env_fb

    # 9. MỘT bộ chốt cho cả đường dẫn LẪN định danh app: ba cách chốt (cờ dòng lệnh · biến
    #    môi trường · cả hai) phải cho CÙNG thư mục, CÙNG định danh app, CÙNG token tên file.
    #    Đây là bài kiểm cho lớp lỗi "hai bộ chốt đánh nhau" — thư mục theo sản phẩm này mà
    #    tên file và app id theo sản phẩm kia, không crash, chỉ sai.
    _probe = next((c for c in project_codes(active_only=True) if c != code), None)
    if _probe:
        _saved_argv, _saved_env = list(sys.argv), os.environ.get("PROJECT_CODE")
        _saved_noticed = _reg._NOTICED
        _field = "asc_app_id" if project(_probe).get("asc_app_id") else None
        try:
            _reg._NOTICED = True
            _ways = {
                "chỉ cờ --product": (["x", "--product", _probe], None),
                "chỉ PROJECT_CODE": (["x"], _probe),
                "cả hai": (["x", "--product", _probe], _probe),
            }
            _seen = {}
            for _label, (_argv, _env) in _ways.items():
                sys.argv[:] = _argv
                if _env:
                    os.environ["PROJECT_CODE"] = _env
                else:
                    os.environ.pop("PROJECT_CODE", None)
                _reg._load.cache_clear()
                ctx.cache_clear()
                _seen[_label] = (
                    focus(),
                    _reg.project_code(),
                    file_prefix(),
                    raw_dir("Business Metrics").as_posix(),
                    project_field(_field) if _field else "",
                )
            _dir_ok = (lambda p: f"/{_probe}/" in p + "/") if is_migrated("raw") else (lambda p: True)
            for _label, _got in _seen.items():
                check(f"[{_label}] thư mục / định danh app / token tên file cùng một sản phẩm",
                      _got[0] == _got[1] == _probe and _got[2] == f"{_probe}_"
                      and _dir_ok(_got[3])
                      and (not _field or _got[4] == project(_probe)[_field]),
                      True)
            check("ba cách chốt cho cùng một kết quả", len(set(_seen.values())), 1)
        finally:
            sys.argv[:] = _saved_argv
            if _saved_env is None:
                os.environ.pop("PROJECT_CODE", None)
            else:
                os.environ["PROJECT_CODE"] = _saved_env
            _reg._NOTICED = _saved_noticed
            _reg._load.cache_clear()
            ctx.cache_clear()

    # 10. Tầng THƯ VIỆN cũng phải chặn mã sai — không chỉ tầng dòng lệnh. `raw_dir(code=...)`
    #     nhận mã thẳng từ code gọi, và mã có ký tự đường dẫn sẽ thoát khỏi cả cây products/
    #     lẫn gốc repo mà không có lỗi nào.
    for _bad in ("ZZZZZ", "../" + code, f"{code} {code}", "", "..", "a/b"):
        for _label, _fn in (
            ("raw_dir", lambda b=_bad: raw_dir("Business Metrics", code=b)),
            ("reports_dir", lambda b=_bad: reports_dir("UA", code=b)),
            ("file_prefix", lambda b=_bad: file_prefix(b)),
            ("ctx", lambda b=_bad: ctx(b)),
            ("paid_spine_path", lambda b=_bad: paid_spine_path("gg", b)),
        ):
            try:
                _out = _fn()
                fails.append(f"[tầng thư viện] {_label}(code={_bad!r}) phải BÁO LỖI, lại trả {_out}")
            except ProductNotDeclared:
                pass
            except Exception as exc:
                fails.append(f"[tầng thư viện] {_label}(code={_bad!r}): sai loại lỗi "
                             f"({type(exc).__name__}: {exc})")

    tag = f"[{_tag}] " if _tag else ""
    if fails:
        for f in fails:
            print(f"[product] {tag}FAIL: {f}", file=sys.stderr)
        return 1
    print(f"[product] {tag}chốt sản phẩm: {snap['focus']} · nguồn={snap['focus_source']} · "
          f"tường minh={'có' if snap['focus_explicit'] else 'KHÔNG (lùi về mặc định)'}")
    print(f"[product] {tag}selftest OK (gốc repo: {root.name})")
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    if "--json" in sys.argv:
        print(json.dumps(_paths_snapshot(), ensure_ascii=False, sort_keys=True))
        raise SystemExit(0)
    if "--show" in sys.argv:
        _snap = _paths_snapshot()
        # In nhãn chốt trước bảng đường dẫn: người đọc phải biết ngay đây là sản phẩm được
        # chỉ định hay chỉ là mặc định của repo.
        print(f"{'sản phẩm':22s} {_snap['focus']}  (nguồn: {_snap['focus_source']}"
              f"{'' if _snap['focus_explicit'] else ' — KHÔNG ai chỉ định, đang lùi về mặc định'})")
        for k, v in _snap["paths"].items():
            print(f"{k:22s} {v}")
        raise SystemExit(0)
    raise SystemExit(_selftest_cli())
