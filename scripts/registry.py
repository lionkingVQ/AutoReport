#!/usr/bin/env python3
"""Bộ đọc registry dùng chung — thị trường & dự án.

Vì sao có module này (docs/plan-product-agnostic-migration.md, P4-1):
trước đây 19 nơi trong repo tự khai danh sách thị trường (3 thứ tự khác nhau, 2 cách gộp
khác nhau) và ~14 nơi tự khai app id / package / mã dự án. Sửa 1 chỗ quên chỗ kia là
chuyện thường; tệ hơn, gộp nhầm `Total` vào danh sách thị trường thì số nhân đôi mà
không crash.

Thứ tự tìm giá trị: **biến môi trường → registry → BÁO LỖI RÕ RÀNG.**
Không có tầng thứ tư là giá trị mặc định của sản phẩm hiện tại.

Dùng:
    from registry import markets, market_codes, asc_name_map, project, project_code

    market_codes()                  # chỉ thị trường THẬT (tier=core, active)
    market_codes(view="bm_period")  # thêm nhóm gộp Other/Total
    market_codes(include_buckets=True)
    platform_codes()                # ĐỌC dữ liệu: iOS/Adr/Web + rổ chưa phân loại
    platform_codes(view="display")  # TRÌNH BÀY: chỉ nền tảng thật
    asc_name_map()                  # {tên cột CSV App Store Connect: mã thị trường}
    project()["asc_app_id"]         # đọc registry, ghi đè được bằng env ASC_APP_ID
    project_code()                  # mã dự án đang chạy (cờ --product > env PROJECT_CODE > …)

CLI (tự kiểm tra nhanh):
    python scripts/registry.py
"""
from __future__ import annotations

import json
import os
import re
import sys
from functools import lru_cache
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent


class RegistryError(RuntimeError):
    """Thiếu registry hoặc thiếu trường bắt buộc — báo rõ thay vì fallback im lặng."""


@lru_cache(maxsize=None)
def _load(name: str) -> dict:
    path = repo_root() / "config" / name
    if not path.exists():
        raise RegistryError(
            f"Không tìm thấy {path.relative_to(repo_root()).as_posix()}. "
            "File registry PHẢI được commit — xem docs/plan-product-agnostic-migration.md §P4."
        )
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise RegistryError(f"Không đọc được {path}: {exc}") from exc


# ---------------------------------------------------------------- thị trường

def markets(view: str | None = None, include_buckets: bool = False,
            include_inactive: bool = False) -> list:
    """Trả danh sách bản ghi thị trường (dict).

    Mặc định: CHỈ tier=core & active — tức thị trường THẬT, không có Other/Total.
    """
    cfg = _load("markets.json")
    by_code = {m["code"]: m for m in cfg["markets"]}
    if view:
        v = (cfg.get("views") or {}).get(view)
        if not v:
            raise RegistryError(
                f"View thị trường '{view}' chưa khai trong config/markets.json. "
                f"Các view có sẵn: {', '.join(k for k in (cfg.get('views') or {}) if not k.startswith('_'))}"
            )
        # Mã có trong view mà KHÔNG có trong `markets[]` phải báo lỗi, không được lặng lẽ bỏ:
        # bỏ im lặng thì thêm mã vào view rồi quên khai bản ghi thị trường sẽ ra một lượt chạy
        # THIẾU HẲN thị trường đó mà không có dấu hiệu nào — người chạy tưởng thị trường đó
        # không có dữ liệu, trong khi thật ra nó chưa bao giờ được gọi.
        missing = [c for c in v["codes"] if c not in by_code]
        if missing:
            raise RegistryError(
                f"View thị trường '{view}' trỏ tới mã chưa khai trong `markets[]` của "
                f"config/markets.json: {', '.join(missing)}. Khai bản ghi thị trường (code, "
                f"locale, name_en, aliases) rồi chạy lại — KHÔNG bỏ qua, vì bỏ qua nghĩa là "
                f"lượt chạy thiếu hẳn thị trường đó mà không báo gì.")
        return [by_code[c] for c in v["codes"]]
    out = []
    for code in cfg.get("default_order", []):
        m = by_code.get(code)
        if m:
            out.append(m)
    for m in cfg["markets"]:
        if m["code"] in {x["code"] for x in out}:
            continue
        if m.get("tier") == "bucket" and not include_buckets:
            continue
        if m.get("tier") == "core" and (m.get("active") or include_inactive):
            out.append(m)
        elif m.get("tier") == "bucket" and include_buckets:
            out.append(m)
        elif include_inactive:
            out.append(m)
    return out


