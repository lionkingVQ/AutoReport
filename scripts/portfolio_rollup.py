#!/usr/bin/env python3
"""Cuộn số liệu NHIỀU SẢN PHẨM thành một bảng danh mục — góc nhìn Manager.

Vì sao có script này: đây là thứ duy nhất trong repo được phép đọc dữ liệu của nhiều sản
phẩm trong CÙNG một tiến trình. Mọi script khác chạy một-sản-phẩm-một-lượt (xem
`config/data_scopes.json` → `multi_product_scripts`).

Nguyên tắc — chỗ này dễ ra số sai mà trông hợp lệ nhất:
  * **Cộng đúng CẤU PHẦN mà phạm vi đã khai chỉ định.** Sản phẩm khai `revenue_scope`
    (ví dụ chỉ Transfer) thì ô doanh thu cộng đúng các cột của phạm vi đó, KHÔNG lấy cột
    tổng. Bảng cấu phần nằm trong `config/portfolio_metrics.json` → `scope_components`,
    không gõ cứng ở đây. Phạm vi khai mà thiếu định nghĩa cấu phần ⇒ TỪ CHỐI ra bảng.
  * **Định nghĩa khác nhau ⇒ CỘT KHÁC NHAU.** Hai sản phẩm khai `revenue_scope` khác nhau
    thì không có cách nào đặt cạnh nhau trong một cột: cột tự tách thành
    `Re [transfer-only]` và `Re [all]`. Đây là hành vi, không phải dòng ghi chú.
  * **Chỉ số suy ra tính SAU khi cuộn**, từ tổng — không lấy trung bình của trung bình.
  * **Không có dữ liệu ≠ bằng 0.** Kỳ không có số thì ô để TRỐNG, kèm lý do trong cột
    `comparable_reason`, và dòng đó KHÔNG được gắn nhãn so-được.
  * Mỗi dòng LUÔN có `product_code` + hai chiều phân loại, để bảng bị copy ra ngoài vẫn
    đọc được.

Bộ phân giải phạm vi ở file này còn được `scripts/products_lint.py` (cổng V10) dùng lại để
đối chiếu CHỮ đã khai với SỐ thực sự được cộng — một nguồn, không chép hai nơi.

Chỉ dùng thư viện chuẩn.

CLI:
    python scripts/portfolio_rollup.py --period 2026-05
    python scripts/portfolio_rollup.py --period 2026-Q2 --products MA,MJ --by market
    python scripts/portfolio_rollup.py --period 2026-05 --group language   # cuộn theo ngôn ngữ
    python scripts/portfolio_rollup.py --period 2026-05 --stdout           # in, không ghi file
    python scripts/portfolio_rollup.py --selftest                          # ca thử trong bộ nhớ
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from registry import project, repo_root  # noqa: E402

CONTRACT_REL = "config/portfolio_metrics.json"

# Bốn định nghĩa quyết định hai sản phẩm có so ngang được với nhau hay không.
CONTRACT_KEYS = ["revenue_scope", "cost_scope", "order_definition", "currency"]


class ScopeError(Exception):
    """Phạm vi đã khai không phân giải được ra cột số.

    Cố ý là lỗi chứ không phải cảnh báo: lùi về cột tổng nghĩa là cộng cả phần nằm NGOÀI
    phạm vi, ra số cao hơn thật mà bảng vẫn trông hợp lệ.
    """


def load_contract(root: Path) -> dict:
    p = root / CONTRACT_REL
    if not p.exists():
        raise SystemExit(
            f"Không tìm thấy {CONTRACT_REL} — hợp đồng so ngang PHẢI được commit. "
            "Không có nó thì mọi bảng so sánh đều là phỏng đoán."
        )
    return json.loads(p.read_text(encoding="utf-8-sig"))


# --------------------------------------------------------------------- CHỮ ↔ SỐ
# Ba hàm dưới là cầu nối duy nhất giữa chuỗi phạm vi (chữ, khai trong config/projects.json)
# và các cột số thật sự được cộng. Cổng khai báo V10 gọi lại chính chúng.

def scope_table(contract: dict, scope_key: str) -> dict:
    return dict(((contract.get("scope_components") or {}).get(scope_key) or {}))


def slug_parts(value: str, declared_parts) -> list:
    """Đọc chuỗi phạm vi thành danh sách MẢNH, theo quy ước `_doc_scope_slug`."""
    v = str(value or "").strip()
    if not v:
        return []
    if v == "all":
        return list(declared_parts)
    toks = [t.strip() for t in v.split("+") if t.strip()]
    # Chuỗi một mảnh được phép mang hậu tố "-only" (nghĩa là chỉ mảnh đó).
    if len(toks) == 1 and toks[0].endswith("-only"):
        toks = [toks[0][: -len("-only")]]
    return toks


def resolve_scope(contract: dict, scope_key: str, value: str) -> list:
    """Phạm vi (chữ) → danh sách CỘT trong bản trích Business Metrics."""
    table = scope_table(contract, scope_key)
    values = table.get("values") or {}
    parts_dict = table.get("_parts") or {}
    entry = values.get(value)
    if entry is None:
        raise ScopeError(
            f"`{scope_key}` = '{value}' chưa có định nghĩa cấu phần trong {CONTRACT_REL} → "
            "không biết phải cộng những cột nào. Hợp lệ: "
            f"{', '.join(sorted(values)) or '(chưa khai giá trị nào)'}. "
            "KHÔNG lùi về cột tổng — cột tổng gộp cả phần ngoài phạm vi nên ra số cao hơn thật."
        )
    parts = list(entry.get("parts") or [])
    if not parts:
        raise ScopeError(f"`{scope_key}` = '{value}' khai `parts` rỗng trong {CONTRACT_REL}.")
    cols: list = []
    for p in parts:
        pcols = (parts_dict.get(p) or [])
        if not pcols:
            raise ScopeError(
                f"`{scope_key}` = '{value}' gồm mảnh '{p}' nhưng `_parts` chưa khai cột số nào cho mảnh đó."
            )
        for c in pcols:
            if c not in cols:
                cols.append(c)
    return cols


def check_scope_declaration(contract: dict, scope_key: str, value: str) -> list:
    """Cổng khai báo: đối chiếu CHỮ (chuỗi phạm vi) với SỐ (cột thật sự được cộng).

    Trả danh sách thông điệp lỗi, rỗng = đạt. `products_lint` V10 gọi hàm này.
    """
    table = scope_table(contract, scope_key)
    if not table:
        return [
            f"{CONTRACT_REL} chưa khai `scope_components.{scope_key}` — không đối chiếu được "
            "chuỗi phạm vi với cột số nào."
        ]
    try:
        cols = resolve_scope(contract, scope_key, value)
    except ScopeError as exc:
        return [str(exc)]
    msgs: list = []
    total = table.get("_total_column")
    if total and total in cols:
        msgs.append(
            f"`{scope_key}` = '{value}' cộng cả cột tổng '{total}' — đó chính là lỗi đang vá "
            "(cột tổng gộp phần nằm ngoài phạm vi)."
        )
    from_slug = slug_parts(value, list(table.get("_parts") or {}))
    from_decl = list(((table.get("values") or {}).get(value) or {}).get("parts") or [])
    if sorted(from_slug) != sorted(from_decl):
        msgs.append(
            f"`{scope_key}` = '{value}': đọc từ CHUỖI ra mảnh [{', '.join(from_slug) or '—'}] "
            f"nhưng khai cộng [{', '.join(from_decl)}] (= cột {', '.join(cols)}). "
            "Chữ nói một đằng, số cộng một nẻo."
        )
    return msgs


def metric_columns(contract: dict, name: str, spec: dict, decl: dict) -> list | None:
    """Cột nguồn của MỘT chỉ số cho MỘT sản phẩm. None = chưa khai phạm vi ⇒ ô để trống."""
    key = spec.get("scope_key")
    if not key:
        return [spec.get("source") or name]
    value = str(decl.get(key) or "").strip()
    if not value:
        return None
    return resolve_scope(contract, key, value)


# ------------------------------------------------------------------ KHAI BÁO

def declarations_for(code: str) -> dict:
    """Định nghĩa doanh thu/chi phí/đơn/tiền tệ của một sản phẩm.

    Nguồn DUY NHẤT: `config/projects.json` → khối sản phẩm → `metrics_contract` (21/08/2026).
    Trước đó khai trong chính hợp đồng so ngang, tách khỏi mọi khai báo khác của sản phẩm và
    tách khỏi tri thức nói cùng nội dung — hai bản đã lệch thật: hợp đồng gồm Web, tri thức
    ghi mặc định loại cả Admob và Web.
    """
    return dict(project(code).get("metrics_contract") or {})


def comparability(contract: dict, codes: list, decls: dict) -> tuple[dict, list]:
    """Trả (nhóm so được, ghi chú). Nhóm = các sản phẩm khai định nghĩa GIỐNG nhau."""
    notes = []
    fair = contract.get("fairness") or {}
    groups: dict = {}
    for c in codes:
        decl = decls[c]
        missing = [k for k in CONTRACT_KEYS if not decl.get(k)]
        if missing:
            notes.append(
                f"{c}: chưa khai {', '.join(missing)} trong `metrics_contract` (config/projects.json) → cuộn riêng, "
                "KHÔNG đặt cạnh sản phẩm khác trong cùng cột so sánh"
            )
            groups.setdefault("__chưa_khai__", []).append(c)
            continue
        sig = "|".join(f"{k}={decl[k]}" for k in CONTRACT_KEYS)
        groups.setdefault(sig, []).append(c)
    real = [g for g in groups if g != "__chưa_khai__"]
    if fair.get("require_same_declarations") and len(real) > 1:
        notes.append(
            "Có nhiều nhóm định nghĩa khác nhau — bảng đã TÁCH CỘT theo định nghĩa, mỗi ô chỉ "
            "chứa số của đúng một định nghĩa: "
            + " · ".join(f"[{', '.join(v)}]" for k, v in groups.items() if k != "__chưa_khai__")
        )
    return groups, notes


def metric_defn(decl: dict, requires: list) -> tuple | None:
    """Bộ giá trị định nghĩa của một chỉ số ở MỘT sản phẩm (theo `requires` của chỉ số).

    None = sản phẩm chưa khai đủ ⇒ chỉ số đó không được cộng cho sản phẩm này.
    """
    vals = []
    for k in requires or []:
        v = str(decl.get(k) or "").strip()
        if not v:
            return None
        vals.append(v)
    return tuple(vals)


def column_plan(contract: dict, codes: list, decls: dict) -> tuple[dict, list]:
    """Định nghĩa khác nhau ⇒ cột khác nhau.

    Trả (nhãn cột theo (chỉ số, mã sản phẩm), thứ tự cột). Khi mọi sản phẩm trong bảng khai
    CÙNG một định nghĩa cho chỉ số đó thì giữ tên trần (`Re`); có từ hai định nghĩa trở lên
    thì mỗi định nghĩa được một cột riêng (`Re [transfer-only]`, `Re [all]`) — không có cách
    nào để hai định nghĩa rơi vào cùng một ô.
    """
    specs = list((contract.get("metrics") or {}).items()) + list((contract.get("derived") or {}).items())
    plan: dict = {}
    order: list = []
    for name, spec in specs:
        req = spec.get("requires") or []
        by_code = {c: metric_defn(decls.get(c) or {}, req) for c in codes}
        distinct = sorted({d for d in by_code.values() if d is not None})
        for c in codes:
            d = by_code[c]
            if d is None:
                continue
            label = name if len(distinct) <= 1 else f"{name} [{' · '.join(d)}]"
            plan[(name, c)] = label
            if label not in order:
                order.append(label)
        if not distinct and name not in order:
            # Không sản phẩm nào khai đủ: vẫn giữ cột (trống) để bảng có chỗ nói "chưa khai".
            order.append(name)
    return plan, order


# --------------------------------------------------------------------- SỐ LIỆU

def extract_product(root: Path, code: str, period: str) -> tuple[list, str | None]:
    """Gọi extract_bm_period cho MỘT sản phẩm (tiến trình riêng, PROJECT_CODE riêng).

    Trả (danh sách bản ghi, lý do thiếu). Tiến trình riêng là có chủ ý: engine trích số
    resolve đường dẫn lúc import, nên trộn hai sản phẩm trong một tiến trình là mời lỗi.
    Bộ trích trả `[]` với mã thoát 0 khi kỳ không có bản ghi nào — phải bắt riêng, nếu không
    bảng không phân biệt được "chưa có dữ liệu kỳ này" với "có dữ liệu, giá trị rỗng".
    """
    import os

    env = dict(os.environ)
    env["PROJECT_CODE"] = code
    env.setdefault("PYTHONIOENCODING", "utf-8")
    cmd = [
        sys.executable, str(root / "scripts" / "extract_bm_period.py"),
        "--all-markets", "--all-platforms", "--period", period, "--format", "json",
    ]
    proc = subprocess.run(cmd, cwd=str(root), env=env, capture_output=True, timeout=900)
    out = (proc.stdout or b"").decode("utf-8", errors="replace").strip()
    err = (proc.stderr or b"").decode("utf-8", errors="replace").strip()
    if proc.returncode != 0 or not out:
        first = (err.splitlines() or ["không rõ"])[-1]
        return [], f"chưa lấy được số cho kỳ {period} ({first[:160]})"
    try:
        rows = json.loads(out)
    except Exception as exc:
        return [], f"đầu ra không đọc được ({exc})"
    if not rows:
        return [], (
            f"kỳ {period} không có bản ghi nào trong bản trích Business Metrics "
            "(bộ trích chạy xong, trả danh sách rỗng) — chưa nối dữ liệu kỳ này, không phải bằng 0"
        )
    return rows, None


def rollup(root: Path, codes: list, period: str, contract: dict, by: str) -> tuple[list, list, dict]:
    metrics = contract.get("metrics") or {}
    derived = contract.get("derived") or {}
    decls = {c: declarations_for(c) for c in codes}
    groups, notes = comparability(contract, codes, decls)
    sig_of = {c: sig for sig, cs in groups.items() for c in cs}
    plan, col_order = column_plan(contract, codes, decls)

    # Phân giải phạm vi TRƯỚC khi cộng: phạm vi khai mà thiếu định nghĩa cấu phần thì từ chối
    # ra bảng ngay, thay vì cộng nhầm cột tổng rồi mới phát hiện qua số.
    src_of: dict = {}
    hard: list = []
    for code in codes:
        for name, spec in metrics.items():
            try:
                src_of[(name, code)] = metric_columns(contract, name, spec, decls[code])
            except ScopeError as exc:
                hard.append(f"{code} ({project(code).get('name') or code}) · chỉ số '{name}': {exc}")
    if hard:
        raise SystemExit(
            "[portfolio] TỪ CHỐI ra bảng — phạm vi đã khai không phân giải được ra cột số:\n"
            + "\n".join(f"  - {h}" for h in hard)
        )

    rows: list = []
    for code in codes:
        proj = project(code)
        try:
            from product import taxonomy  # nhập trễ: xem ghi chú ở `main`
            tax = taxonomy(code)
        except Exception as exc:
            tax = {}
            notes.append(f"{code}: phân loại chưa hợp lệ ({exc})")
        recs, missing = extract_product(root, code, period)
        if missing:
            notes.append(f"{code} ({proj.get('name')}): {missing}")

        # Cột khai trong hợp đồng phải CÓ THẬT trong bản trích. Gõ sai tên một cột cấu phần
        # (ví dụ "Mobil") thì phép cộng lặng lẽ bỏ qua cột đó và ra số thiếu mà bảng vẫn đẹp.
        if recs:
            have = set(recs[0].keys())
            can = {c for (_m, cd), cols in src_of.items() if cd == code and cols for c in cols}
            thieu = sorted(can - have)
            if thieu:
                raise SystemExit(
                    f"[portfolio] TỪ CHỐI ra bảng — {CONTRACT_REL} khai cột không có trong bản trích "
                    f"Business Metrics của {code}: {', '.join(thieu)}. Sửa tên cột trong "
                    "`scope_components._parts` hoặc `metrics.<chỉ số>.source`."
                )

        buckets: dict = {}
        for r in recs:
            key = () if by == "product" else (r.get(f"_{by}") or "?",)
            b = buckets.setdefault(key, {})
            for name in metrics:
                cols = src_of.get((name, code))
                if not cols:
                    continue
                for src in cols:
                    v = r.get(src)
                    if isinstance(v, (int, float)) and not isinstance(v, bool):
                        b[name] = b.get(name, 0.0) + float(v)
        if not buckets:
            buckets[()] = {}

        decl_missing = [k for k in CONTRACT_KEYS if not decls[code].get(k)]
        for key, agg in sorted(buckets.items()):
            has_number = any(v is not None for v in agg.values())
            if decl_missing:
                reason = (
                    "chưa khai " + ", ".join(decl_missing)
                    + " trong `metrics_contract` → không đặt cạnh sản phẩm khác trong cùng cột"
                )
            elif not has_number:
                reason = missing or (
                    f"kỳ {period} có bản ghi nhưng không cột nào của hợp đồng có số"
                )
            else:
                reason = ""
            row = {
                "product_code": code,
                "product_name": proj.get("name") or code,
                "language": tax.get("language", ""),
                "line": tax.get("line", ""),
                "tier": proj.get("tier", ""),
                "period": period,
                "comparable_group": "" if sig_of.get(code, "").startswith("__") else sig_of.get(code, ""),
                "comparable": "true" if (not decl_missing and has_number) else "false",
                "comparable_reason": reason,
            }
            if by != "product":
                row[by] = key[0] if key else ""
            for label in col_order:
                row[label] = None
            for name in metrics:
                label = plan.get((name, code))
                if label:
                    row[label] = agg.get(name)
            for dname, dspec in derived.items():
                label = plan.get((dname, code))
                if label:
                    row[label] = _derive(dspec.get("formula", ""), agg)
            rows.append(row)
    return rows, notes, plan


def _derive(formula: str, agg: dict):
    """Tính chỉ số suy ra từ TỔNG (không phải trung bình của trung bình)."""
    try:
        num_name, den_name = [x.strip() for x in formula.split("/", 1)]
        num, den = agg.get(num_name), agg.get(den_name)
        if num is None or den in (None, 0):
            return None
        return round(float(num) / float(den), 6)
    except Exception:
        return None


# --------------------------------------------------------------------- CA THỬ

def _selftest() -> int:
    """Ca thử trong bộ nhớ — không đọc dữ liệu thật, không ghi file."""
    root = repo_root()
    contract = load_contract(root)
    fails: list = []

    def check(label, got, want):
        if got != want:
            fails.append(f"{label}: được {got!r}, chờ {want!r}")

    # 1. Chuỗi phạm vi thật của sản phẩm phải phân giải ra đúng cột số.
    check("phạm vi doanh thu transfer-only",
          resolve_scope(contract, "revenue_scope", "transfer-only"), ["IAP", "Mobile"])
    check("phạm vi doanh thu all",
          resolve_scope(contract, "revenue_scope", "all"), ["IAP", "Mobile", "Web", "Admob"])
    check("phạm vi chi phí quảng cáo + thuế",
          resolve_scope(contract, "cost_scope", "ads-install+ads-non-install+thue"),
          ["ME Ads Install", "ME Ads Non-Install", "Thuế"])

    # 2. Phạm vi bịa ra ⇒ lỗi, KHÔNG lùi về cột tổng.
    try:
        resolve_scope(contract, "revenue_scope", "khong-co-that")
        fails.append("phạm vi bịa ra: không ném lỗi")
    except ScopeError:
        pass
    check("cổng khai báo bắt phạm vi bịa ra",
          len(check_scope_declaration(contract, "revenue_scope", "khong-co-that")) > 0, True)
    check("cổng khai báo cho qua phạm vi thật",
          check_scope_declaration(contract, "cost_scope", "ads-install+ads-non-install+thue"), [])

    # 3. Chữ lệch số: chuỗi nói 2 mảnh mà khai cộng 1 mảnh.
    lech = json.loads(json.dumps(contract))
    lech["scope_components"]["revenue_scope"]["values"]["transfer+web"]["parts"] = ["transfer"]
    check("bắt chuỗi nói một đằng số cộng một nẻo",
          len(check_scope_declaration(lech, "revenue_scope", "transfer+web")) > 0, True)

    # 4. Mảnh trỏ vào cột tổng ⇒ bắt được (đúng lỗi đang vá).
    tong = json.loads(json.dumps(contract))
    tong["scope_components"]["revenue_scope"]["_parts"]["transfer"] = ["Re"]
    check("bắt mảnh trỏ vào cột tổng",
          any("cột tổng" in m for m in check_scope_declaration(tong, "revenue_scope", "transfer-only")), True)

    # 5. Bốn sản phẩm giả, bốn định nghĩa khác nhau ⇒ KHÔNG chung một cột.
    fake = {
        "P1": {"revenue_scope": "transfer-only", "cost_scope": "ads-install+ads-non-install+thue",
               "order_definition": "don-tra-phi", "currency": "VND"},
        "P2": {"revenue_scope": "all", "cost_scope": "all",
               "order_definition": "don-tra-phi", "currency": "VND"},
        "P3": {"revenue_scope": "transfer+web", "cost_scope": "all",
               "order_definition": "don-gia-han", "currency": "USD"},
        "P4": {"revenue_scope": "all", "cost_scope": "ads-install+ads-non-install+thue",
               "order_definition": "don-gia-han", "currency": "USD"},
    }
    plan, order = column_plan(contract, list(fake), fake)
    re_cols = {plan[("Re", c)] for c in fake}
    me_cols = {plan[("ME", c)] for c in fake}
    mere_cols = {plan[("Me/Re", c)] for c in fake}
    check("Re: 3 phạm vi doanh thu ⇒ 3 cột", len(re_cols), 3)
    check("Re: P1 và P2 KHÔNG chung cột", plan[("Re", "P1")] == plan[("Re", "P2")], False)
    check("ME: 2 phạm vi chi phí ⇒ 2 cột", len(me_cols), 2)
    check("Me/Re: 4 tổ hợp ⇒ 4 cột", len(mere_cols), 4)
    check("Lượt cài không có phạm vi ⇒ vẫn 1 cột chung",
          len({plan[("User tổng", c)] for c in fake}), 1)
    check("cột phạm vi mang tên định nghĩa", plan[("Re", "P1")], "Re [transfer-only]")

    # 6. Một sản phẩm duy nhất ⇒ giữ tên cột trần (không làm rối bảng thường ngày).
    one = {"P1": fake["P1"]}
    plan1, _ = column_plan(contract, list(one), one)
    check("một định nghĩa ⇒ tên cột trần", plan1[("Re", "P1")], "Re")

    # 7. Sản phẩm chưa khai phạm vi: không có cột tiền, không bị cộng nhầm.
    chua = {"P1": fake["P1"], "PX": {"not_connected": True, "why": "chưa nối nguồn"}}
    planx, _ = column_plan(contract, list(chua), chua)
    check("chưa khai ⇒ không có ô doanh thu", ("Re", "PX") in planx, False)
    check("chưa khai ⇒ vẫn có ô lượt cài", ("User tổng", "PX") in planx, True)
    check("chưa khai ⇒ nguồn số là None",
          metric_columns(contract, "Re", (contract["metrics"] or {})["Re"], chua["PX"]), None)

    # 8. Cộng theo cấu phần: kiểm trên bản ghi giả, không đụng đĩa.
    recs = [{"IAP": 10.0, "Mobile": 5.0, "Admob": 100.0, "Web": 7.0, "Re": 122.0}]
    cols = resolve_scope(contract, "revenue_scope", "transfer-only")
    check("cộng đúng cấu phần (không dính Admob/Web)",
          sum(recs[0][c] for c in cols), 15.0)

    for f in fails:
        print(f"[portfolio] FAIL: {f}", file=sys.stderr)
    if fails:
        return 1
    print("[portfolio] selftest: tất cả ca thử PASS")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Cuộn số liệu danh mục nhiều sản phẩm")
    ap.add_argument("--period", help="2026-05 | 2026-Q2 | 2026 | 2026-01:2026-05")
    ap.add_argument("--products", default="active", help="'active' | 'all' | danh sách mã")
    ap.add_argument("--by", default="product", choices=["product", "market", "platform"],
                    help="độ cắt trong từng sản phẩm")
    ap.add_argument("--group", choices=["language", "line", "tier"],
                    help="in thêm bảng cuộn theo chiều phân loại")
    ap.add_argument("--stdout", action="store_true", help="in ra màn hình, không ghi file")
    ap.add_argument("--selftest", action="store_true", help="chạy ca thử trong bộ nhớ")
    args = ap.parse_args()

    if args.selftest:
        return _selftest()
    if not args.period:
        ap.error("thiếu --period")

    # Nhập trễ bộ giải đường dẫn sản phẩm: nhờ vậy cổng khai báo `products_lint` dùng lại được
    # bộ phân giải phạm vi ở file này mà không phải kéo theo cả tầng đường dẫn.
    from product import codes as resolve_codes
    from product import portfolio_dir

    root = repo_root()
    contract = load_contract(root)
    codes = resolve_codes(args.products)
    rows, notes, plan = rollup(root, codes, args.period, contract, args.by)

    if not rows:
        print("[portfolio] Không cuộn được dòng nào — kiểm lại kỳ và danh sách sản phẩm.", file=sys.stderr)
        for n in notes:
            print(f"  - {n}", file=sys.stderr)
        return 1

    cols = list(rows[0].keys())
    if args.stdout:
        print(" | ".join(cols))
        for r in rows:
            print(" | ".join("" if r.get(c) is None else str(r.get(c)) for c in cols))
    else:
        out = portfolio_dir("data", ensure=True) / f"rollup_{args.period.replace(':', '_')}_{args.by}.csv"
        with out.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print(f"[portfolio] Đã ghi {out.relative_to(root).as_posix()} ({len(rows)} dòng, "
              f"{len(codes)} sản phẩm)")

    if args.group:
        print(f"\n[portfolio] Cuộn theo `{args.group}` (chỉ gộp trong cùng nhóm định nghĩa):")
        agg: dict = {}
        for r in rows:
            if r.get("comparable") != "true":
                continue
            code = r.get("product_code")
            k = (r.get(args.group) or "?", r.get("comparable_group"))
            slot = agg.setdefault(k, {"Re": 0.0, "ME": 0.0, "User tổng": 0.0, "n": 0})
            for m in ("Re", "ME", "User tổng"):
                label = plan.get((m, code))
                v = r.get(label) if label else None
                if isinstance(v, (int, float)):
                    slot[m] += v
            slot["n"] += 1
        for (val, sig), slot in sorted(agg.items()):
            mere = (slot["ME"] / slot["Re"]) if slot["Re"] else None
            print(f"  {args.group}={val:12s} · Re={slot['Re']:>18,.0f} · ME={slot['ME']:>15,.0f} · "
                  f"Me/Re={'—' if mere is None else f'{mere:.1%}'} · dòng={slot['n']}")
            print(f"      định nghĩa: {sig or '(chưa khai)'}")

    if notes:
        print("\n[portfolio] Ghi chú BẮT BUỘC đọc trước khi dùng bảng:")
        for n in notes:
            print(f"  - {n}")
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(main())
