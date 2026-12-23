#!/usr/bin/env python3
"""Kiểm khai báo DANH MỤC SẢN PHẨM — chặn đúng lớp lỗi "số sản phẩm A hiện trong báo cáo B".

Vì sao có script này (kế hoạch đa sản phẩm, G1-1):
`config/projects.json` giờ là nơi khai mọi thứ định danh của từng sản phẩm. Khai sai ở đây
KHÔNG crash — nó chỉ làm báo cáo của sản phẩm này mang số của sản phẩm khác. Hai kiểu sai
hay gặp nhất khi thêm sản phẩm mới:

  * **Copy-paste binding** — sao khối của sản phẩm cũ rồi quên đổi `ga4_dataset` /
    `asc_app_id` / `meta_ad_account`. Hai sản phẩm cùng nguồn số ⇒ hai báo cáo giống nhau
    mà không ai thấy lạ.
  * **Chuỗi nhận diện campaign chồng nhau** — chuỗi ngắn của một sản phẩm (tên thương hiệu
    chung của cả dòng) khớp luôn campaign của sản phẩm anh em dùng cùng tiền tố ⇒ chi phí
    bị gán sai sản phẩm. Có thật trong registry hiện tại: ba sản phẩm cùng một tiền tố.

Kiểm cả hai, cộng: đủ chiều phân loại bắt buộc, giá trị phân loại có trong từ điển, mã dự
án không trùng mã thị trường (mã trùng làm cổng agnostic phải bỏ qua chính mã đó), sản
phẩm đang hoạt động phải có thư mục làm việc, và (V10) mọi chuỗi phạm vi doanh thu/chi phí
đã khai phải phân giải được ra CỘT SỐ cụ thể trong config/portfolio_metrics.json — cổng cũ
chỉ so chữ với chữ nên bảng danh mục cộng nhầm cột tổng mà không ai bắt được.

Và (V11) mọi sản phẩm đang hoạt động phải nằm trong ĐÚNG MỘT nhóm ngôn ngữ + ĐÚNG MỘT nhóm
đội ngũ của `config/keyword_taxonomy.json → portfolio_categories`, với nhóm ngôn ngữ khớp
`taxonomy.language` đã khai ở `config/projects.json`. Sản phẩm vắng mặt ở bảng đó bị BỎ khỏi
phép gộp của báo cáo danh mục mà KHÔNG báo lỗi: ngăn "cả danh mục" vẫn cộng đủ, tổng các nhóm
hụt đúng phần của nó (đo trên hai lát giả: 200 vs 100).

Và (V12) mọi `products/<MÃ>/product-info/ua-campaign-specs/product_core.json` đang có (đặc tính cốt lõi cho UAC +
ASA Autopilot) phải đúng nội dung theo CHÍNH hàm kiểm của engine `autopilot_core.product_core.validate`: đúng mã,
thị trường có trong projects.json, regex biên dịch được, mẫu bảo vệ không trúng brand chủ (khớp tên đối thủ/app anh em chỉ cảnh báo — lúc chạy đã tự trừ),
chữ cấm không mâu thuẫn chủ đề. File thiếu ở sản phẩm bật autopilot do V8 (`product_files`) bắt.

Và (V13) `brand_tokens` của hai sản phẩm cùng `asa_org_id` không được bằng nhau hoặc nằm trọn trong nhau theo ranh
giới từ. LỖI khi một trong hai có file control ASA Autopilot mà luật khớp dài nhất F1 (writer + guard ASA) không tách
được brand app anh em — tức app anh em không có alias trong config/asa_portfolio.json (hay token riêng) dài hơn token
chung; mọi cặp khác chỉ CẢNH BÁO (tách token là quyết định thương hiệu). Ngoại lệ do người khai trong khối sản phẩm:
`brand_token_shared_ok: ["<mã>"]` + `_why_brand_token_shared_ok` (hoặc `{"codes": [...], "_why": "..."}`).

Và (V14, chỉ CẢNH BÁO) sản phẩm có file control Autopilot: camp UAC ENABLED ở ảnh chụp cài đặt mới nhất, cùng app,
có chi trong 28 ngày trước ảnh chụp mà không nằm trong `campaigns` / `ignore` / `unmanaged_assign`; camp ASA có chi
28 ngày mà loại = UNKNOWN (không khai `campaigns[].type` / `campaign_types`, nhãn trống, tên không suy được).

Và (V15, chỉ CẢNH BÁO) control UAC có ô bật `structure.allow_test` / `allow_create` mà chưa khai `copy_policy` (cổng
chữ từ chối mọi dòng → yêu cầu TEST bị từ chối ngay, lệnh tạo thành việc tay).

Chỉ dùng thư viện chuẩn (giữ zero-setup).

CLI:
    python scripts/products_lint.py              # kiểm; exit 1 nếu có lỗi (cảnh báo in ra nhưng không chặn)
    python scripts/products_lint.py --json       # máy đọc (mỗi dòng có `level`: error | warning)
    python scripts/products_lint.py --selftest    # bộ ca thử (không đụng file thật)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from registry import repo_root  # noqa: E402
# Bộ phân giải phạm vi sống ở bộ cuộn danh mục — cổng V10 dùng lại chính nó, không chép lần
# hai: chép nghĩa là cổng và bảng số có thể trôi khỏi nhau, đúng lớp lỗi file này đang chặn.
from portfolio_rollup import check_scope_declaration, scope_table  # noqa: E402

# Mở đầu bằng chữ số được, nhưng phải có ít nhất một chữ cái — xem lý do ở
# scripts/registry.py::_PRODUCT_CODE_SHAPE.
CODE_RE = re.compile(r"^(?=[A-Z0-9]*[A-Z])[A-Z0-9]{2,4}$")

PORTFOLIO_CONTRACT_REL = "portfolio_metrics.json"

# Bảng nhóm ngôn ngữ/đội ngũ của báo cáo danh mục — sổ THỨ HAI về cùng một danh mục sản phẩm.
KEYWORD_TAXONOMY_REL = "keyword_taxonomy.json"

# Ánh xạ `taxonomy.language` → mã nhóm được ĐỌC từ chính khai báo, không gõ lại ở đây: luật
# nằm ở `portfolio_categories._doc_language_groups` trong config/keyword_taxonomy.json (câu
# "ja→JA, zh→ZH, ko→KO, de→DE, multi→MULTI"). Gõ lại nghĩa là có hai bản luật để trôi khỏi nhau.
ARROW_RE = re.compile(r"([A-Za-z]+)\s*→\s*([A-Za-z]+)")

# Trường phải DUY NHẤT giữa các sản phẩm — trùng nghĩa là hai sản phẩm cùng nguồn số.
UNIQUE_FIELDS = [
    "asc_app_id",
    "asc_provider_token",
    "play_package",
    "play_console_app_id",
    "asa_adam_id",
    "google_ads_customer_id",
    "web_domain",
    "deeplink_host",
    "ga4_dataset",
    "ga4_property_id",
    "meta_ad_account",
    "tiktok_advertiser_id",
]

# Trường được phép trùng (cùng tài khoản/nhà phát hành) — khai rõ để khỏi báo động giả.
SHARED_OK_FIELDS = {"asa_org_id", "play_dev_id", "gcs_bucket", "asc_account", "powerbi_project"}

AREAS_REQUIRED = ["Raw Data", "Audited", "Reports", "Finalized", "knowledge-base", "product-info"]

# File tri thức BẮT BUỘC có ở MỌI sản phẩm. Không phải để đẹp: agent fan-out
# (`per-growth-analyzer`, `per-monet-analyzer`, `ua-aso-analyzer`, `ua-paid-ads-analyzer`)
# ghi thẳng trong văn bản là "BẮT BUỘC đọc trước". Thiếu file thì agent chỉ còn hai đường,
# cả hai đều sai: bỏ qua mệnh lệnh, hoặc đọc file của SẢN PHẨM KHÁC — đúng thứ luật
# "KHÔNG MƯỢN" cấm tuyệt đối. Đo 22/09/2026: 13/17 sản phẩm thiếu hai file đầu.
# Khung mẫu ở `templates/product-seed/knowledge-base/data-notes/`; gieo khung chưa-điền
# vẫn tốt hơn để trống, vì nó nói thẳng "chưa có" thay vì im lặng.
KB_FILES_REQUIRED = [
    "knowledge-base/data-notes/metric-definitions.md",
    "knowledge-base/data-notes/pre-analysis-checklist.md",
    "knowledge-base/data-notes/revenue-scope.md",
]

# Bốn định nghĩa quyết định hai sản phẩm có so ngang được với nhau hay không.
CONTRACT_KEYS = ["revenue_scope", "cost_scope", "order_definition", "currency"]


def _load(root: Path, name: str) -> dict:
    path = root / "config" / name
    if not path.exists():
        raise SystemExit(f"[products-lint] Không tìm thấy config/{name} — file khai báo PHẢI được commit.")
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise SystemExit(f"[products-lint] Không đọc được config/{name}: {exc}")


def _language_group_map(keyword_cfg: dict) -> dict:
    """`taxonomy.language` → mã nhóm ngôn ngữ, đọc từ `_doc_language_groups`.

    Luật sống trong khai báo (config/keyword_taxonomy.json), không nằm trong mã: chép nó vào
    đây là dựng bản luật thứ hai, và đúng lớp lỗi cổng này sinh ra để chặn.
    """
    doc = str((keyword_cfg.get("portfolio_categories") or {}).get("_doc_language_groups") or "")
    return {src.lower(): dst.upper() for src, dst in ARROW_RE.findall(doc)}


def _group_membership(groups: dict) -> dict:
    """{mã sản phẩm: [tên nhóm chứa nó]} — giữ cả trường hợp nằm ở HAI nhóm."""
    where: dict = {}
    for gname, gspec in (groups or {}).items():
        if str(gname).startswith("_"):
            continue
        for app in (gspec or {}).get("apps") or []:
            where.setdefault(str(app).strip().upper(), []).append(str(gname))
    return where


# ============================================================================ V13 + V14 — khai báo Autopilot
# Đường dẫn tính từ gốc sản phẩm products/<MÃ>/ — cùng bố cục `product.product_info_dir` / `product.raw_dir`
# (mọi vùng đã dời, config/data_scopes.json) và cùng cách V8 / V12 dựng đường dẫn trên một `root` tường minh
# (selftest dựng gốc tạm). Tên file control = hằng số CONTROL_FILE của hai engine.
SPECS_REL = ("product-info", "ua-campaign-specs")
ASA_CONTROL_FILE = "asa_autopilot_control.json"
UAC_CONTROL_FILE = "google_uac_control.json"
GADS_RAW_REL = ("Raw Data", "UA", "Paid Ads", "Google Ads")
ASA_CLEANED_REL = ("Raw Data", "UA", "Paid Ads", "Cleaned")

# Ngoại lệ V13 do NGƯỜI khai trong khối sản phẩm ở config/projects.json:
#   "brand_token_shared_ok": ["<mã>"], "_why_brand_token_shared_ok": "<vì sao dùng chung là chủ ý>"
# (cũng nhận dạng gói: "brand_token_shared_ok": {"codes": ["<mã>"], "_why": "<…>"}). Thiếu lý do = khai lỗi.
SHARED_OK_KEY = "brand_token_shared_ok"
SHARED_OK_WHY_KEY = "_why_brand_token_shared_ok"

# V14: cửa sổ đo "có chi" (ngày). Cùng cửa sổ 28 ngày ở cả hai engine cho dễ đối chiếu.
V14_SPEND_DAYS = 28
# Nhãn loại camp coi như CHƯA phân loại — cùng tập với `_UNCLASSIFIED` của asa_autopilot/facts.py.
_ASA_UNCLASSIFIED = {"", "other", "unknown", "nan", "none"}
# Loại được khai qua control.campaign_types — cùng tập CONTROL_CTYPES của asa_autopilot/facts.py (trừ UNKNOWN, ADVANTAGE).
_ASA_CONTROL_CTYPES = {"BRAND", "GENERIC", "COMPETITOR", "DISCOVERY"}


def _read_cfg_json(root: Path, name: str) -> tuple:
    """(nội dung, lỗi) của config/<name> dưới `root`; lỗi = None khi đọc được."""
    path = root / "config" / name
    try:
        return json.loads(path.read_text(encoding="utf-8-sig")), None
    except FileNotFoundError:
        return {}, f"không có config/{name}"
    except Exception as exc:  # noqa: BLE001
        return {}, f"config/{name} không đọc được: {exc}"


def _brand_tokens(spec: dict) -> list:
    raw = (spec or {}).get("brand_tokens") or []
    if isinstance(raw, str):
        raw = [raw]
    out: list = []
    for t in raw:
        s = str(t or "").strip().lower()
        if s and s not in out:
            out.append(s)
    return out


def _token_overlap(a: str, b: str):
    """Token chung theo ranh giới từ: bằng nhau, hoặc token này nằm trọn trong token kia ở ranh giới từ.
    Trả token NGẮN hơn (phần chung); không chồng → None."""
    if a == b:
        return a

    def inside(x: str, y: str) -> bool:
        return re.search(r"(?<!\w)" + re.escape(x) + r"(?!\w)", y) is not None

    if inside(a, b):
        return a
    if inside(b, a):
        return b
    return None


def _split_alts(pattern: str) -> list:
    """Tách nhánh `|` ở tầng ngoài cùng của regex (bỏ qua `|` trong ngoặc / lớp ký tự / escape)."""
    out, cur, depth, cls, i = [], [], 0, False, 0
    while i < len(pattern):
        ch = pattern[i]
        if ch == "\\" and i + 1 < len(pattern):
            cur.append(pattern[i:i + 2])
            i += 2
            continue
        if cls:
            cls = ch != "]"
        elif ch == "[":
            cls = True
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == "|" and depth == 0:
            out.append("".join(cur))
            cur = []
            i += 1
            continue
        cur.append(ch)
        i += 1
    out.append("".join(cur))
    return [x for x in out if x]


def _strip_lookarounds(s: str) -> str:
    """Bỏ (?=…), (?!…), (?<=…), (?<!…) — kể cả khi bên trong có ngoặc lồng."""
    out, i = [], 0
    while i < len(s):
        if s.startswith(("(?=", "(?!", "(?<=", "(?<!"), i):
            depth, j = 0, i
            while j < len(s):
                ch = s[j]
                if ch == "\\":
                    j += 2
                    continue
                if ch == "(":
                    depth += 1
                elif ch == ")":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            i = j + 1
            continue
        if s[i] == "\\" and i + 1 < len(s):
            out.append(s[i:i + 2])
            i += 2
            continue
        out.append(s[i])
        i += 1
    return "".join(out)


def _literal_samples(pattern: str) -> list:
    """Chuỗi mẫu literal rút từ từng nhánh của một regex brand: bỏ `\\b`, `^`, `$`, lookaround; `\\s*` / `\\s+`
    → một dấu cách; escape dấu câu → chính nó. Nhánh còn ký tự regex khác (lớp, nhóm, lượng từ…) thì bỏ —
    không đoán chuỗi nó khớp."""
    out: list = []
    for alt in _split_alts(str(pattern or "")):
        s = _strip_lookarounds(alt).replace(r"\b", "")
        s = re.sub(r"\\s[*+?]?", " ", s)
        buf, ok, i = [], True, 0
        while i < len(s):
            ch = s[i]
            if ch == "\\":
                nxt = s[i + 1:i + 2]
                if nxt and not nxt.isalnum():
                    buf.append(nxt)
                    i += 2
                    continue
                ok = False
                break
            if ch in "^$":
                i += 1
                continue
            if ch in "[](){}?*+.|":
                ok = False
                break
            buf.append(ch)
            i += 1
        text = " ".join("".join(buf).split()).lower()
        if ok and text and text not in out:
            out.append(text)
    return out


def _compile_many(sources: list) -> list:
    pats = []
    for src in sources:
        try:
            pats.append(re.compile(str(src), re.IGNORECASE))
        except re.error:
            continue  # regex hỏng = không dùng làm bằng chứng tách brand (phía an toàn: coi như không có alias)
    return pats


def _longest_match(pats: list, text: str) -> int:
    best = 0
    for p in pats:
        for m in p.finditer(text):
            best = max(best, len(m.group(0)))
    return best


def _f1_resolves(owner: str, sibling: str, tokens: dict, aliases: dict) -> tuple:
    """Bật ASA Autopilot cho `owner`: luật khớp dài nhất F1 còn tách được brand của `sibling` không.

    F1 (writer ASA + guard engine): token anh em trùng NGUYÊN VĂN token brand chủ → không tính là anh em; chuỗi khớp
    cả hai → chỉ là anh em khi đoạn khớp anh em DÀI HƠN đoạn khớp brand chủ. Vậy `sibling` còn nhận ra được ở mỗi
    token chung t ⇔ có một mẫu literal của nó (alias trong config/asa_portfolio.json, hoặc token riêng không trùng
    token của `owner`) chứa t và khớp mẫu anh em dài hơn khớp mẫu brand chủ.
    Trả (True, mẫu làm bằng chứng) hoặc (False, token chung không tách được)."""
    own_toks = tokens.get(owner) or []
    sib_toks = [t for t in (tokens.get(sibling) or []) if t not in own_toks]
    own = _compile_many([re.escape(t) for t in own_toks] + list(aliases.get(owner) or []))
    sib_alias = list(aliases.get(sibling) or [])
    sib = _compile_many([re.escape(t) for t in sib_toks] + sib_alias)
    samples = list(sib_toks)
    for rx in sib_alias:
        samples.extend(s for s in _literal_samples(rx) if s not in samples)
    shared = sorted({t for a in own_toks for b in (tokens.get(sibling) or []) if (t := _token_overlap(a, b))})
    evidence = ""
    for t in shared:
        hit = next((s for s in samples if t in s and _longest_match(sib, s) > _longest_match(own, s)), None)
        if hit is None:
            return False, t
        evidence = evidence or hit
    return True, evidence


def _shared_ok_raw(spec: dict) -> tuple:
    """(danh sách mã, lý do) của ngoại lệ `brand_token_shared_ok` — nhận dạng danh sách lẫn dạng gói."""
    raw = (spec or {}).get(SHARED_OK_KEY)
    why = (spec or {}).get(SHARED_OK_WHY_KEY)
    if isinstance(raw, dict):
        why = raw.get("_why") or why
        raw = raw.get("codes")
    return raw, str(why or "").strip()


def _shared_ok_map(projects: dict) -> tuple:
    """{mã: tập mã được phép dùng chung token} + danh sách lỗi khai ngoại lệ (V13)."""
    allowed: dict = {}
    errs: list = []
    for code, spec in projects.items():
        spec = spec or {}
        if SHARED_OK_KEY not in spec:
            continue
        raw, why = _shared_ok_raw(spec)
        if not isinstance(raw, list) or not raw or not all(isinstance(x, str) and x.strip() for x in raw):
            errs.append(("V13", code, f"`{SHARED_OK_KEY}` phải là danh sách mã sản phẩm (ví dụ [\"<mã>\"])."))
            continue
        if not why:
            errs.append((
                "V13", code,
                f"`{SHARED_OK_KEY}` thiếu lý do `{SHARED_OK_WHY_KEY}` — ngoại lệ dùng chung brand token là quyết "
                "định thương hiệu của người, không có lý do thì không ai biết đó là chủ ý hay khai nhầm. "
                "Ngoại lệ chưa có hiệu lực."
            ))
            continue
        codes = {x.strip() for x in raw}
        bad = sorted(c for c in codes if c not in projects or c == code)
        if bad:
            errs.append(("V13", code, f"`{SHARED_OK_KEY}` trỏ mã chưa khai hoặc trỏ chính mình: {', '.join(bad)}."))
            codes -= set(bad)
        allowed[code] = codes
    return allowed, errs


def _v13_brand_tokens(projects: dict, root: Path, errs: list, warns: list) -> None:
    """V13 — brand token của hai sản phẩm cùng org ASA bằng nhau / chồng nhau theo ranh giới từ.

    Lỗi khi một trong hai bật ASA Autopilot (có file control) mà F1 không tách được brand của bên kia: máy của
    sản phẩm đó sẽ coi truy vấn brand của app anh em là brand chủ. Còn lại chỉ cảnh báo — tách token hay dùng
    chung là quyết định thương hiệu, lint không tự sửa."""
    shared_ok, decl_errs = _shared_ok_map(projects)
    errs.extend(decl_errs)
    by_org: dict = {}
    tokens: dict = {}
    for code, spec in projects.items():
        toks = _brand_tokens(spec)
        org = str((spec or {}).get("asa_org_id") or "").strip()
        if toks and org:
            tokens[code] = toks
            by_org.setdefault(org, []).append(code)
    if not any(len(v) > 1 for v in by_org.values()):
        return
    pf, pf_err = _read_cfg_json(root, "asa_portfolio.json")
    if not pf_err and not isinstance(pf, dict):
        pf, pf_err = {}, "config/asa_portfolio.json không phải một object"
    aliases: dict = {}
    for key in ("owner_brand_aliases", "sibling_brand_aliases"):
        block = pf.get(key) or {}
        if not isinstance(block, dict):
            pf_err = pf_err or f"`{key}` trong config/asa_portfolio.json không phải một object"
            continue
        for c, rx in block.items():
            if isinstance(rx, str) and rx.strip():
                aliases.setdefault(str(c), []).append(rx)

    def enabled(code: str) -> bool:
        return (root / "products" / code / Path(*SPECS_REL) / ASA_CONTROL_FILE).is_file()

    for org, codes in by_org.items():
        for i, a in enumerate(codes):
            for b in codes[i + 1:]:
                shared = sorted({t for x in tokens[a] for y in tokens[b] if (t := _token_overlap(x, y))})
                if not shared:
                    continue
                toks = ", ".join(f"`{t}`" for t in shared)
                head = f"{a} và {b} cùng org ASA {org}, brand token chồng nhau ({toks})."
                exempt = b in shared_ok.get(a, set()) or a in shared_ok.get(b, set())
                why = ""
                if exempt:
                    why = _shared_ok_raw(projects[a if b in shared_ok.get(a, set()) else b])[1]
                verdict: dict = {}
                if not pf_err:
                    verdict = {a: _f1_resolves(a, b, tokens, aliases), b: _f1_resolves(b, a, tokens, aliases)}
                on = [c for c in (a, b) if enabled(c)]
                if pf_err:
                    msg = (f"{head} Không kiểm được luật khớp dài nhất (F1): {pf_err}.")
                    if on and not exempt:
                        errs.append(("V13", a, msg + f" {', '.join(on)} đang bật ASA Autopilot — đọc lỗi = chặn."))
                    else:
                        warns.append(("V13", a, msg))
                    continue
                bad = [c for c in on if not verdict[c][0]]
                if bad:
                    detail = "; ".join(
                        f"{c} bật ASA Autopilot nhưng F1 KHÔNG tách được {b if c == a else a}: không có alias "
                        f"nào trong config/asa_portfolio.json (cũng không token riêng) dài hơn token chung "
                        f"`{verdict[c][1]}` → máy của {c} coi truy vấn brand của {b if c == a else a} là brand chủ"
                        for c in bad)
                    fix = (" Sửa: khai alias riêng dài hơn token chung cho app anh em trong config/asa_portfolio.json, "
                           f"hoặc người khai ngoại lệ `{SHARED_OK_KEY}` kèm `{SHARED_OK_WHY_KEY}` trong "
                           "config/projects.json.")
                    if exempt:
                        warns.append(("V13", bad[0], f"{head} {detail}. Đã khai ngoại lệ `{SHARED_OK_KEY}` "
                                                     f"(lý do: {why}) nên chỉ cảnh báo."))
                    else:
                        errs.append(("V13", bad[0], f"{head} {detail}.{fix}"))
                    continue
                if exempt:
                    continue  # người đã khai dùng chung là chủ ý, F1 không gây lỗi → im
                parts = []
                for c in (a, b):
                    other = b if c == a else a
                    ok, ev = verdict[c]
                    state = "đang bật ASA Autopilot" if c in on else "nếu bật ASA Autopilot"
                    parts.append(f"{c} {state}: F1 tách được {other} nhờ mẫu `{ev}`" if ok else
                                 f"{c} {state}: F1 KHÔNG tách được {other} (không có alias dài hơn `{ev}`) "
                                 "→ sẽ thành lỗi")
                warns.append(("V13", a, f"{head} {'; '.join(parts)}. Tách token riêng hay khai "
                                        f"`{SHARED_OK_KEY}` là quyết định thương hiệu — không tự sửa."))


def _num(x: float) -> str:
    """Số kiểu Việt: chấm ngăn nghìn, phẩy thập phân (≥ 100 thì bỏ phần lẻ)."""
    if abs(x) >= 100:
        return f"{x:,.0f}".replace(",", ".")
    return f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _to_float(v) -> float:
    try:
        return float(str(v).replace(",", "").strip() or 0)
    except ValueError:
        return 0.0


def _read_rows(path: Path) -> list:
    import csv
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def _as_list(raw) -> list:
    if raw is None:
        return []
    return list(raw) if isinstance(raw, (list, tuple)) else [raw]


def _load_control(path: Path, root: Path) -> tuple:
    """(control dạng object, None) hoặc (None, thông điệp lỗi)."""
    rel = path.relative_to(root).as_posix()
    try:
        control = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:  # noqa: BLE001
        return None, f"{rel} không đọc được ({exc})"
    if not isinstance(control, dict):
        return None, f"{rel} không phải một object"
    return control, None


def _ids(raw) -> set:
    """Tập id camp từ danh sách chuỗi / số / object có `campaign_id`, hoặc khoá của object."""
    if isinstance(raw, dict):
        return {str(k).strip() for k in raw if not str(k).startswith("_")}
    out = set()
    for x in _as_list(raw):
        if isinstance(x, dict):
            x = x.get("campaign_id")
        s = str(x or "").strip()
        if s:
            out.add(s)
    return out


def _v14_uac(root: Path, code: str, spec: dict, control_path: Path) -> list:
    """Camp ENABLED trong ảnh chụp cài đặt mới nhất, cùng app, có chi trong 28 ngày trước ảnh chụp, mà control
    chưa khai ở `campaigns` / `ignore` / `unmanaged_assign`."""
    from datetime import date, timedelta
    rel = control_path.relative_to(root).as_posix()
    control, cerr = _load_control(control_path, root)
    if cerr:
        return [("V14", code, f"{cerr} — không soát được camp chưa khai.")]
    declared = _ids(control.get("campaigns")) | _ids(control.get("ignore")) | _ids(control.get("unmanaged_assign"))
    accounts = []
    for a in [*_as_list(spec.get("google_ads_customer_id")), *_as_list(spec.get("google_ads_accounts")),
              *_as_list(control.get("accounts"))]:
        a = a.get("customer_id") if isinstance(a, dict) else a
        a = re.sub(r"\D", "", str(a or ""))
        if a and a not in accounts:
            accounts.append(a)
    apps = {str(spec.get(k)).strip() for k in ("play_package", "asc_app_id") if spec.get(k)}
    gdir = root / "products" / code / Path(*GADS_RAW_REL)
    if not gdir.is_dir() or not accounts:
        return [("V14", code, f"Bật UAC Autopilot nhưng chưa có ảnh chụp cài đặt camp (campaign_settings) — "
                              "không soát được camp có chi chưa khai.")]
    out: list = []
    seen_snap = False
    for acct in accounts:
        snaps = []
        for p in gdir.glob(f"google_ads_campaign_settings_{acct}_{code}_*.csv"):
            m = re.fullmatch(rf"google_ads_campaign_settings_{re.escape(acct)}_{re.escape(code)}_(\d{{4}}-\d{{2}}-\d{{2}})\.csv",
                             p.name)
            if m and p.is_file():
                snaps.append((m.group(1), p.stat().st_mtime, p))
        if not snaps:
            continue
        seen_snap = True
        snap_day, _mt, snap_path = max(snaps)
        # cửa sổ chi = [ngày ảnh chụp − 28, ngày ảnh chụp − 1] — cùng cách engine dựng cửa sổ facts
        lo = (date.fromisoformat(snap_day) - timedelta(days=V14_SPEND_DAYS)).isoformat()
        enabled_rows = {}
        currency = ""
        for r in _read_rows(snap_path):
            cid = str(r.get("campaign.id") or "").strip()
            app = str(r.get("campaign.appCampaignSetting.appId") or r.get("app_id") or "").strip()
            currency = currency or str(r.get("customer.currencyCode") or "").strip()
            if not cid or str(r.get("campaign.status") or "").strip().upper() != "ENABLED":
                continue
            if apps and app not in apps:
                continue  # camp của app khác — không phải việc của sản phẩm này
            enabled_rows[cid] = str(r.get("campaign.name") or "").strip()
        todo = {c: n for c, n in enabled_rows.items() if c not in declared}
        if not todo:
            continue
        # chi theo ngày: mỗi (ngày, camp) lấy từ file mới nhất (ngày cuối lớn hơn, rồi ghi sau)
        dailies = []
        for p in gdir.glob(f"google_ads_campaign_daily_{acct}_{code}_*.csv"):
            m = re.fullmatch(rf"google_ads_campaign_daily_{re.escape(acct)}_{re.escape(code)}_"
                             r"(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv", p.name)
            if m and p.is_file() and m.group(2) >= lo and m.group(1) < snap_day:
                dailies.append((m.group(2), p.stat().st_mtime, p))
        spend: dict = {}
        seen: set = set()
        for _end, _mt2, p in sorted(dailies, reverse=True):
            for r in _read_rows(p):
                cid = str(r.get("campaign.id") or "").strip()
                day = str(r.get("segments.date") or "").strip()[:10]
                if cid not in todo or not (lo <= day < snap_day) or (day, cid) in seen:
                    continue
                seen.add((day, cid))
                cost = r.get("metrics.costMicros", r.get("cost", r.get("spend", 0)))
                spend[cid] = spend.get(cid, 0.0) + _to_float(cost)
        for cid, name in sorted(todo.items()):
            if dailies and spend.get(cid, 0.0) <= 0:
                continue
            chi = (f"chi {_num(spend[cid])} {currency}".strip() + f" trong {V14_SPEND_DAYS} ngày trước ảnh chụp"
                   if dailies else "chưa đo được chi (thiếu campaign_daily phủ cửa sổ)")
            out.append((
                "V14", code,
                f"camp {cid} ({name or 'không tên'}) đang ENABLED ở ảnh chụp cài đặt {snap_day} (tài khoản {acct}), "
                f"{chi}, nhưng không nằm trong `campaigns` / `ignore` / `unmanaged_assign` của {rel} — máy không "
                "quy được tải của camp này về ô nào. Người khai camp vào một trong ba khoá (chỉ cảnh báo)."
            ))
    if not seen_snap:
        out.append(("V14", code, "Bật UAC Autopilot nhưng chưa có ảnh chụp cài đặt camp (campaign_settings) của "
                                 "tài khoản nào — không soát được camp có chi chưa khai."))
    return out


def _v14_asa(root: Path, code: str, spec: dict, control_path: Path) -> list:
    """Camp ASA có chi 28 ngày mà loại = UNKNOWN (không khai `campaigns[].type` / `campaign_types`, nhãn trống, tên không suy được)."""
    from datetime import date, timedelta
    rel = control_path.relative_to(root).as_posix()
    control, cerr = _load_control(control_path, root)
    if cerr:
        return [("V14", code, f"{cerr} — không soát được camp chưa phân loại.")]
    declared = set()
    for c in _as_list(control.get("campaigns")):
        if isinstance(c, dict) and str(c.get("type") or "").strip().upper() not in ("", "UNKNOWN"):
            declared.add(str(c.get("campaign_id") or "").strip())
    # control.campaign_types {campaign_id: loại} cũng là khai báo (engine: facts.control_campaign_types — khoá '_…' là chú
    # thích; UNKNOWN / ADVANTAGE / giá trị lạ bị bỏ, không bao giờ thành loại)
    ctypes = control.get("campaign_types")
    for k, v in (ctypes.items() if isinstance(ctypes, dict) else []):
        if not str(k).startswith("_") and str(v or "").strip().upper() in _ASA_CONTROL_CTYPES:
            declared.add(re.sub(r"\.0+$", "", str(k).strip()))
    scope = control.get("scope") if isinstance(control.get("scope"), dict) else {}
    only = _ids(scope.get("campaign_ids"))
    excl = _ids(scope.get("exclude_campaign_ids"))
    adam = str(spec.get("asa_adam_id") or "").strip()
    eng, _err = _read_cfg_json(root, "paid_ads_engines.json")
    tax = ((eng or {}).get("campaign_taxonomy") or {})
    markers = [str(m).lower() for _tier, m in (tax.get(code) or tax.get("_default") or []) if str(m).strip()]
    cdir = root / "products" / code / Path(*ASA_CLEANED_REL)
    files = []
    if cdir.is_dir():
        for p in cdir.glob(f"asa_campaign_daily_usd_{code}_*.csv"):
            m = re.fullmatch(rf"asa_campaign_daily_usd_{re.escape(code)}_(\d{{4}}-\d{{2}}-\d{{2}})_(\d{{4}}-\d{{2}}-\d{{2}})\.csv",
                             p.name)
            if m and p.is_file():
                files.append((m.group(2), p.stat().st_mtime, m.group(1), p))
    if not files:
        return [("V14", code, "Bật ASA Autopilot nhưng chưa có số chi theo camp (asa_campaign_daily_usd) — không "
                              "soát được camp chưa phân loại.")]
    hi = max(f[0] for f in files)
    lo = (date.fromisoformat(hi) - timedelta(days=V14_SPEND_DAYS - 1)).isoformat()
    spend: dict = {}
    last: dict = {}
    seen: set = set()
    for end, _mt, start, p in sorted(files, reverse=True):
        if end < lo or start > hi:
            continue
        for r in _read_rows(p):
            day = str(r.get("date") or "").strip()[:10]
            cid = str(r.get("campaignId") or "").strip()
            if not cid or not (lo <= day <= hi) or (day, cid) in seen:
                continue
            seen.add((day, cid))
            row_adam = str(r.get("adamId") or "").strip()
            if adam and row_adam and row_adam != adam:
                continue  # camp của app khác cùng org
            spend[cid] = spend.get(cid, 0.0) + _to_float(r.get("spend"))
            if cid not in last or day > last[cid][0]:
                last[cid] = (day, str(r.get("loai_campaign") or "").strip(), str(r.get("campaignName") or "").strip())
    out: list = []
    for cid in sorted(spend):
        if spend[cid] <= 0 or cid in declared or cid in excl or (only and cid not in only):
            continue
        _day, label, name = last[cid]
        if label.lower() not in _ASA_UNCLASSIFIED:
            continue
        if any(m in name.lower() for m in markers):
            continue
        out.append((
            "V14", code,
            f"camp ASA {cid} ({name or 'không tên'}) chi {_num(spend[cid])} USD trong {V14_SPEND_DAYS} ngày tới {hi} "
            f"nhưng loại = UNKNOWN (không khai `campaigns[].type` / `campaign_types` trong {rel}, nhãn loại trong file "
            "trống / Other, tên không chứa cụm nào của config/paid_ads_engines.json) — máy không đụng camp này (không "
            "tăng, không giảm, không dừng — kể cả phanh; chỉ cảnh báo CHUA_PHAN_LOAI cho người) và không mở camp mới ở "
            "thị trường đó, trừ khi engine suy được loại từ cấu trúc snapshot (lint không soát bậc này). Người khai "
            "`campaigns[].type` hoặc `control.campaign_types` theo campaign id (chỉ cảnh báo)."
        ))
    return out


def _v15_copy_policy(projects: dict, root: Path, warns: list) -> None:
    """V15 (chỉ CẢNH BÁO, structure R4) — control UAC có ô bật `structure.allow_test` / `allow_create` mà chưa khai
    `copy_policy`: cổng chữ từ chối mọi dòng (GATE_SETUP) nên yêu cầu TEST bị từ chối ngay, lệnh tạo thành việc tay —
    khai báo không khớp hành vi thật. Lộ ra lúc lint, không đợi tới khi có thư TEST."""
    for code in projects:
        p = root / "products" / code / Path(*SPECS_REL) / UAC_CONTROL_FILE
        if not p.is_file():
            continue
        try:
            ctl = json.loads(p.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError) as e:
            warns.append(("V15", code, f"không đọc được control UAC ({type(e).__name__}) — không soát được copy_policy."))
            continue
        if not isinstance(ctl, dict) or ctl.get("copy_policy") is not None:
            continue
        cells = ctl.get("cells")
        rows = list(cells.values()) if isinstance(cells, dict) else (cells if isinstance(cells, list) else [])
        on = sorted(str(c.get("cell") or "?") for c in rows if isinstance(c, dict)
                    and isinstance(c.get("structure"), dict)
                    and (c["structure"].get("allow_test") is True or c["structure"].get("allow_create") is True))
        if on:
            warns.append(("V15", code, f"ô {', '.join(on)} bật allow_test / allow_create nhưng control UAC chưa khai "
                                       "`copy_policy` — máy không viết được chữ (TEST bị từ chối ngay, lệnh tạo thành "
                                       "việc tay). Người khai `copy_policy` (anchor_terms, banned_terms, "
                                       "number_whitelist, brand_terms) hoặc đặt allow_test / allow_create = false."))


def _v14_unlisted(projects: dict, root: Path, warns: list) -> None:
    """V14 — sản phẩm bật autopilot (có file control): camp có chi mà control chưa nói gì về nó. Chỉ cảnh báo."""
    for code, spec in projects.items():
        specs = root / "products" / code / Path(*SPECS_REL)
        uac = specs / UAC_CONTROL_FILE
        if uac.is_file():
            warns.extend(_v14_uac(root, code, spec or {}, uac))
        asa = specs / ASA_CONTROL_FILE
        if asa.is_file():
            warns.extend(_v14_asa(root, code, spec or {}, asa))


def lint(projects_cfg: dict, taxonomy_cfg: dict, markets_cfg: dict,
         scopes_cfg: dict | None = None, root: Path | None = None,
         caps_cfg: dict | None = None, portfolio_cfg: dict | None = None,
         keyword_cfg: dict | None = None, warns: list | None = None) -> list:
    """Trả danh sách lỗi dạng (mã_kiểm, mã_dự_án, thông điệp). Rỗng = đạt.

    `warns` (tuỳ chọn): danh sách nhận CẢNH BÁO cùng dạng — không chặn, không tính vào mã thoát (V13 phần cảnh báo,
    V14). Không truyền thì cảnh báo bị bỏ."""
    errs: list = []
    if warns is None:
        warns = []
    projects = projects_cfg.get("projects") or {}
    dims = taxonomy_cfg.get("dimensions") or {}
    market_codes = {str(m.get("code", "")).upper() for m in (markets_cfg.get("markets") or []) if m.get("code")}

    if not projects:
        errs.append(("V0", "-", "config/projects.json không khai dự án nào."))
        return errs

    # V3 — sản phẩm focus phải tồn tại và đang hoạt động
    focus = projects_cfg.get("focus_project") or projects_cfg.get("default_project")
    if not focus:
        errs.append(("V3", "-", "Thiếu `focus_project` trong config/projects.json (sản phẩm mặc định của phiên)."))
    elif focus not in projects:
        errs.append(("V3", str(focus), f"`focus_project` trỏ mã chưa khai. Mã hợp lệ: {', '.join(sorted(projects))}."))
    elif not projects[focus].get("active"):
        errs.append(("V3", focus, "`focus_project` trỏ sản phẩm đang `active: false` — đặt focus vào sản phẩm đang vận hành."))
    legacy = projects_cfg.get("default_project")
    if focus and legacy and legacy != focus:
        errs.append(("V3", str(legacy), f"`default_project` ({legacy}) khác `focus_project` ({focus}) — hai trường phải trỏ cùng một mã."))

    seen_unique: dict = {}
    for code, spec in projects.items():
        spec = spec or {}
        name = spec.get("name") or code

        # V7 — dạng mã + va chạm mã thị trường
        if not CODE_RE.match(code):
            errs.append(("V7", code, "Mã dự án phải là 2–4 ký tự IN HOA/chữ số, bắt đầu bằng chữ cái."))
        if code.upper() in market_codes:
            errs.append((
                "V7", code,
                f"Mã dự án trùng mã thị trường '{code}' trong config/markets.json. "
                "Mã nằm giữa gạch dưới trùng khuôn tên file theo thị trường nên cổng agnostic buộc "
                "phải bỏ qua chính mã này — đổi mã dự án (ví dụ thêm 1 ký tự)."
            ))

        # V1 + V2 — phân loại
        tax = spec.get("taxonomy")
        if tax is None:
            if spec.get("active"):
                errs.append(("V1", code, f"'{name}' đang hoạt động nhưng chưa khai `taxonomy`."))
        else:
            if not isinstance(tax, dict):
                errs.append(("V1", code, "`taxonomy` phải là một object."))
                tax = {}
            for dim, dspec in dims.items():
                val = str(tax.get(dim) or "").strip()
                if not val:
                    if dspec.get("required") and spec.get("active"):
                        errs.append(("V1", code, f"'{name}' thiếu chiều phân loại bắt buộc `{dim}`."))
                    continue
                allowed = dspec.get("values") or {}
                if val not in allowed:
                    errs.append((
                        "V1", code,
                        f"`{dim}` = '{val}' không có trong từ điển. Hợp lệ: {', '.join(sorted(allowed))} "
                        "(thêm giá trị mới vào config/taxonomy.json nếu đúng là loại mới)."
                    ))
            for dim in tax:
                if dim.startswith("_"):
                    continue
                if dim not in dims:
                    errs.append(("V2", code, f"Chiều phân loại '{dim}' chưa khai trong config/taxonomy.json (gõ sai tên?)."))

        # V5 — binding không được trùng giữa hai sản phẩm
        for field in UNIQUE_FIELDS:
            val = spec.get(field)
            if not val:
                continue
            key = (field, str(val).strip().lower())
            if key in seen_unique:
                other = seen_unique[key]
                errs.append((
                    "V5", code,
                    f"'{field}' = '{val}' TRÙNG với dự án {other}. Gần như chắc chắn là copy-paste khi khai "
                    "sản phẩm mới — hai sản phẩm cùng nguồn số thì báo cáo của chúng sẽ giống nhau mà "
                    "không có cảnh báo nào."
                ))
            else:
                seen_unique[key] = code

        # V6 — chuỗi nhận diện campaign chồng nhau
        for sub in spec.get("campaign_name_substrings") or []:
            s = str(sub).strip().lower()
            if not s:
                errs.append(("V6", code, "`campaign_name_substrings` có phần tử rỗng."))
                continue
            for other, ospec in projects.items():
                if other == code:
                    continue
                for osub in (ospec or {}).get("campaign_name_substrings") or []:
                    o = str(osub).strip().lower()
                    if o and o != s and (s in o or o in s):
                        pair = tuple(sorted([f"{code}:{s}", f"{other}:{o}"]))
                        msg = (
                            f"Chuỗi nhận diện campaign chồng nhau: {pair[0]} ⊂/⊃ {pair[1]}. "
                            "Bộ phân loại phải khớp chuỗi DÀI NHẤT trước, nếu không chi phí bị gán sai sản phẩm."
                        )
                        if ("V6", code, msg) not in errs and ("V6", other, msg) not in errs:
                            errs.append(("V6", code, msg))

    # V8 — nối nguồn thì phải khai đủ tham số phân tích của nguồn đó
    if root is not None and caps_cfg:
        for cap, spec in (caps_cfg.get("requirements") or {}).items():
            trigger = spec.get("trigger_field")
            if not trigger:
                continue
            for code, pspec in projects.items():
                pspec = pspec or {}
                if not pspec.get("active") or not pspec.get(trigger):
                    continue
                for field in spec.get("also_required_fields") or []:
                    if not pspec.get(field):
                        errs.append((
                            "V8", code,
                            f"Đã nối {spec.get('label', cap)} (có `{trigger}`) nhưng thiếu `{field}` "
                            f"trong config/projects.json. {spec.get('why', '')}".strip()
                        ))
                for cfg_name in spec.get("config_blocks") or []:
                    path = root / "config" / cfg_name
                    if not path.exists():
                        errs.append(("V8", code, f"Thiếu file tham số config/{cfg_name} mà {spec.get('label', cap)} cần."))
                        continue
                    try:
                        payload = json.loads(path.read_text(encoding="utf-8-sig"))
                    except Exception as exc:
                        errs.append(("V8", code, f"Không đọc được config/{cfg_name}: {exc}"))
                        continue
                    has_own = isinstance(payload.get(code), dict) and payload.get(code)
                    has_default = isinstance(payload.get("_default"), dict) and payload.get("_default")
                    if not (has_own or has_default):
                        errs.append((
                            "V8", code,
                            f"Đã nối {spec.get('label', cap)} nhưng config/{cfg_name} chưa có khối cho '{code}' "
                            f"(cũng không có `_default`). {spec.get('why', '')}".strip()
                        ))
                # file khai báo RIÊNG sản phẩm phải có trong cây products/<MÃ>/ (đường dẫn tính từ gốc sản phẩm)
                for rel in spec.get("product_files") or []:
                    if not (root / "products" / code / rel).exists():
                        errs.append((
                            "V8", code,
                            f"Đã bật {spec.get('label', cap)} (có `{trigger}`) nhưng thiếu products/{code}/{rel}. "
                            f"{spec.get('why', '')}".strip()
                        ))

    # V12 — đặc tính cốt lõi (products/<MÃ>/product-info/ua-campaign-specs/product_core.json) phải ĐÚNG NỘI DUNG.
    #
    # V8 chỉ kiểm file CÓ (qua `product_files`). File có mà sai — mẫu bảo vệ nuốt tên đối thủ ("<đối thủ>
    # <ngôn ngữ> dictionary"), thị trường không có trong projects.json, chữ cấm mâu thuẫn chủ đề — thì engine chỉ
    # chạy SHADOW + chặn lệnh gỡ/giảm keyword, không ai thấy lý do nếu không mở báo cáo. Cổng này dùng CHÍNH hàm
    # kiểm của engine (autopilot_core.product_core.validate) để hai bên không trôi khỏi nhau. Kiểm mọi file đang
    # có, kể cả sản phẩm chưa bật autopilot (bật lên là dùng ngay).
    if root is not None:
        try:
            from autopilot_core import product_core as _pc  # noqa: WPS433
        except Exception as exc:  # noqa: BLE001
            errs.append(("V12", "-", f"không nạp được autopilot_core.product_core: {exc}"))
        else:
            portfolio, pw = _pc.load_portfolio(root)
            pf_err = [w[4:] for w in pw if w.startswith("ERR ")]
            for code in projects:
                path = _pc.core_path(code, root)
                if not path.exists():
                    continue  # thiếu file ở sản phẩm bật autopilot là việc của V8 (`product_files`)
                rel = path.relative_to(root).as_posix() if path.is_relative_to(root) else path.name
                if pf_err:
                    errs.append(("V12", code, f"{rel}: không kiểm được vì {pf_err[0]}"))
                    continue
                try:
                    raw = json.loads(path.read_text(encoding="utf-8-sig"))
                except Exception as exc:  # noqa: BLE001
                    errs.append(("V12", code, f"{rel} không đọc được: {exc}"))
                    continue
                v_errs, _warns = _pc.validate(raw, projects_cfg, portfolio, code)
                for m in v_errs:
                    errs.append(("V12", code, f"{rel}: {m} — engine chỉ chạy SHADOW tới khi sửa."))

    # V9 — hợp đồng chỉ số phải KHỚP tri thức của chính sản phẩm
    if root is not None:
        for code, spec in projects.items():
            spec = spec or {}
            if not spec.get("active"):
                continue
            mc = spec.get("metrics_contract")
            if not mc:
                errs.append((
                    "V9", code,
                    "Sản phẩm đang hoạt động nhưng chưa khai `metrics_contract` (revenue_scope, "
                    "cost_scope, order_definition, currency) trong config/projects.json → không "
                    "được đặt cạnh sản phẩm khác trong bảng so ngang danh mục. Sản phẩm chưa nối "
                    "nguồn doanh thu thì khai `{\"not_connected\": true, \"why\": \"…\"}` — nói rõ "
                    "là CHƯA CÓ, đừng bỏ trống (bỏ trống thì không ai biết là chưa nối hay quên khai)."
                ))
                continue
            if mc.get("not_connected"):
                # Sản phẩm đã bật nhưng chưa nối nguồn doanh thu/chi phí: hợp lệ, miễn là NÓI RÕ.
                # Không đòi 4 khoá — đòi thì người khai buộc phải bịa một phạm vi doanh thu cho app
                # chưa có số. Bộ cuộn danh mục thấy thiếu khoá nên tự xếp nó vào nhóm "chưa khai"
                # và cuộn riêng, không đặt cạnh sản phẩm khác.
                if not str(mc.get("why") or "").strip():
                    errs.append((
                        "V9", code,
                        "`metrics_contract.not_connected` phải kèm `why` (chưa nối nguồn nào, vì sao) — "
                        "không có lý do thì lần sau không ai biết đó là trạng thái tạm hay lỗi khai báo."
                    ))
                continue
            missing = [k for k in CONTRACT_KEYS if not mc.get(k)]
            if missing:
                errs.append(("V9", code, f"`metrics_contract` thiếu: {', '.join(missing)}."))
            kb_rel = mc.get("kb_source")
            if not kb_rel:
                errs.append((
                    "V9", code,
                    "`metrics_contract` chưa khai `kb_source` — thiếu nó thì không ai đối chiếu được "
                    "hợp đồng với tri thức, và hai bên trôi khỏi nhau mà không báo."
                ))
                continue
            kb_path = root / "products" / code / kb_rel
            if not kb_path.exists():
                kb_path = root / kb_rel
            if not kb_path.exists():
                errs.append(("V9", code, f"`kb_source` trỏ file không có: {kb_rel}."))
                continue
            text = kb_path.read_text(encoding="utf-8", errors="ignore")
            for key in CONTRACT_KEYS:
                val = str(mc.get(key) or "").strip()
                if not val:
                    continue
                if f"{key}={val}" not in text:
                    errs.append((
                        "V9", code,
                        f"Tri thức {kb_rel} không có dòng máy-đọc `{key}={val}` khớp `metrics_contract`. "
                        "Hai nguồn nói khác nhau thì báo cáo một sản phẩm và bảng so ngang danh mục ra hai "
                        "con số, cái nào cũng 'đúng' theo nguồn của nó — đã xảy ra 21/08/2026 với phạm vi "
                        "doanh thu (hợp đồng gồm Web, tri thức ghi loại cả Admob và Web)."
                    ))

    # V10 — phạm vi đã khai phải phân giải ra CỘT SỐ cụ thể (đối chiếu CHỮ với SỐ).
    #
    # Vì sao tách khỏi V9: V9 chỉ so chữ với chữ (hợp đồng ↔ tri thức). Cả hai bên cùng ghi
    # `revenue_scope=transfer-only` là V9 xanh — nhưng không cổng nào nói chuỗi đó cộng những
    # cột nào. Bảng danh mục vì thế cộng thẳng cột tổng suốt một thời gian: kỳ 2026-06 của sản
    # phẩm đang vận hành in doanh thu 1.494.997.285 thay vì 950.351.946 (+57,31%) và chi phí
    # 413.256.513 thay vì 278.502.061 (+48,39%). V10 buộc mỗi chuỗi phạm vi phải trỏ tới một danh sách cột thật,
    # và tập mảnh đọc ra TỪ CHUỖI phải trùng tập mảnh khai cộng.
    if portfolio_cfg is not None:
        scope_keys = [k for k in (portfolio_cfg.get("scope_components") or {})
                      if scope_table(portfolio_cfg, k)]
        for code, spec in projects.items():
            spec = spec or {}
            if not spec.get("active"):
                continue
            mc = spec.get("metrics_contract") or {}
            if not mc or mc.get("not_connected"):
                continue  # chưa nối nguồn: V9 đã lo, không đòi phạm vi
            for key in scope_keys:
                val = str(mc.get(key) or "").strip()
                if not val:
                    continue  # thiếu khoá là việc của V9
                for msg in check_scope_declaration(portfolio_cfg, key, val):
                    errs.append(("V10", code, msg))

    # V11 — hai sổ về cùng một danh mục phải nói giống nhau.
    #
    # `config/keyword_taxonomy.json → portfolio_categories` là sổ THỨ HAI: nó quyết định sản
    # phẩm nào rơi vào nhóm ngôn ngữ / nhóm đội ngũ nào của báo cáo danh mục
    # (scripts/ua_portfolio/common.py `lang_groups()`/`team_of_product()`,
    # scripts/asa_category_sov.py). Sản phẩm KHÔNG có mặt trong bảng thì bị BỎ khỏi phép gộp,
    # KHÔNG lỗi, KHÔNG cảnh báo — đo thật trên hai lát giả MA+PA mỗi lát 100 user: ngăn "cả
    # danh mục" ra 200 còn tổng các nhóm ngôn ngữ chỉ ra 100, mà chiều đội ngũ trên CÙNG trang
    # lại cộng đủ. `gate.py` có bất biến cộng nhưng chỉ cho CHI theo kênh, nên đây là ô mù.
    # Đây cũng là chỗ duy nhất trong repo đối chiếu bảng này với `config/projects.json`.
    if keyword_cfg is not None:
        pc = keyword_cfg.get("portfolio_categories") or {}
        lang_groups = pc.get("language_groups") or {}
        team_groups = pc.get("team_groups") or {}
        lang_map = _language_group_map(keyword_cfg)
        if not lang_groups or not team_groups:
            errs.append((
                "V11", "-",
                f"config/{KEYWORD_TAXONOMY_REL} thiếu `portfolio_categories.language_groups` "
                "hoặc `team_groups` — báo cáo danh mục mất luôn trục ngôn ngữ/đội ngũ mà không "
                "có lỗi nào bật lên."
            ))
        elif not lang_map:
            errs.append((
                "V11", "-",
                f"`portfolio_categories._doc_language_groups` trong config/{KEYWORD_TAXONOMY_REL} "
                "không còn câu ánh xạ dạng `ja→JA` — cổng này ĐỌC luật từ đó, mất câu là mất luật."
            ))
        else:
            lang_where = _group_membership(lang_groups)
            team_where = _group_membership(team_groups)
            for code, spec in projects.items():
                spec = spec or {}
                if not spec.get("active"):
                    # Sản phẩm chưa bật không vào báo cáo danh mục (ua_weekly/common.py chỉ dựng
                    # lát cho active) ⇒ không đòi nó phải có nhóm.
                    continue
                name = spec.get("name") or code
                teams = team_where.get(code.upper(), [])
                if len(teams) != 1:
                    errs.append((
                        "V11", code,
                        f"'{name}' đang hoạt động nhưng thuộc {len(teams)} nhóm của "
                        f"`portfolio_categories.team_groups` ({', '.join(teams) or 'không nhóm nào'}) — "
                        "phải đúng MỘT. Không nhóm nào = số của sản phẩm này biến mất khỏi phép gộp "
                        "theo đội ngũ; hai nhóm = cùng một số cộng hai lần."
                    ))
                langs = lang_where.get(code.upper(), [])
                if len(langs) != 1:
                    errs.append((
                        "V11", code,
                        f"'{name}' đang hoạt động nhưng thuộc {len(langs)} nhóm của "
                        f"`portfolio_categories.language_groups` ({', '.join(langs) or 'không nhóm nào'}) — "
                        "phải đúng MỘT. Không nhóm nào = ngăn 'cả danh mục' cộng đủ còn tổng các "
                        "nhóm ngôn ngữ hụt đúng phần của sản phẩm này, không cổng nào kêu."
                    ))
                    continue
                declared = str((spec.get("taxonomy") or {}).get("language") or "").strip().lower()
                if not declared:
                    continue  # thiếu chiều bắt buộc là việc của V1, đừng báo hai lần
                want = lang_map.get(declared)
                if want is None:
                    errs.append((
                        "V11", code,
                        f"`taxonomy.language` = '{declared}' chưa có ánh xạ nhóm trong "
                        f"`_doc_language_groups` (config/{KEYWORD_TAXONOMY_REL}), nhưng '{name}' lại "
                        f"đang được xếp vào nhóm '{langs[0]}'. Khai luật ánh xạ trước, rồi mới xếp nhóm."
                    ))
                elif langs[0] != want:
                    errs.append((
                        "V11", code,
                        f"Hai sổ nói khác nhau: config/projects.json khai `taxonomy.language` = "
                        f"'{declared}' (⇒ nhóm '{want}') nhưng config/{KEYWORD_TAXONOMY_REL} xếp "
                        f"'{name}' vào nhóm '{langs[0]}'. Báo cáo danh mục đi theo bảng nhóm, nên số "
                        "của sản phẩm này sẽ nằm dưới nhãn ngôn ngữ sai."
                    ))

    # V4 — sản phẩm đang hoạt động phải có thư mục làm việc (chỉ khi đã dời sang bố cục mới)
    if root is not None and scopes_cfg is not None:
        migrated = scopes_cfg.get("migrated") or {}
        for code, spec in projects.items():
            if not (spec or {}).get("active"):
                continue
            for area in AREAS_REQUIRED:
                if not migrated.get(area):
                    continue
                d = root / "products" / code / area
                if not d.is_dir():
                    errs.append((
                        "V4", code,
                        f"Vùng '{area}' đã khai là ĐÃ DỜI nhưng không thấy {d.relative_to(root).as_posix()} — "
                        "chạy `python scripts/product_init.py " + code + "`."
                    ))

    # V5 — file tri thức mà agent khai là BẮT BUỘC đọc trước phải có thật
    if root is not None and scopes_cfg is not None and (scopes_cfg.get("migrated") or {}).get("knowledge-base"):
        for code, spec in projects.items():
            if not (spec or {}).get("active"):
                continue
            missing = [rel for rel in KB_FILES_REQUIRED
                       if not (root / "products" / code / rel).is_file()]
            if missing:
                errs.append((
                    "V5", code,
                    "thiếu file tri thức BẮT BUỘC: " + ", ".join(missing)
                    + " — gieo khung từ `templates/product-seed/knowledge-base/data-notes/`. "
                      "Thiếu thì agent fan-out hoặc bỏ qua mệnh lệnh đọc-trước, hoặc đọc nhầm "
                      "file của sản phẩm khác."
                ))

    # V13 — brand token của hai sản phẩm cùng org Apple Search Ads bằng nhau / chồng nhau theo ranh giới từ.
    #
    # Token trùng làm writer + guard ASA coi brand chủ là brand app anh em (từ chối tạo keyword brand của chính
    # mình) hoặc ngược lại (bid lên brand của app anh em). Luật khớp dài nhất F1 gỡ được khi app anh em có alias dài
    # hơn token chung trong config/asa_portfolio.json → chỉ CẢNH BÁO; sản phẩm có file control ASA mà F1 không tách
    # được → LỖI. Đổi token là quyết định thương hiệu (≥ 6 nơi ngoài Autopilot đọc `brand_tokens`), lint không sửa.
    if root is not None:
        _v13_brand_tokens(projects, root, errs, warns)

    # V14 — sản phẩm bật autopilot: camp có chi mà control chưa nói gì (UAC: không ở `campaigns` / `ignore` /
    # `unmanaged_assign`; ASA: loại = UNKNOWN). Một camp như vậy làm máy không quy được tải về ô / chỉ được giảm —
    # CẢNH BÁO, không chặn (dữ liệu chi có trễ, và khai camp là việc của người).
    if root is not None:
        _v14_unlisted(projects, root, warns)

    # V15 — control UAC bật allow_test / allow_create mà chưa khai copy_policy (structure R4). CẢNH BÁO, không chặn.
    if root is not None and warns is not None:
        _v15_copy_policy(projects, root, warns)
    return errs


def _selftest() -> int:
    """Ca thử trên dữ liệu giả — không đọc file thật."""
    tax = {"dimensions": {
        "language": {"required": True, "values": {"ja": {}, "ko": {}}},
        "line": {"required": True, "values": {"dictionary": {}, "course": {}}},
    }}
    markets = {"markets": [{"code": "HK"}, {"code": "JP"}]}
    # Hợp đồng chỉ số hợp lệ dùng cho mọi ca thử khác (để V9 không bắt kèm): lấy hợp đồng THẬT
    # của một sản phẩm đang hoạt động, chỉ đổi `kb_source` thành đường dẫn từ gốc repo (ca thử
    # dùng mã giả nên không có thư mục products/<mã giả>/).
    from registry import project as _proj, project_codes as _pcodes
    real = next((c for c in _pcodes(active_only=True)
                 if (_proj(c).get("metrics_contract") or {}).get("kb_source")), None)
    real_mc = None
    if real:
        real_mc = dict(_proj(real)["metrics_contract"])
        real_mc["kb_source"] = f"products/{real}/{real_mc['kb_source']}"
    base = {"name": "A", "active": True, "taxonomy": {"language": "ja", "line": "dictionary"}}
    if real_mc:
        base["metrics_contract"] = dict(real_mc)
    # yêu cầu năng lực giả: nối GA4 thì phải khai dự án tính tiền + một khối tham số
    caps = {"requirements": {"ga4": {"label": "GA4", "trigger_field": "ga4_dataset",
                                     "also_required_fields": ["ga4_billing_project"],
                                     "config_blocks": ["__khong_ton_tai__.json"], "why": ""},
                             "file_rieng": {"label": "File riêng", "trigger_field": "__co_bat_file_rieng__",
                                            "product_files": ["__khong_ton_tai__/khai-bao.json"], "why": ""}}}

    cases = [
        ("mọi thứ đúng → không lỗi",
         {"focus_project": "AA", "default_project": "AA", "projects": {"AA": dict(base)}}, []),
        ("thiếu chiều bắt buộc",
         {"focus_project": "AA", "projects": {"AA": {**base, "taxonomy": {"language": "ja"}}}}, ["V1"]),
        ("giá trị phân loại lạ",
         {"focus_project": "AA", "projects": {"AA": {**base, "taxonomy": {"language": "xx", "line": "course"}}}}, ["V1"]),
        ("gõ sai tên chiều",
         {"focus_project": "AA", "projects": {"AA": {**base, "taxonomy": {"language": "ja", "line": "course", "linee": "x"}}}}, ["V2"]),
        ("focus trỏ sản phẩm không hoạt động",
         {"focus_project": "BB", "projects": {"BB": {**base, "active": False}}}, ["V3"]),
        ("binding trùng giữa 2 sản phẩm",
         {"focus_project": "AA", "projects": {"AA": {**base, "asc_app_id": "111"},
                                              "BB": {**base, "active": False, "asc_app_id": "111"}}}, ["V5"]),
        ("chuỗi campaign chồng nhau",
         {"focus_project": "AA", "projects": {"AA": {**base, "campaign_name_substrings": ["nhanhieu"]},
                                              "BB": {**base, "active": False, "campaign_name_substrings": ["nhanhieu pro"]}}}, ["V6"]),
        ("mã dự án trùng mã thị trường",
         {"focus_project": "HK", "projects": {"HK": dict(base)}}, ["V7"]),
        ("mã dự án sai dạng (chữ thường)",
         {"focus_project": "aa", "projects": {"aa": dict(base)}}, ["V7"]),
        ("nối GA4 nhưng thiếu dự án tính tiền + khối tham số",
         {"focus_project": "AA", "projects": {"AA": {**base, "ga4_dataset": "p.d"}}}, ["V8"]),
        ("chưa nối GA4 thì không đòi khối tham số",
         {"focus_project": "AA", "projects": {"AA": dict(base)}}, []),
        ("bật năng lực mà thiếu file khai báo riêng của sản phẩm",
         {"focus_project": "QZ", "projects": {"QZ": {**base, "__co_bat_file_rieng__": True}}}, ["V8"]),
        ("thiếu hợp đồng chỉ số ⇒ không được so ngang",
         {"focus_project": "AA", "projects": {"AA": {k: v for k, v in base.items() if k != "metrics_contract"}}},
         ["V9"] if real_mc else []),
        ("hợp đồng lệch tri thức (giá trị không có dòng máy-đọc) — V10 bắt kèm vì phạm vi cũng không phân giải được",
         {"focus_project": "AA", "projects": {"AA": {**base, "metrics_contract": {**(real_mc or {}), "revenue_scope": "khac-hoan-toan"}}}},
         ["V9", "V10"] if real_mc else []),
        ("asa_org_id trùng là HỢP LỆ (cùng tài khoản)",
         {"focus_project": "AA", "projects": {"AA": {**base, "asa_org_id": "1"},
                                              "BB": {**base, "active": False, "asa_org_id": "1"}}}, []),
    ]
    root = Path(__file__).resolve().parent.parent
    pf = _load(root, PORTFOLIO_CONTRACT_REL)  # hợp đồng so ngang THẬT — V10 cần bảng cấu phần

    fails = []
    for label, cfg, expect in cases:
        # V12 đọc product_core.json thật dưới products/<mã giả>/ — mã giả trùng mã thật thì kết quả phụ thuộc
        # file thật; V12 có bộ ca riêng trên gốc tạm ở dưới, nên ở đây bỏ khỏi phép so.
        got = sorted({c for c, _, _ in lint(cfg, tax, markets, {}, root, caps, pf)} - {"V12"})
        if not real_mc:
            got = [x for x in got if x not in ("V9", "V10")]  # registry chưa có hợp đồng thật để dựng ca thử
        want = sorted(set(expect))
        if got != want:
            fails.append(f"{label}: bắt {got or '—'}, chờ {want or '—'}")

    # V10 — ca thử riêng cho cổng CHỮ ↔ SỐ. Chỉ soi mã V10 (V9 có bắt kèm hay không không quan
    # trọng ở đây): điều cần chứng minh là chuỗi phạm vi phải trỏ ra được cột số thật.
    def _pf(mutate):
        cfg = json.loads(json.dumps(pf))
        mutate(cfg)
        return cfg

    # Phạm vi mà sản phẩm thật đang khai — KHÔNG gõ cứng một chuỗi cụ thể. Ca thử bẻ đúng cái
    # phạm vi mà hợp đồng thật đang trỏ tới; gõ cứng "transfer-only" thì ngày sản phẩm đó đổi
    # sang phạm vi khác, hai ca dưới bẻ nhầm một mục không ai dùng và im lặng báo xanh (đã xảy
    # ra 26/08/2026 khi cả danh mục chuyển sang `all`).
    real_scope = str((real_mc or {}).get("revenue_scope") or "")

    def _bia_ra(c):
        c["scope_components"]["revenue_scope"]["values"].pop(real_scope, None)

    def _lech_manh(c):
        vals = c["scope_components"]["revenue_scope"]["values"][real_scope]
        every = list((c["scope_components"]["revenue_scope"].get("_parts") or {}))
        cur = list(vals.get("parts") or [])
        # Bẻ cho tập mảnh KHAI CỘNG lệch khỏi tập mảnh đọc ra TỪ CHUỖI — chữ nói một đằng, số
        # cộng một nẻo. Phạm vi nhiều mảnh thì bớt một; phạm vi một mảnh thì thêm một mảnh khác
        # (bớt sẽ ra rỗng, mà rỗng lại rơi về đúng tập cũ nên ca thử tự vô hiệu hoá).
        vals["parts"] = cur[:-1] if len(cur) > 1 else cur + [x for x in every if x not in cur][:1]

    def _tro_cot_tong(c):
        c["scope_components"]["revenue_scope"]["_parts"]["transfer"] = [
            c["scope_components"]["revenue_scope"]["_total_column"]]

    def _khong_khai(c):
        c.pop("scope_components", None)

    ok_cfg = {"focus_project": "AA", "projects": {"AA": dict(base)}}
    bia_cfg = {"focus_project": "AA", "projects": {"AA": {
        **base, "metrics_contract": {**(real_mc or {}), "revenue_scope": "phamvi-bia-ra"}}}}
    pf_cases = [
        ("V10: hợp đồng thật + phạm vi thật ⇒ sạch", ok_cfg, pf, False),
        ("V10: phạm vi sản phẩm khai BỊA RA ⇒ bắt", bia_cfg, pf, True),
        ("V10: phạm vi biến mất khỏi bảng cấu phần ⇒ bắt", ok_cfg, _pf(_bia_ra), True),
        ("V10: chuỗi nói một mảnh, khai cộng hai mảnh ⇒ bắt", ok_cfg, _pf(_lech_manh), True),
        ("V10: mảnh trỏ vào CỘT TỔNG ⇒ bắt", ok_cfg, _pf(_tro_cot_tong), True),
        ("V10: hợp đồng không khai bảng cấu phần ⇒ không kiểm được, bỏ qua", ok_cfg, _pf(_khong_khai), False),
    ]
    for label, cfg, pfc, want_hit in pf_cases:
        if not real_mc:
            continue  # registry chưa có hợp đồng thật để dựng ca thử
        hit = any(c == "V10" for c, _, _ in lint(cfg, tax, markets, {}, root, caps, pfc))
        if hit != want_hit:
            fails.append(f"{label}: bắt V10 = {hit}, chờ {want_hit}")

    # V11 — ca thử cho cổng "hai sổ nói giống nhau". Phải dùng KHAI BÁO THẬT (cả
    # config/projects.json lẫn config/keyword_taxonomy.json) vì cổng khớp theo MÃ sản phẩm;
    # mã giả AA/BB không có trong bảng nhóm nên không chứng minh được gì. Bản keyword_taxonomy
    # bị bẻ chỉ tồn tại trong bộ nhớ — KHÔNG ghi đè file thật.
    real_projects = _load(root, "projects.json")
    real_kw = _load(root, KEYWORD_TAXONOMY_REL)
    real_tax = _load(root, "taxonomy.json")
    real_markets = _load(root, "markets.json")
    active_codes = [c for c, s in (real_projects.get("projects") or {}).items() if (s or {}).get("active")]
    victim = active_codes[0] if active_codes else None

    def _kw(mutate):
        cfg = json.loads(json.dumps(real_kw))
        mutate(cfg["portfolio_categories"])
        return cfg

    def _drop_lang(pc):
        for g in pc["language_groups"].values():
            g["apps"] = [a for a in g["apps"] if a != victim]

    def _drop_team(pc):
        for g in pc["team_groups"].values():
            if isinstance(g, dict) and "apps" in g:
                g["apps"] = [a for a in g["apps"] if a != victim]

    def _sai_nhom(pc):
        _drop_lang(pc)
        wrong = next(g for g, spec in pc["language_groups"].items()
                     if _language_group_map(real_kw).get(
                         str(((real_projects["projects"][victim].get("taxonomy")) or {}).get("language") or "").lower()) != g)
        pc["language_groups"][wrong]["apps"].append(victim)

    def _nhom_doi(pc):
        for g, spec in pc["language_groups"].items():
            if victim not in spec["apps"]:
                spec["apps"].append(victim)
                break

    def _mat_luat(pc):
        pc["_doc_language_groups"] = "câu mô tả không còn dấu mũi tên ánh xạ nào"

    kw_cases = [
        ("V11: hai sổ khớp trên cây thật ⇒ sạch", real_kw, False),
        (f"V11: bảng nhóm ngôn ngữ thiếu {victim} (đang hoạt động) ⇒ bắt", _kw(_drop_lang), True),
        (f"V11: bảng nhóm đội ngũ thiếu {victim} ⇒ bắt", _kw(_drop_team), True),
        (f"V11: {victim} bị xếp sai nhóm ngôn ngữ ⇒ bắt", _kw(_sai_nhom), True),
        (f"V11: {victim} nằm ở HAI nhóm ngôn ngữ ⇒ bắt", _kw(_nhom_doi), True),
        ("V11: mất câu ánh xạ trong `_doc_language_groups` ⇒ bắt", _kw(_mat_luat), True),
    ]
    for label, kwc, want_hit in kw_cases:
        if victim is None:
            continue  # chưa có sản phẩm nào hoạt động thì không có gì để kiểm
        hit = any(c == "V11" for c, _, _ in
                  lint(real_projects, real_tax, real_markets, {}, None, None, None, kwc))
        if hit != want_hit:
            fails.append(f"{label}: bắt V11 = {hit}, chờ {want_hit}")

    # V12 — nội dung product_core.json, trên GỐC TẠM (sản phẩm giả ZZ, không đụng file thật).
    import tempfile
    from autopilot_core import product_core as _pc

    def _v12(core: object, portfolio: object = None, write_core: bool = True) -> list:
        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            (troot / "config").mkdir()
            pfd = portfolio if portfolio is not None else {
                "owner_brand_aliases": {"ZZ": "zeebrand"}, "rival_brand_terms": r"rivalapp|\brivo\b"}
            (troot / "config" / "asa_portfolio.json").write_text(
                pfd if isinstance(pfd, str) else json.dumps(pfd), encoding="utf-8")
            if write_core:
                p = _pc.core_path("ZZ", troot)
                p.parent.mkdir(parents=True)
                p.write_text(core if isinstance(core, str) else json.dumps(core, ensure_ascii=False), encoding="utf-8")
            cfg = {"focus_project": "ZZ", "projects": {"ZZ": {**base, "markets": ["M1", "M2"]}}}
            return [m for c, _, m in lint(cfg, tax, markets, {}, troot, None, None) if c == "V12"]

    good = _pc._good_core()
    rival_pat = json.loads(json.dumps(good))
    rival_pat["protected_keywords"][0]["pattern"] = "rivalapp|moonish dictionary"
    owner_pat = json.loads(json.dumps(good))
    owner_pat["protected_keywords"][0]["pattern"] = "zeebrand"
    bad_mk = json.loads(json.dumps(good))
    bad_mk["protected_keywords"][0]["markets"] = ["M1", "M7"]
    v12_cases = [
        ("V12: product_core đúng ⇒ sạch", good, None, True, False),
        ("V12: không có file ⇒ để V8 lo, V12 im", None, None, False, False),
        ("V12: product khác mã (chép của sản phẩm khác) ⇒ bắt", {**good, "product": "YY"}, None, True, True),
        # tên đối thủ khớp mẫu chỉ là CẢNH BÁO: lúc chạy đã tự trừ khỏi bảo vệ (product_core.validate)
        ("V12: mẫu bảo vệ khớp tên đối thủ ⇒ chỉ cảnh báo, không bắt", rival_pat, None, True, False),
        ("V12: mẫu bảo vệ trúng brand chủ ⇒ bắt", owner_pat, None, True, True),
        ("V12: thị trường ngoài projects.json ⇒ bắt", bad_mk, None, True, True),
        ("V12: JSON hỏng ⇒ bắt", "{ hỏng", None, True, True),
        ("V12: asa_portfolio hỏng ⇒ bắt (không kiểm được tên đối thủ)", good, "{x", True, True),
    ]
    for label, core, pfd, wc, want_hit in v12_cases:
        got_v12 = _v12(core, pfd, wc)
        if bool(got_v12) != want_hit:
            fails.append(f"{label}: bắt V12 = {got_v12 or '—'}, chờ {want_hit}")

    # V13 — brand token chồng nhau trong cùng org ASA, trên GỐC TẠM (sản phẩm giả ZZ / YY, không đụng file thật).
    def _v13(zz: dict, yy: dict, pfd: object, on: tuple = ("ZZ",), extra: dict | None = None) -> tuple:
        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            (troot / "config").mkdir()
            if pfd is not None:
                (troot / "config" / "asa_portfolio.json").write_text(
                    pfd if isinstance(pfd, str) else json.dumps(pfd), encoding="utf-8")
            for c in on:
                d = troot / "products" / c / Path(*SPECS_REL)
                d.mkdir(parents=True)
                (d / ASA_CONTROL_FILE).write_text("{}", encoding="utf-8")
            projs = {"ZZ": {**base, "asa_org_id": "9", **zz}, "YY": {**base, "active": False, "asa_org_id": "9", **yy}}
            projs.update(extra or {})
            w: list = []
            e = [m for c, _, m in lint({"focus_project": "ZZ", "projects": projs}, tax, markets, {}, troot,
                                       None, None, None, w) if c == "V13"]
            return e, [m for c, _, m in w if c == "V13"]

    pf_long = {"owner_brand_aliases": {"ZZ": r"zzapp|\bzza\b"}, "sibling_brand_aliases": {"YY": r"zzapp\s*pro|zzapppro"}}
    pf_none = {"owner_brand_aliases": {"ZZ": "zzapp"}, "sibling_brand_aliases": {"YY": r"zzapp(?!\s*(lite|max))"}}
    tz, ty = {"brand_tokens": ["zzapp"]}, {"brand_tokens": ["zzapp"]}
    why_ok = {SHARED_OK_KEY: ["YY"], SHARED_OK_WHY_KEY: "cùng một thương hiệu, người đã chốt"}
    # (nhãn, zz, yy, asa_portfolio, sản phẩm có control ASA, ổ khác, chờ lỗi, chờ cảnh báo)
    v13_cases = [
        ("V13: token trùng, YY có alias dài hơn, ZZ bật ASA ⇒ cảnh báo, không đỏ", tz, ty, pf_long, ("ZZ",), None,
         False, True),
        ("V13: token trùng, YY không có alias dài hơn (lookahead không tính), ZZ bật ASA ⇒ ĐỎ", tz, ty, pf_none,
         ("ZZ",), None, True, False),
        ("V13: token trùng, không sản phẩm nào bật ASA ⇒ cảnh báo", tz, ty, pf_none, (), None, False, True),
        ("V13: YY bật ASA, ZZ không có alias dài hơn ⇒ ĐỎ (chiều ngược)", tz, ty, pf_long, ("YY",), None, True, False),
        ("V13: chuỗi con theo ranh giới từ (token dài hơn tự tách), ZZ bật ⇒ cảnh báo", tz,
         {"brand_tokens": ["zzapp pro"]}, {}, ("ZZ",), None, False, True),
        ("V13: không chồng theo ranh giới từ (zzapp / zzappx) ⇒ im", tz, {"brand_tokens": ["zzappx"]}, pf_none,
         ("ZZ",), None, False, False),
        ("V13: khác org ⇒ im", tz, {**ty, "asa_org_id": "8"}, pf_none, ("ZZ",), None, False, False),
        ("V13: ngoại lệ có lý do, không bật ⇒ im", {**tz, **why_ok}, ty, pf_none, (), None, False, False),
        ("V13: ngoại lệ có lý do + bật + F1 không tách được ⇒ hạ thành cảnh báo", {**tz, **why_ok}, ty, pf_none,
         ("ZZ",), None, False, True),
        ("V13: ngoại lệ dạng gói {codes, _why} ⇒ nhận", tz, {**ty, SHARED_OK_KEY: {"codes": ["ZZ"], "_why": "đã chốt"}},
         pf_none, ("ZZ",), None, False, True),
        ("V13: ngoại lệ thiếu lý do ⇒ ĐỎ (và ngoại lệ chưa có hiệu lực)", {**tz, SHARED_OK_KEY: ["YY"]}, ty, pf_none,
         (), None, True, True),
        ("V13: ngoại lệ trỏ mã chưa khai ⇒ ĐỎ", {**tz, SHARED_OK_KEY: ["QQ"], SHARED_OK_WHY_KEY: "x"}, ty, pf_long,
         (), None, True, True),
        ("V13: asa_portfolio hỏng + bật ⇒ ĐỎ (đọc lỗi = chặn)", tz, ty, "{hỏng", ("ZZ",), None, True, False),
        ("V13: asa_portfolio hỏng, không bật ⇒ cảnh báo", tz, ty, "{hỏng", (), None, False, True),
        ("V13: sản phẩm thứ ba khác token cùng org ⇒ không sinh thêm gì", tz, ty, pf_long, ("ZZ",),
         {"XQ": {**base, "active": False, "asa_org_id": "9", "brand_tokens": ["qqbrand"]}}, False, True),
    ]
    for label, zz, yy, pfd, on, extra, want_err, want_warn in v13_cases:
        e13, w13 = _v13(zz, yy, pfd, on, extra)
        if bool(e13) != want_err or bool(w13) != want_warn:
            fails.append(f"{label}: lỗi {e13 or '—'} / cảnh báo {w13 or '—'}, chờ lỗi={want_err} cảnh báo={want_warn}")
    # ba sản phẩm cùng token: ZZ–YY (YY có alias dài hơn) cảnh báo, ZZ–XQ (XQ không alias, ZZ bật) ĐỎ, YY–XQ cảnh báo
    e3, w3 = _v13(tz, ty, pf_long, ("ZZ",), {"XQ": {**base, "active": False, "asa_org_id": "9", "brand_tokens": ["zzapp"]}})
    if (len(e3), len(w3)) != (1, 2) or "XQ" not in e3[0]:
        fails.append(f"V13: ba sản phẩm cùng token ⇒ chờ 1 lỗi (ZZ–XQ) + 2 cảnh báo, được {len(e3)} lỗi / {len(w3)} cảnh báo")

    # V14 — camp có chi mà control chưa khai, trên GỐC TẠM (ZZ, tài khoản / app / camp đều giả). Chỉ cảnh báo.
    def _csv(path: Path, header: list, rows: list) -> None:
        import csv
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            wr = csv.writer(fh)
            wr.writerow(header)
            wr.writerows(rows)

    def _v14(uac_control: object, asa_control: object, with_daily: bool = True) -> tuple:
        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            (troot / "config").mkdir()
            (troot / "config" / "paid_ads_engines.json").write_text(json.dumps(
                {"campaign_taxonomy": {"_default": [["Brand", "brand"], ["Category", "categor"]]}}), encoding="utf-8")
            specs = troot / "products" / "ZZ" / Path(*SPECS_REL)
            specs.mkdir(parents=True)
            if uac_control is not None:
                (specs / UAC_CONTROL_FILE).write_text(json.dumps(uac_control), encoding="utf-8")
            if asa_control is not None:
                (specs / ASA_CONTROL_FILE).write_text(json.dumps(asa_control), encoding="utf-8")
            g = troot / "products" / "ZZ" / Path(*GADS_RAW_REL)
            sh = ["campaign.id", "campaign.name", "campaign.status", "campaign.appCampaignSetting.appId",
                  "customer.currencyCode"]
            # ảnh chụp CŨ: 108 còn ENABLED — chỉ ảnh chụp mới nhất được tính
            _csv(g / "google_ads_campaign_settings_1234567890_ZZ_2026-01-01.csv", sh,
                 [["108", "M1_ZZ_cu", "ENABLED", "zz.app", "XXX"]])
            _csv(g / "google_ads_campaign_settings_1234567890_ZZ_2026-01-31.csv", sh, [
                ["101", "M1_ZZ_khai", "ENABLED", "zz.app", "XXX"],
                ["102", "M1_ZZ_bo_qua", "ENABLED", "zz.app", "XXX"],
                ["103", "M1_ZZ_gan_o", "ENABLED", "zz.app", "XXX"],
                ["104", "M1_ZZ_chua_khai", "ENABLED", "zz.app", "XXX"],
                ["105", "M1_ZZ_dung", "PAUSED", "zz.app", "XXX"],
                ["106", "M1_ZZ_khong_chi", "ENABLED", "zz.app", "XXX"],
                ["107", "M1_YY_app_khac", "ENABLED", "yy.app", "XXX"],
                ["108", "M1_ZZ_cu", "PAUSED", "zz.app", "XXX"]])
            if with_daily:
                dh = ["campaign.id", "segments.date", "metrics.costMicros"]
                _csv(g / "google_ads_campaign_daily_1234567890_ZZ_2026-01-01_2026-01-30.csv", dh,
                     [[c, "2026-01-20", "500.5"] for c in ("101", "102", "103", "104", "105", "107", "108")]
                     + [["106", "2026-01-20", "0"]])
            c = troot / "products" / "ZZ" / Path(*ASA_CLEANED_REL)
            ah = ["date", "campaignId", "campaignName", "adamId", "loai_campaign", "spend"]
            _csv(c / "asa_campaign_daily_usd_ZZ_2026-01-01_2026-01-30.csv", ah, [
                ["2026-01-20", "201", "M1_ZZ_misc_a", "111", "", "5"],          # khai type trong control
                ["2026-01-20", "202", "M1_ZZ_misc_b", "111", "Brand", "5"],     # nhãn trong file
                ["2026-01-20", "203", "M1_ZZ_brand_c", "111", "Other", "5"],    # suy từ tên
                ["2026-01-20", "204", "M1_ZZ_misc_d", "111", "", "3"],          # UNKNOWN có chi → cảnh báo
                ["2026-01-20", "205", "M1_ZZ_misc_e", "111", "", "3"],          # loại khỏi scope
                ["2026-01-20", "206", "M1_ZZ_misc_f", "111", "", "0"],          # không chi
                ["2026-01-20", "207", "M1_YY_misc_g", "999", "", "3"],          # app khác cùng org
                ["2025-12-01", "208", "M1_ZZ_misc_h", "111", "", "3"],          # chi ngoài 28 ngày
                ["2026-01-15", "209", "M1_ZZ_misc_i", "111", "", "0"]])         # bản mới: 0
            _csv(c / "asa_campaign_daily_usd_ZZ_2026-01-01_2026-01-20.csv", ah, [
                ["2026-01-15", "209", "M1_ZZ_misc_i", "111", "", "4"]])         # bản cũ hơn: phải thua
            _csv(c / "asa_campaign_daily_usd_2026-01-01_2026-01-30.csv", ah, [
                ["2026-01-20", "210", "M1_QQ_misc", "111", "", "9"]])           # không mang mã sản phẩm → không mượn
            projs = {"ZZ": {**base, "google_ads_customer_id": "123-456-7890", "play_package": "zz.app",
                            "asc_app_id": "111", "asa_adam_id": "111", "asa_org_id": "9", "brand_tokens": ["zzapp"]}}
            w: list = []
            e = [m for c2, _, m in lint({"focus_project": "ZZ", "projects": projs}, tax, markets, {}, troot,
                                        None, None, None, w) if c2 == "V14"]
            got = set()
            for c2, _, m in w:
                if c2 == "V14":
                    hit = re.search(r"camp (?:ASA )?(\d+) ", m)
                    got.add(hit.group(1) if hit else "khác")
            return e, got

    uac_ok = {"campaigns": [{"campaign_id": "101"}], "ignore": ["102"], "unmanaged_assign": {"103": "M1|android|install"}}
    asa_ok = {"campaigns": [{"campaign_id": "201", "type": "CATEGORY"}], "scope": {"exclude_campaign_ids": ["205"]}}
    v14_cases = [
        ("V14: UAC + ASA — chỉ camp chưa khai có chi / loại UNKNOWN có chi", uac_ok, asa_ok, True, {"104", "204"}),
        ("V14: không file control ⇒ không soát gì", None, None, True, set()),
        ("V14: control v1 (chưa có ignore / unmanaged_assign) ⇒ camp đó cũng bị nêu", {"campaigns": [{"campaign_id": "101"}]},
         None, True, {"102", "103", "104"}),
        ("V14: thiếu campaign_daily ⇒ vẫn nêu camp ENABLED chưa khai (chưa đo được chi)", uac_ok, None, False,
         {"104", "106"}),
        ("V14: control.campaign_types khai loại theo id ⇒ camp đó là đã phân loại (như engine)", None,
         {**asa_ok, "campaign_types": {"204": "GENERIC", "_ghi_chu": "khoá '_' là chú thích"}}, True, set()),
        ("V14: campaign_types = ADVANTAGE / UNKNOWN không phải khai báo (engine bỏ)", None,
         {**asa_ok, "campaign_types": {"204": "ADVANTAGE", "201": "UNKNOWN"}}, True, {"204"}),
    ]
    for label, uc, ac, wd, want in v14_cases:
        e14, got = _v14(uc, ac, wd)
        if e14:
            fails.append(f"{label}: V14 không được chặn, nhưng ra lỗi {e14}")
        if got != want:
            fails.append(f"{label}: cảnh báo cho {sorted(got) or '—'}, chờ {sorted(want) or '—'}")

    # V15 — control UAC bật allow_test / allow_create mà thiếu copy_policy (structure R4), trên GỐC TẠM. Chỉ cảnh báo.
    def _v15(control: object) -> list:
        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            specs = troot / "products" / "ZZ" / Path(*SPECS_REL)
            specs.mkdir(parents=True)
            (specs / UAC_CONTROL_FILE).write_text(json.dumps(control), encoding="utf-8")
            w: list = []
            _v15_copy_policy({"ZZ": {}}, troot, w)
            return [m for c2, _, m in w if c2 == "V15"]
    cell_t = {"cell": "M1|android|install", "structure": {"allow_test": True, "allow_create": False}}
    cell_off = {"cell": "M2|android|install", "structure": {"allow_test": False, "allow_create": False}}
    v15_cases = [
        ("V15: ô bật allow_test, thiếu copy_policy ⇒ 1 cảnh báo nêu ô", {"cells": [cell_t, cell_off]}, 1),
        ("V15: có copy_policy ⇒ không cảnh báo", {"cells": [cell_t], "copy_policy": {"anchor_terms": {}}}, 0),
        ("V15: không ô nào bật ⇒ không cảnh báo", {"cells": [cell_off]}, 0),
    ]
    for label, ctl15, want_n in v15_cases:
        got15 = _v15(ctl15)
        if len(got15) != want_n or (want_n and "M1|android|install" not in got15[0]):
            fails.append(f"{label}: được {got15}")

    # Mẫu literal rút từ regex alias (bằng chứng cho F1) — ca biên: lookahead lồng ngoặc, lớp ký tự, escape dấu câu.
    lit_cases = [(r"zzapp\s*pro|zzapppro", ["zzapp pro", "zzapppro"]), (r"zzapp(?!\s*(a|b))|\bzz\b", ["zzapp", "zz"]),
                 (r"zz[ab]pp|z.app", []), (r"^zz\-app$", ["zz-app"])]
    for pat, want_s in lit_cases:
        if _literal_samples(pat) != want_s:
            fails.append(f"mẫu literal của `{pat}`: {_literal_samples(pat)}, chờ {want_s}")

    for f in fails:
        print(f"[products-lint] FAIL: {f}", file=sys.stderr)
    if fails:
        return 1
    n = (len(cases) + (len(pf_cases) if real_mc else 0) + (len(kw_cases) if victim else 0) + len(v12_cases)
         + len(v13_cases) + 1 + len(v14_cases) + len(v15_cases) + len(lit_cases))
    print(f"[products-lint] selftest: {n}/{n} PASS")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Kiểm khai báo danh mục sản phẩm")
    ap.add_argument("--json", action="store_true", help="in JSON máy đọc")
    ap.add_argument("--selftest", action="store_true", help="chạy bộ ca thử trên dữ liệu giả")
    args = ap.parse_args()

    if args.selftest:
        return _selftest()

    root = repo_root()
    projects_cfg = _load(root, "projects.json")
    taxonomy_cfg = _load(root, "taxonomy.json")
    markets_cfg = _load(root, "markets.json")
    scopes_cfg = _load(root, "data_scopes.json")
    caps_cfg = _load(root, "product_capabilities.json")
    portfolio_cfg = _load(root, PORTFOLIO_CONTRACT_REL)
    keyword_cfg = _load(root, KEYWORD_TAXONOMY_REL)
    warns: list = []
    errs = lint(projects_cfg, taxonomy_cfg, markets_cfg, scopes_cfg, root, caps_cfg,
                portfolio_cfg, keyword_cfg, warns)

    if args.json:
        rows = ([{"check": c, "project": p, "message": m, "level": "error"} for c, p, m in errs]
                + [{"check": c, "project": p, "message": m, "level": "warning"} for c, p, m in warns])
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 1 if errs else 0

    def _print_warns() -> None:
        if warns:
            print(f"[products-lint] {len(warns)} cảnh báo (không chặn):")
            for c, p, m in warns:
                print(f"  [{c}] {p}: {m}")

    n_proj = len(projects_cfg.get("projects") or {})
    active = [c for c, s in (projects_cfg.get("projects") or {}).items() if (s or {}).get("active")]
    if not errs:
        print(f"[products-lint] OK — {n_proj} sản phẩm đã khai, đang hoạt động: {', '.join(active) or 'chưa có'}.")
        _print_warns()
        return 0
    print(f"[products-lint] {len(errs)} vấn đề trong khai báo danh mục:", file=sys.stderr)
    for c, p, m in errs:
        print(f"  [{c}] {p}: {m}", file=sys.stderr)
    _print_warns()
    return 1


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(main())