def market_codes(view: str | None = None, include_buckets: bool = False,
                 include_inactive: bool = False) -> list:
    return [m["code"] for m in markets(view, include_buckets, include_inactive)]


def market(code: str) -> dict:
    for m in _load("markets.json")["markets"]:
        if m["code"].upper() == code.upper():
            return m
    raise RegistryError(f"Mã thị trường '{code}' chưa khai trong config/markets.json")


def asc_name_map() -> dict:
    """Tên cột trong CSV App Store Connect (tiếng Pháp) → mã thị trường."""
    return {m["asc_csv_name"]: m["code"] for m in _load("markets.json")["markets"] if m.get("asc_csv_name")}


def locale_map() -> dict:
    return {m["code"]: m["locale"] for m in _load("markets.json")["markets"] if m.get("locale")}


def normalize_market(name: str) -> str | None:
    """Nhận tên ở bất kỳ dạng nào (mã / tên Anh / tên Pháp / alias) → mã chuẩn."""
    if not name:
        return None
    s = str(name).strip()
    for m in _load("markets.json")["markets"]:
        if s.upper() == m["code"].upper():
            return m["code"]
        for alias in [m.get("name_en"), m.get("name_vi"), m.get("asc_csv_name"), m.get("powerbi_name")] + (m.get("aliases") or []):
            if alias and s.lower() == str(alias).lower():
                return m["code"]
    return None


# ------------------------------------------------------------------ nền tảng
#
# Vì sao danh sách nền tảng nằm ở đây (sửa 26/08/2026): trước đó BỐN reader tự khai danh
# sách riêng và không cái nào giống cái nào —
#   extract_bm_period.py      ["iOS", "Adr", "Web"]
#   cost_effectiveness_panel  ["iOS", "Adr", "Web"]
#   campaign_sheet_fill.py    regex (Adr|iOS|IOS|Web)
#   anomaly_scan.py           ["iOS", "Adr"]          ← thiếu hẳn Web
# trong khi bộ kéo Power BI còn ghi ra một rổ thứ tư, "NA", cho dòng nguồn KHÔNG gắn nền
# tảng. Đo ngày 26/08/2026: 1.849.610 VND nằm trong 4 file `_NA_` mà không lệnh phân tích
# nào cộng vào; riêng lát TS Q3/2026 reader thấy 2.112.839 trong khi đĩa có 2.412.839 —
# thiếu 14,2% doanh thu của cả một sản phẩm, đi thẳng lên bảng danh mục.
#
# HAI VIEW vì hai NGHĨA khác nhau — gộp làm một là tái tạo đúng lỗi vừa gỡ:
#   * "read"    — ĐỌC DỮ LIỆU. Phải quét hết mọi rổ có trên đĩa, kể cả rổ chưa phân loại;
#                 bỏ sót một rổ = tiền biến mất mà không ai thấy.
#   * "display" — TRÌNH BÀY. Cột/nhãn cho người đọc. KHÔNG dựng cột cho rổ chưa phân loại:
#                 "NA" không phải một nền tảng, dựng cột cho nó là bịa ra nền tảng thứ tư.
# Mặc định là "read": quên tham số thì lỗi ra ở dạng THÊM một cột lạ (nhìn thấy ngay),
# chứ không phải THIẾU tiền (không ai thấy).

PLATFORM_UNASSIGNED = "NA"   # rổ Power BI phát ra khi dòng không gắn nền tảng

# Thứ tự trình bày — KHÔNG đổi: đổi là lệch cột mọi báo cáo so kỳ.
_PLATFORM_DISPLAY = ["iOS", "Adr", "Web"]

# Tên nền tảng như NGUỒN phát ra → mã dùng trong tên file. Puller đọc bảng này; reader đọc
# `platform_codes()`. Hai bên cùng một gốc nên không thể trôi khỏi nhau (bộ tự kiểm ở
# `_selftest_body` chốt điều đó).
_PLATFORM_SOURCE = {"Android": "Adr", "iOS": "iOS", "Web": "Web"}

_PLATFORM_VIEWS = {
    "read": _PLATFORM_DISPLAY + [PLATFORM_UNASSIGNED],
    "display": list(_PLATFORM_DISPLAY),
}


