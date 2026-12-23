#!/usr/bin/env python3
"""Bộ nạp khai báo token agnostic — SINH pattern từ registry dự án.

Vì sao có module này (kế hoạch đa sản phẩm, G0-1..G0-3):
`config/agnostic_tokens.json` trước đây gõ cứng token của MỘT sản phẩm ("mazii",
app id, "_MA_"). Khi repo quản lý NHIỀU sản phẩm thì cách đó sai hai đầu:

1. **Thiếu** — tên/app id của sản phẩm thứ hai lọt vào `scripts/`, `.claude/`,
   `tools/` mà cân không thấy. Thêm sản phẩm = phải nhớ sửa tay file token.
2. **Sai nghĩa** — `migii` từng bị xếp vào lớp "đối thủ", trong khi
   `config/projects.json` khai `MJ = Migii JLPT` là **dự án cùng nhà**.

Cách làm: mỗi dự án tự khai `brand_tokens` + `domain_anchors` trong
`config/projects.json` (vùng khai báo, được miễn đếm). Module này đọc registry
lúc chạy rồi **bơm thêm** pattern vào các lớp token tương ứng. Thêm sản phẩm mới
= thêm một khối trong registry, KHÔNG sửa file token, KHÔNG sửa engine.

Nguyên tắc giữ nguyên từ bản cũ: **không hardcode tên sản phẩm nào trong code.**

Va chạm mã dự án ↔ mã thị trường: mã dự án hai chữ nằm giữa dấu gạch dưới
(`_HK_`) trùng khuôn tên file theo thị trường (`..._HK_iOS_...`). Với mã trùng,
module BỎ QUA việc sinh pattern mã dự án và ghi rõ vào `warnings` để người đọc
biết — thà thiếu một mã còn hơn báo động giả hàng loạt rồi có người tắt cổng.

Chỉ dùng thư viện chuẩn (giữ zero-setup).

Dùng:
    from lib.agnostic_tokens import load_tokens_config
    cfg = load_tokens_config(repo_root())        # đã bơm pattern từ registry
    cfg["_derived"]["warnings"]                  # điều cần người xử lý

CLI (tự kiểm nhanh):
    python scripts/lib/agnostic_tokens.py
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

TOKENS_REL = "config/agnostic_tokens.json"
PROJECTS_REL = "config/projects.json"
MARKETS_REL = "config/markets.json"


class TokensConfigError(RuntimeError):
    """Khai báo thiếu hoặc hỏng — báo rõ thay vì đoán."""


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env).resolve()
    return Path(__file__).resolve().parent.parent.parent


def _read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError as exc:
        raise TokensConfigError(f"Không tìm thấy {path.name} — file khai báo PHẢI được commit.") from exc
    except Exception as exc:
        raise TokensConfigError(f"Không đọc được {path}: {exc}") from exc


def _market_codes(root: Path) -> set:
    """Mã thị trường (kể cả nhóm gộp + thị trường chưa bật) — dùng để dò va chạm."""
    try:
        data = _read_json(root / MARKETS_REL)
    except TokensConfigError:
        return set()
    return {str(m.get("code", "")).upper() for m in (data.get("markets") or []) if m.get("code")}


def _iter_projects(projects_cfg: dict, scope: str):
    """Sinh (code, khối khai báo). scope='all' = mọi mã đã khai (kể cả active=false):
    token của bất kỳ sản phẩm nào cũng không được nằm ở tầng dùng chung."""
    for code, spec in (projects_cfg.get("projects") or {}).items():
        if scope == "active" and not spec.get("active"):
            continue
        yield code, (spec or {})


def _as_list(val) -> list:
    if val is None:
        return []
    if isinstance(val, (list, tuple)):
        return [v for v in val if v not in (None, "")]
    return [val]


def _fill(template: str, *, raw: str) -> str:
    """Điền một giá trị vào khuôn pattern. `{escaped}` = đã escape regex, `{raw}` = nguyên văn."""
    return template.replace("{escaped}", re.escape(str(raw))).replace("{raw}", str(raw))


def derive_patterns(tokens_cfg: dict, root: Path) -> dict:
    """Trả {class_name: [pattern...]} sinh từ registry, kèm cảnh báo.

    Không ném lỗi khi registry thiếu trường — trường thiếu chỉ nghĩa là không sinh
    được pattern cho lớp đó, và điều đó được ghi vào `warnings` để thấy được.
    """
    spec = tokens_cfg.get("derive_from_registry") or {}
    out: dict = {"patterns": {}, "warnings": [], "sources": {}}
    if not spec.get("enabled"):
        return out

    projects_cfg = _read_json(root / PROJECTS_REL)
    scope = spec.get("scope") or "all"
    markets = _market_codes(root)
    projects = list(_iter_projects(projects_cfg, scope))
    if not projects:
        out["warnings"].append(
            f"{PROJECTS_REL} không khai dự án nào (scope={scope}) — không sinh được pattern token nào."
        )
        return out

    for rule in spec.get("rules") or []:
        cname = rule.get("class")
        if not cname:
            out["warnings"].append("Có rule trong derive_from_registry thiếu trường 'class' — bỏ qua.")
            continue
        templates = _as_list(rule.get("templates")) or _as_list(rule.get("template"))
        if not templates:
            out["warnings"].append(f"Rule cho lớp '{cname}' không khai template nào — bỏ qua.")
            continue
        fields = _as_list(rule.get("from_fields"))
        use_code = bool(rule.get("from_code"))
        min_len = int(rule.get("min_length") or 0)
        bucket = out["patterns"].setdefault(cname, [])
        src = out["sources"].setdefault(cname, [])

        for code, proj in projects:
            values: list = []
            if use_code:
                if code.upper() in markets:
                    out["warnings"].append(
                        f"Mã dự án '{code}' trùng mã thị trường trong {MARKETS_REL} → BỎ QUA sinh pattern "
                        f"lớp '{cname}' cho mã này (tránh báo động giả trên tên file theo thị trường). "
                        f"Nên đổi mã dự án cho khỏi trùng."
                    )
                    continue
                values.append(code)
            for f in fields:
                values.extend(_as_list(proj.get(f)))
            if fields and not any(proj.get(f) for f in fields):
                out["warnings"].append(
                    f"Dự án '{code}' ({proj.get('name', '?')}) chưa khai {'/'.join(fields)} "
                    f"→ lớp '{cname}' không có pattern nào cho sản phẩm này."
                )
            for raw in values:
                raw = str(raw).strip()
                if not raw or len(raw) < min_len:
                    continue
                for tpl in templates:
                    pat = _fill(tpl, raw=raw)
                    try:
                        re.compile(pat)
                    except re.error as exc:
                        out["warnings"].append(f"Pattern sinh ra không hợp lệ ({pat}): {exc}")
                        continue
                    if pat not in bucket:
                        bucket.append(pat)
                        src.append({"project": code, "value": raw, "pattern": pat})
    return out


def load_tokens_config(root: Path | None = None) -> dict:
    """Đọc config/agnostic_tokens.json và BƠM pattern sinh từ registry vào token_classes.

    Trả về cfg đã hợp nhất, thêm khoá `_derived` = {patterns, warnings, sources}.
    """
    root = Path(root) if root else repo_root()
    cfg = _read_json(root / TOKENS_REL)
    derived = derive_patterns(cfg, root)
    classes = cfg.setdefault("token_classes", {})
    for cname, pats in derived["patterns"].items():
        if cname not in classes:
            classes[cname] = {"label": f"{cname} (sinh từ registry)", "patterns": [], "severity": "high"}
        existing = classes[cname].setdefault("patterns", [])
        for p in pats:
            if p not in existing:
                existing.append(p)
    cfg["_derived"] = derived
    return cfg


def _selftest(root: Path) -> int:
    """Kiểm hành vi, KHÔNG kiểm con số (con số đổi theo registry là chuyện bình thường)."""
    fails = []
    cfg = load_tokens_config(root)
    derived = cfg.get("_derived") or {}

    if not (cfg.get("derive_from_registry") or {}).get("enabled"):
        fails.append("derive_from_registry chưa bật — cân vẫn đang gõ cứng token 1 sản phẩm.")

    projects = _read_json(root / PROJECTS_REL).get("projects") or {}
    # 1. Mỗi dự án có khai brand_tokens phải sinh ra ít nhất 1 pattern nhận đúng tên đó
    name_pats = [re.compile(p) for p in (cfg["token_classes"].get("product_name", {}).get("patterns") or [])]
    for code, spec in projects.items():
        for tok in _as_list(spec.get("brand_tokens")):
            if not any(rx.search(f"chuỗi thử {tok} trong câu") for rx in name_pats):
                fails.append(f"brand_token '{tok}' của dự án {code} không được lớp product_name nhận ra.")

    # 2. Định danh app phải được nhận ra
    id_pats = [re.compile(p) for p in (cfg["token_classes"].get("app_identity", {}).get("patterns") or [])]
    for code, spec in projects.items():
        for f in ("asc_app_id", "play_package"):
            val = spec.get(f)
            if val and not any(rx.search(str(val)) for rx in id_pats):
                fails.append(f"{f}={val} của dự án {code} không được lớp app_identity nhận ra.")

    # 3. Mã dự án dạng tên file phải bị bắt (trừ mã trùng mã thị trường — cố ý bỏ)
    markets = _market_codes(root)
    code_pats = [re.compile(p) for p in (cfg["token_classes"].get("project_code", {}).get("patterns") or [])]
    for code in projects:
        if code.upper() in markets:
            continue
        probe = f'x = f"{code}_busMetrics_JP.csv"'
        if not any(rx.search(probe) for rx in code_pats):
            fails.append(f"Mã dự án {code} trong khuôn tên file ({probe}) không bị bắt — đúng điểm mù cũ.")

    # 4. Không được bắt chuỗi vô can
    innocent = "market_codes = ['JP', 'VN']  # đọc từ registry"
    for cname in ("product_name", "app_identity", "product_url"):
        for p in (cfg["token_classes"].get(cname, {}).get("patterns") or []):
            if re.compile(p).search(innocent):
                fails.append(f"Lớp {cname} bắt sai chuỗi vô can bằng pattern {p}.")

    print(f"[tokens] dự án khai: {len(projects)} · lớp được bơm: {len(derived.get('patterns') or {})}")
    for cname, pats in (derived.get("patterns") or {}).items():
        print(f"[tokens]   {cname}: +{len(pats)} pattern")
    for w in derived.get("warnings") or []:
        print(f"[tokens] LƯU Ý: {w}")
    if fails:
        for f in fails:
            print(f"[tokens] FAIL: {f}", file=sys.stderr)
        return 1
    print("[tokens] selftest OK")
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(_selftest(repo_root()))