def platform_codes(view: str = "read") -> list:
    """Danh sách mã nền tảng theo VIEW (mặc định "read" — xem khối chú thích ở trên)."""
    codes = _PLATFORM_VIEWS.get(view)
    if codes is None:
        raise RegistryError(
            f"View nền tảng '{view}' không có. Chỉ hai view, và chọn nhầm là ra số sai chứ "
            f"không crash: 'read' (đọc dữ liệu — quét cả rổ chưa phân loại "
            f"'{PLATFORM_UNASSIGNED}') · 'display' (trình bày — chỉ nền tảng thật)."
        )
    return list(codes)


def platform_source_map() -> dict:
    """{tên nền tảng như nguồn phát ra: mã dùng trong tên file}."""
    return dict(_PLATFORM_SOURCE)


# --------------------------------------------- CHỐT SẢN PHẨM (nguồn duy nhất)
#
# Vì sao khối này nằm ở registry chứ không ở product.py (sửa 22/08/2026):
# trước đây repo có HAI bộ chốt sản phẩm chạy song song và trả HAI đáp án khác nhau trong
# cùng một lượt chạy — `product.focus()` (đọc cờ --product) quyết định THƯ MỤC, còn
# `registry.project_code()` (chỉ đọc biến môi trường) quyết định ĐỊNH DANH APP và TOKEN
# TÊN FILE. Chạy `--product MK` thì file rơi vào products/MK/ nhưng đi tìm tên file
# '...MA...' và gọi API của app MA. Không crash, chỉ sai. Ít nhất 16 script nhập cả hai;
# `clean_paid_ads.py` dùng hai bộ ở hai dòng liền nhau.
# `product.py` đã nhập `registry`, nên đặt phần chốt mã ở ĐÁY chuỗi phụ thuộc là chỗ duy
# nhất cả hai cùng với tới được mà không tạo vòng nhập.

# Mã sản phẩm được ghép THẲNG vào đường dẫn (`products/<MÃ>/…`) và vào tên file, nên phải
# kiểm HÌNH DẠNG chứ không chỉ kiểm "đã khai chưa": một mã chứa `/` hay `..` đưa đường dẫn
# ra ngoài cây products/ — ra ngoài cả gốc repo — mà không có lỗi nào.
# Mã ĐƯỢC PHÉP mở đầu bằng chữ số (nới 10/09/2026 cho một sản phẩm có tên bắt đầu bằng số —
# xem `_note_code` của sản phẩm đó trong config/projects.json) nhưng PHẢI có ít nhất một chữ
# cái: mã toàn số nằm giữa hai gạch dưới sẽ lẫn với trường năm/tháng trong khuôn tên file
# (`..._2026-08_...`) và không bộ tách nào phân biệt được nữa.
_PRODUCT_CODE_SHAPE = re.compile(r"^(?=[A-Z0-9]*[A-Z])[A-Z0-9]{2,8}$")

# Nguồn tín hiệu chốt sản phẩm, theo thứ tự ưu tiên.
PRODUCT_SOURCES = ("cli", "env", "sole-active", "fallback")


def product_code_shape(code) -> str | None:
    """Chuẩn hoá mã về CHỮ HOA và kiểm hình dạng. Sai dạng (rỗng, có ký tự đường dẫn,
    có khoảng trắng, quá dài) → trả None để người gọi báo lỗi bằng thông điệp của mình."""
    try:
        s = str(code).strip().upper()
    except Exception:
        return None
    return s if _PRODUCT_CODE_SHAPE.match(s) else None


def argv_product(argv: list | None = None) -> str | None:
    """Đọc cờ `--product/-P/--product=` ngay trên dòng lệnh.

    Khoan dung có chủ ý: gặp gì lạ thì trả None chứ không ném lỗi — hàm này chạy lúc import
    của nhiều script, làm nó ném lỗi là làm chết cả những lệnh không liên quan.
    """
    try:
        items = list(sys.argv[1:] if argv is None else argv)
    except Exception:
        return None
    for i, a in enumerate(items):
        try:
            a = str(a)
            if a in ("--product", "-P") and i + 1 < len(items):
                return str(items[i + 1]).strip().upper() or None
            if a.startswith("--product="):
                return a.split("=", 1)[1].strip().upper() or None
        except Exception:
            return None
    return None


def resolve_product_code(strict: bool | None = None) -> dict:
    """BẢN GHI QUYẾT ĐỊNH chốt sản phẩm — dùng chung cho đường dẫn LẪN định danh app.

    Thứ tự: cờ `--product` → biến môi trường (`env_overrides.project`, mặc định
    `PROJECT_CODE`) → đúng MỘT sản phẩm đang hoạt động → lùi về `focus_project`.

    KHÔNG ném lỗi: trả `problem` để người gọi chọn lớp lỗi của mình (registry dùng
    `RegistryError`, product.py dùng `ProductNotDeclared`/`ProductAmbiguous`). Nhờ vậy hai
    tầng dùng chung một logic mà vẫn giữ nguyên loại lỗi cũ cho code đang bắt.

    Trả: code · source (một trong PRODUCT_SOURCES) · explicit (do người chạy chỉ định rõ)
    · ambiguous (nhiều sản phẩm hoạt động mà không ai chỉ định) · active · note · problem
    (None hoặc cặp (loại, thông điệp); loại = 'not_declared' | 'ambiguous').
    """
    cfg = _load("projects.json")
    declared = cfg.get("projects") or {}
    env_name = (cfg.get("env_overrides") or {}).get("project") or "PROJECT_CODE"
    active = [c for c, p in declared.items() if p.get("active")]
    if strict is None:
        strict = bool(cfg.get("strict_product_scope"))
    valid = ", ".join(sorted(declared)) or "(chưa khai sản phẩm nào)"

    def bad(raw, source):
        return {
            "code": None, "source": source, "explicit": True, "ambiguous": False,
            "active": active, "note": "",
            "problem": ("not_declared",
                        f"Mã sản phẩm '{raw}' không dùng được — chưa khai trong "
                        f"config/projects.json, hoặc sai hình dạng (mã chỉ gồm chữ và số, "
                        f"2–8 ký tự; không được chứa ký tự đường dẫn hay khoảng trắng vì mã "
                        f"được ghép thẳng vào `products/<MÃ>/…`). Mã hợp lệ: {valid}."),
        }

    def ok(code, source, explicit, ambiguous=False, note=""):
        return {"code": code, "source": source, "explicit": explicit,
                "ambiguous": ambiguous, "active": active, "note": note, "problem": None}

    raw, source = argv_product(), "cli"
    if not raw:
        raw, source = (os.environ.get(env_name) or "").strip().upper() or None, "env"
    if raw:
        code = product_code_shape(raw)
        if code is None or code not in declared:
            return bad(raw, source)
        return ok(code, source, True)

    if len(active) == 1:
        code = product_code_shape(active[0])
        if code is None or code not in declared:
            return bad(active[0], "sole-active")
        return ok(code, "sole-active", False)

    fallback = cfg.get("focus_project") or cfg.get("default_project")
    if len(active) > 1 and (strict or not fallback):
        return {
            "code": None, "source": "fallback", "explicit": False, "ambiguous": True,
            "active": active, "note": "",
            "problem": ("ambiguous",
                        f"Có {len(active)} sản phẩm đang hoạt động ({', '.join(active)}) nên "
                        "KHÔNG có sản phẩm mặc định — phải nói rõ làm cho sản phẩm nào.\n"
                        "  Claude: lấy mã từ cột `Project phụ trách` của người đang làm "
                        "(config/team-roster.md) — đúng một mã hợp lệ thì truyền luôn xuống mọi "
                        "lệnh, không hỏi; nhiều mã/ALL/chưa khai thì HỎI user bằng "
                        "AskUserQuestion (một lần) — TUYỆT ĐỐI không tự chọn khi không có căn cứ.\n"
                        "  Cách chỉ định:  --product <MÃ>   hoặc   PROJECT_CODE=<MÃ> <lệnh>\n"
                        "  Chạy lần lượt cho mọi sản phẩm:  python scripts/for_each_product.py "
                        "--products active -- <lệnh>\n"
                        + (f"  (`focus_project` = {fallback}; đang bật `strict_product_scope` "
                           "nên không dùng nó làm mặc định.)" if fallback else
                           "  (registry chưa khai `focus_project` nên không có gì để lùi về.)")),
        }
    if not fallback:
        return {
            "code": None, "source": "fallback", "explicit": False, "ambiguous": False,
            "active": active, "note": "",
            "problem": ("ambiguous",
                        "Registry không có sản phẩm nào đang hoạt động và cũng không khai "
                        "`focus_project`. Bật một sản phẩm (`active: true`) hoặc khai "
                        "`focus_project` trong config/projects.json."),
        }
    code = product_code_shape(fallback)
    if code is None or code not in declared:
        return bad(fallback, "fallback")
    ambiguous = len(active) > 1
    name = (declared.get(code) or {}).get("name") or code
    note = (f"Không chỉ định sản phẩm → lùi về focus_project {code} ({name}). "
            f"Đang hoạt động: {', '.join(active)}." if ambiguous else
            f"Không có sản phẩm nào đang hoạt động → lùi về focus_project {code} ({name}).")
    return ok(code, "fallback", False, ambiguous, note)


_NOTICED = False


def announce_product_fallback(decision: dict) -> None:
    """Nói ra MỘT LẦN mỗi tiến trình rằng lệnh này đang chạy cho sản phẩm nào vì không ai
    chỉ định. Rủi ro thật không phải "chạy sai sản phẩm" mà là "chạy sai mà không ai biết".

    In ra stderr nên không lẫn vào dữ liệu ở stdout. `PRODUCT_SCOPE_QUIET=1` tắt được DÒNG
    NÀY — nhưng KHÔNG tắt được nhãn `focus_source`/`focus_explicit` trong các lối ra
    máy-đọc (`--json`): tín hiệu phải sống trong chính dữ liệu, không chỉ ở stderr.
    """
    global _NOTICED
    if _NOTICED or not decision.get("ambiguous") or not decision.get("note"):
        return
    _NOTICED = True
    if os.environ.get("PRODUCT_SCOPE_QUIET"):
        return
    try:
        print(f"[product] {decision['note']} "
              "Chỉ định bằng --product <MÃ> hoặc PROJECT_CODE=<MÃ>.", file=sys.stderr)
    except Exception:
        pass


# -------------------------------------------------------------------- dự án

def project_code() -> str:
    """Mã dự án đang chạy — CÙNG một bộ chốt với `product.focus()` (xem resolve_product_code).

    Giữ nguyên chữ ký cũ `() -> str` để 279 script đang gọi không phải sửa gì.
    """
    dec = resolve_product_code()
    if dec["problem"]:
        raise RegistryError(dec["problem"][1])
    announce_product_fallback(dec)
    return dec["code"]


def project(code: str | None = None) -> dict:
    cfg = _load("projects.json")
    code = code or project_code()
    code = product_code_shape(code) or code
    p = cfg["projects"].get(code)
    if p is None:
        raise RegistryError(f"Mã dự án '{code}' chưa khai trong config/projects.json")
    out = dict(p)
    out["code"] = code
    for field, env_name in (cfg.get("env_overrides") or {}).items():
        if field in ("project", "_doc"):
            continue
        val = os.environ.get(env_name)
        if val:
            out[field] = val
    return out


def project_field_or_none(field: str, code: str | None = None):
    """Đọc một trường của sản phẩm, trả None khi CHƯA KHAI (không báo lỗi).

    Khác `project_field`: dùng cho trường TUỲ CHỌN mà thiếu thì lùi về giá trị chung —
    ví dụ `ga4_sa_key`, chỉ sản phẩm có dự án GCP riêng mới khai.
    """
    try:
        return (project(code) or {}).get(field) or None
    except Exception:                                              # noqa: BLE001
        return None


def project_field(field: str, code: str | None = None) -> str:
    """Lấy 1 trường bắt buộc — thiếu thì báo lỗi rõ, KHÔNG trả giá trị của dự án khác."""
    p = project(code)
    val = p.get(field)
    if not val:
        raise RegistryError(
            f"Dự án '{p['code']}' ({p.get('name', '?')}) chưa khai '{field}' trong config/projects.json. "
            f"Khai thêm trường đó hoặc đặt biến môi trường tương ứng."
        )
    return str(val)


def project_codes(active_only: bool = False) -> list:
    cfg = _load("projects.json")
    return [c for c, p in cfg["projects"].items() if (p.get("active") or not active_only)]


def project_display_names(active_only: bool = False) -> dict:
    """{tên dự án như hiển thị trên báo cáo BI: mã dự án}.

    Nguồn: `config/projects.json` — `powerbi_name` nếu sản phẩm khai riêng, không thì `name`.

    Vì sao có hàm này (21/08/2026): hai script Power BI đọc `config/powerbi_projects.json`
    (chỉ 3 mã) và khi file đó thiếu/lỗi thì **fallback vào một cặp tên-mã gõ cứng của sản
    phẩm đầu tiên**. Sản phẩm thứ tư kéo Business Metrics sẽ lặng lẽ được gắn nhãn của sản
    phẩm đầu tiên, và tên file `<MÃ>_busMetrics_*` ghi sai mã — không lỗi, chỉ sai.
    """
    cfg = _load("projects.json")
    out = {}
    for code, p in cfg["projects"].items():
        if active_only and not p.get("active"):
            continue
        name = (p.get("powerbi_name") or p.get("name") or "").strip()
        if name:
            out[name] = code
    if not out:
        raise RegistryError(
            "config/projects.json không có dự án nào khai `name` — không dựng được bảng "
            "tên↔mã. Khai `name` (và `powerbi_name` nếu tên trên báo cáo BI khác) cho từng dự án."
        )
    return out


def bq_defaults(code: str | None = None) -> tuple[str, str]:
    """Trả (billing_project, dataset) GA4/BigQuery **của một sản phẩm**.

    Nguồn: `config/projects.json` → `ga4_billing_project` + `ga4_dataset` của mã dự án.

    Vì sao phải theo sản phẩm (sửa 21/08/2026): mỗi app là một property GA4 riêng, nên một
    dataset dùng chung nghĩa là sản phẩm thứ hai **đọc số của sản phẩm thứ nhất** — không
    lỗi, chỉ sai — và hoá đơn truy vấn ghi vào dự án của sản phẩm thứ nhất. Trước đó hai
    giá trị này nằm phẳng trong `bq_query_registry.json`, gọi với mã nào cũng trả y nhau.

    KHÔNG fallback sang sản phẩm khác: thiếu khai báo thì báo lỗi rõ.
    """
    code = code or project_code()
    p = project(code)
    proj, ds = p.get("ga4_billing_project"), p.get("ga4_dataset")
    missing = [k for k, v in (("ga4_billing_project", proj), ("ga4_dataset", ds)) if not v]
    if missing:
        raise RegistryError(
            f"Dự án '{code}' ({p.get('name', '?')}) chưa khai {', '.join(missing)} trong "
            "config/projects.json.\n"
            "  `ga4_billing_project` = dự án GCP tính tiền truy vấn · `ga4_dataset` = "
            "PROJECT.DATASET chứa data GA4 của CHÍNH app này.\n"
            "  KHÔNG mượn dataset của sản phẩm khác: số sẽ là của app khác mà không có "
            "cảnh báo nào, và hoá đơn ghi sai dự án."
        )
    return str(proj), str(ds)


def _selftest() -> int:
    """Vỏ bọc: DỌN tín hiệu chốt-sản-phẩm đến từ NGOÀI trước khi chạy bộ kiểm.

    VÌ SAO: mọi kỳ vọng trong `_selftest_body()` suy ra từ chính registry, nên một biến
    `PROJECT_CODE` hay một cờ `--product` sót lại sẽ thắng suốt bài và làm bộ kiểm cho hai
    đáp án khác nhau tuỳ kiểu gọi. Đã đo trên cây này: `python scripts/registry.py
    --product <MÃ>` đi tới được mục bảng tên↔mã nhưng 8 mục kiểm nguồn-chốt FAIL giả (cờ
    nằm trên sys.argv nên thắng cả biến môi trường mà chính bộ kiểm vừa đặt), exit vẫn 1.
    Sau khi dọn, ba kiểu gọi (trần / `PROJECT_CODE=<MÃ>` / `--product <MÃ>`) cho cùng kết quả.
    """
    cfg = _load("projects.json")
    env_name = (cfg.get("env_overrides") or {}).get("project") or "PROJECT_CODE"
    saved_env = os.environ.pop(env_name, None)
    saved_argv = list(sys.argv)
    argv, i = [], 0
    while i < len(sys.argv):
        a = str(sys.argv[i])
        if a in ("--product", "-P"):
            i += 2  # bỏ cả giá trị đi kèm
            continue
        if a.startswith("--product="):
            i += 1
            continue
        argv.append(sys.argv[i])
        i += 1
    sys.argv = argv
    try:
        return _selftest_body()
    finally:
        sys.argv = saved_argv
        if saved_env is not None:
            os.environ[env_name] = saved_env


def _selftest_body() -> int:
    """Tự kiểm tra — KHÔNG chứa literal của sản phẩm hiện tại (chính script này cũng phải agnostic).

    Mọi giá trị kỳ vọng đều suy ra từ chính registry, nên bộ test này chạy đúng cho
    bất kỳ dự án nào thay file config.
    """
    ok = True

    def chk(label, cond, extra=""):
        nonlocal ok
        print(f"  {'OK  ' if cond else 'FAIL'} {label} {extra}")
        ok = ok and bool(cond)

    print("[registry] tự kiểm tra")
    cfg_m = _load("markets.json")
    cfg_p = _load("projects.json")
    core = [m["code"] for m in cfg_m["markets"] if m.get("tier") == "core" and m.get("active")]
    buckets = [m["code"] for m in cfg_m["markets"] if m.get("tier") == "bucket"]

    codes = market_codes()
    chk("market_codes() khớp tier=core & active", sorted(codes) == sorted(core), codes)
    chk("KHÔNG lẫn nhóm gộp vào thị trường", not (set(codes) & set(buckets)))
    if buckets:
        chk("view bm_period có nhóm gộp", bool(set(market_codes(view="bm_period")) & set(buckets)))
    first = cfg_m["markets"][0]
    if first.get("asc_csv_name"):
        chk("asc_name_map dịch được tên cột CSV", asc_name_map().get(first["asc_csv_name"]) == first["code"])
        chk("normalize_market theo tên cột CSV", normalize_market(first["asc_csv_name"]) == first["code"])
    if first.get("name_en"):
        chk("normalize_market theo tên tiếng Anh", normalize_market(first["name_en"]) == first["code"])

    # Nền tảng: view ĐỌC phải PHỦ view TRÌNH BÀY và phải có rổ chưa phân loại. Đây chính là
    # cái đã lệch (reader mù rổ 'NA', mất 14,2% doanh thu một lát sản phẩm) nên phải có cổng.
    read_p, show_p = platform_codes(), platform_codes(view="display")
    chk("view đọc PHỦ view trình bày", set(read_p) >= set(show_p), f"{read_p} ⊇ {show_p}")
    chk(f"view đọc CÓ rổ chưa phân loại '{PLATFORM_UNASSIGNED}'", PLATFORM_UNASSIGNED in read_p)
    chk("view trình bày KHÔNG dựng cột cho rổ chưa phân loại", PLATFORM_UNASSIGNED not in show_p)
    chk("thứ tự trình bày giữ nguyên ở đầu view đọc", read_p[:len(show_p)] == show_p)
    # Puller ghi tên file theo bảng nguồn→mã; reader tìm file theo view trình bày. Hai danh
    # sách này trôi khỏi nhau là puller ghi ra một mã mà reader không bao giờ đi tìm.
    chk("bảng nguồn→mã khớp view trình bày",
        set(platform_source_map().values()) == set(show_p),
        f"{sorted(set(platform_source_map().values()))} vs {sorted(show_p)}")
    try:
        platform_codes(view="__không_có__")
        chk("view nền tảng lạ phải BÁO LỖI", False)
    except RegistryError:
        chk("view nền tảng lạ phải BÁO LỖI", True)

    # Chốt sản phẩm: cùng một bộ chốt với product.focus(). Kỳ vọng suy từ chính registry
    # nên bộ test chạy đúng với mọi cấu hình (1 sản phẩm, nhiều sản phẩm, bật strict).
    global _NOTICED
    _NOTICED = True  # đang tự kiểm thì không in dòng thông báo lùi-về-mặc-định
    dec = resolve_product_code()
    active_p = [c for c, p in cfg_p["projects"].items() if p.get("active")]
    strict_p = bool(cfg_p.get("strict_product_scope"))
    # Mốc để chốt TƯỜNG MINH trong bài test. Không dùng làm "đáp án mặc định": khi
    # strict_product_scope bật và có nhiều sản phẩm hoạt động thì việc KHÔNG có mặc định
    # chính là hành vi đúng, và kỳ vọng phải nói đúng điều đó — kỳ vọng cũ đòi
    # `project_code() == focus_project` nên NÉM RegistryError và chặn ~15 mục phía sau,
    # trong đó có cổng duy nhất canh TRÙNG tên hiển thị Power BI ở cuối hàm.
    anchor = cfg_p.get("focus_project") or cfg_p["default_project"]
    no_default = strict_p and len(active_p) > 1
    if no_default:
        chk("bật strict + nhiều sản phẩm hoạt động → KHÔNG có mặc định",
            dec["code"] is None and bool(dec["problem"]), f"{dec['source']} → {dec['code']}")
    else:
        want_src = "sole-active" if len(active_p) == 1 else "fallback"
        want_code = active_p[0] if len(active_p) == 1 else anchor
        chk("không có tín hiệu → chốt theo registry", dec["code"] == want_code and dec["source"] == want_src,
            f"{dec['source']} → {dec['code']}")
    chk("lùi về mặc định thì có nhãn ambiguous", dec["ambiguous"] == (len(active_p) > 1))
    if no_default:
        try:
            project_code()
            chk("không chỉ định sản phẩm khi bật strict → project_code() phải BÁO LỖI", False)
        except RegistryError:
            chk("không chỉ định sản phẩm khi bật strict → project_code() phải BÁO LỖI", True)
    else:
        chk("project_code() = cùng đáp án của bộ chốt", project_code() == want_code)

    other = next((c for c in cfg_p["projects"] if c != anchor), None)
    if other:
        os.environ["PROJECT_CODE"] = other
        try:
            chk("biến môi trường chốt được sản phẩm", project_code() == other, other)
            chk("nguồn chốt được ghi lại là 'env'", resolve_product_code()["source"] == "env")
            chk("chốt tường minh thì định danh app đi theo ĐÚNG sản phẩm đó",
                project()["code"] == other)
        finally:
            del os.environ["PROJECT_CODE"]
        sys.argv.append(f"--product={other}")
        try:
            chk("cờ --product chốt được sản phẩm (KHÔNG chỉ biến môi trường)",
                project_code() == other, other)
            os.environ["PROJECT_CODE"] = anchor
            try:
                chk("cờ dòng lệnh thắng biến môi trường", project_code() == other)
            finally:
                del os.environ["PROJECT_CODE"]
        finally:
            sys.argv.pop()
    for badcode in ("ZZZZZZZZZ", "../" + str(anchor), f"{anchor} {other or anchor}"):
        os.environ["PROJECT_CODE"] = badcode
        try:
            project_code()
            chk(f"mã sai '{badcode}' phải BÁO LỖI", False)
        except RegistryError:
            chk(f"mã sai '{badcode}' phải BÁO LỖI", True)
        finally:
            del os.environ["PROJECT_CODE"]

    chk("project_codes() khớp số dự án khai trong registry", len(project_codes()) == len(cfg_p["projects"]))
    # Chốt TƯỜNG MINH: `project_field("asc_app_id")` không truyền mã sẽ ném RegistryError khi
    # strict bật — đúng tinh thần strict, nên chính bài test cũng phải nói rõ làm cho mã nào.
    anchor_p = cfg_p["projects"][anchor]
    if anchor_p.get("asc_app_id"):
        chk("đọc được trường định danh app khi chốt tường minh",
            project_field("asc_app_id", anchor) == anchor_p["asc_app_id"], anchor)
    missing = next((c for c, p in cfg_p["projects"].items() if not p.get("asc_app_id")), None)
    if missing:
        try:
            project_field("asc_app_id", missing)
            chk("thiếu trường phải BÁO LỖI (không mượn của dự án khác)", False)
        except RegistryError:
            chk("thiếu trường phải BÁO LỖI (không mượn của dự án khác)", True)
    names = project_display_names()
    # Bảng khoá theo TÊN nên hai sản phẩm cùng tên thì cái sau ghi đè cái trước và một sản
    # phẩm lặng lẽ kéo số của sản phẩm kia. Dò trùng trực tiếp và IN RA hai mã đụng nhau —
    # phép so `len(names) == sum(...)` cũ chỉ báo lệch số, người đọc phải tự đi tìm mã nào.
    seen, clashes = {}, []
    for code, p in cfg_p["projects"].items():
        nm = (p.get("powerbi_name") or p.get("name") or "").strip()
        if not nm:
            continue
        if nm in seen:
            clashes.append(f"'{nm}' khai cho cả {seen[nm]} và {code}")
        else:
            seen[nm] = code
    chk("bảng tên↔mã phủ hết dự án có khai `name`", not clashes and len(names) == len(seen),
        f"{len(names)} tên" + (" · TRÙNG: " + "; ".join(clashes) if clashes else ""))
    with_ga4 = [c for c, p in cfg_p["projects"].items() if p.get("ga4_dataset") and p.get("ga4_billing_project")]
    if with_ga4:
        proj, ds = bq_defaults(with_ga4[0])
        chk("nguồn GA4 đọc theo TỪNG dự án", ds == cfg_p["projects"][with_ga4[0]]["ga4_dataset"], f"{with_ga4[0]} → {ds}")
    no_ga4 = next((c for c, p in cfg_p["projects"].items() if not p.get("ga4_dataset")), None)
    if no_ga4:
        try:
            bq_defaults(no_ga4)
            chk("dự án chưa khai GA4 phải BÁO LỖI (không mượn dataset của dự án khác)", False)
        except RegistryError:
            chk("dự án chưa khai GA4 phải BÁO LỖI (không mượn dataset của dự án khác)", True)

    sentinel = "__env_override_test__"
    os.environ["ASC_APP_ID"] = sentinel
    chk("biến môi trường ghi đè registry", project(anchor)["asc_app_id"] == sentinel, anchor)
    del os.environ["ASC_APP_ID"]
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(_selftest())
