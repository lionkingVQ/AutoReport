#!/usr/bin/env python3
"""Nền dùng chung cho bộ dựng ảnh cửa hàng — đường dẫn, khai báo, in tiếng Việt.

KHÔNG chứa tên sản phẩm / mã thị trường / định danh app. Mọi giá trị riêng của sản phẩm
đọc lúc chạy qua `scripts/product.py` và `scripts/registry.py`.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


def utf8_stdout() -> None:
    """Windows mặc định cp1252 — không in được tiếng Việt có dấu."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


utf8_stdout()

SCRIPTS = Path(__file__).resolve().parent.parent
ROOT = SCRIPTS.parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import product  # noqa: E402  (cần sys.path ở trên)

CONTRACT_PATH = ROOT / "config" / "aso_listing.json"
SKILL_TEMPLATES = ROOT / ".claude" / "skills" / "designer-aso" / "templates"
STORE_SPEC_PATH = SKILL_TEMPLATES / "store-spec.json"
ASO_SCRIPTS = SCRIPTS / "aso-screenshot"


class ContractError(RuntimeError):
    """Khai báo thiếu hoặc mâu thuẫn — DỪNG, không đoán."""


def read_json(path: Path) -> dict:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        raise ContractError(f"Không thấy file khai báo: {path}")
    except json.JSONDecodeError as exc:
        raise ContractError(f"File khai báo hỏng cú pháp: {path} — {exc}")


def write_json(path: Path, payload: dict) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def contract() -> dict:
    return read_json(CONTRACT_PATH)


def store_spec() -> dict:
    return read_json(STORE_SPEC_PATH)


def job_dir(job: str, code: str | None = None, ensure: bool = False) -> Path:
    """Thư mục của MỘT lượt chạy — nằm trong cây sản phẩm, không nằm ở gốc repo."""
    rel = contract()["output"]["job_dir"]
    base = product.reports_dir(code=code)
    # job_dir khai dạng "Reports/ASO/_jobs" — bỏ tiền tố "Reports/" vì reports_dir đã trỏ vào đó.
    parts = [p for p in Path(rel).parts if p.lower() != "reports"]
    path = base.joinpath(*parts, job)
    if ensure:
        path.mkdir(parents=True, exist_ok=True)
    return path


# Cơ sở đo của cổng cho khâu DỰNG ẢNH. Phải là `store_presence` (cơ sở KHAI BÁO), KHÔNG
# phải `aso` (cơ sở DỮ LIỆU): dựng ảnh cửa hàng không đọc một con số nào, nên điều kiện
# đúng là "app có mặt trên gian hàng", không phải "đã kéo được analytics về".
# 03/09/2026 — trước khi tách, Panji (PA) có mặt thật trên 4 gian hàng iOS và đủ mọi tài
# nguyên thiết kế vẫn bị cổng trả 0 ô, bộ dựng DỪNG với "không gian hàng nào hợp lệ", chỉ
# vì chìa khoá Apple chưa được cấp quyền tạo yêu cầu báo cáo analytics. Hai việc không
# liên quan nhau. Nhánh ĐỌC SỐ vẫn hỏi `aso` như cũ — guardrail đó không được nới.
GATE_ANALYSIS = "store_presence"


def capability_cells(code: str) -> dict:
    """Ô năng lực do CỔNG cấp — engine không tự đoán sản phẩm có nền tảng nào.

    Tự nhân chéo thị trường × nền tảng sinh ra ô KHÔNG TỒN TẠI (dựng ảnh Apple cho app
    chỉ có Android), rồi báo cáo đọc ra "không có dữ liệu" trong khi sự thật là "chưa
    bao giờ có". Vì vậy danh sách phải do `product_readiness.py` cấp.
    """
    cmd = [sys.executable, str(SCRIPTS / "product_readiness.py"),
           "--product", code, "--cells", "--for", GATE_ANALYSIS, "--json"]
    res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True,
                         encoding="utf-8", errors="replace")
    if res.returncode != 0:
        raise ContractError(
            "Cổng ô năng lực không chạy được — KHÔNG được đoán thay nó.\n"
            f"  lệnh: {' '.join(cmd)}\n  lỗi : {(res.stderr or res.stdout or '').strip()[:400]}")
    try:
        return json.loads(res.stdout)
    except json.JSONDecodeError:
        raise ContractError(f"Cổng ô năng lực trả về thứ không đọc được:\n{res.stdout[:400]}")


def platforms_for(code: str) -> tuple[list[str], list[dict]]:
    """Các nền tảng sản phẩm THẬT SỰ có, kèm danh sách ô bị loại (có lý do)."""
    gate = capability_cells(code)
    norm = lambda v: "android" if str(v).strip().lower() == "adr" else str(v).strip().lower()
    plats = sorted({norm(c.get("platform")) for c in gate.get("cells") or [] if c.get("platform")})
    return plats, list(gate.get("dropped") or [])


def asset_index(locale: str, code: str | None = None) -> dict:
    """Bảng tra ảnh giao diện theo TIỀN TỐ THỨ TỰ, cho một ngôn ngữ.

    Trả {order:int -> [Path…]} đã xếp hạng: bản KHÔNG hậu tố trước, rồi theo phần mở
    rộng ưu tiên, rồi theo tên. Nhờ khớp theo tiền tố mà cùng một luật chạy được cho mọi
    bộ tên màn hình của mọi sản phẩm.
    """
    cfg = contract()["asset"]
    pattern = re.compile(cfg["name_pattern"])
    ext_rank = {e: i for i, e in enumerate(cfg["extension_priority"])}
    base = product.product_info_dir(cfg["locale_dir"], code=code)
    out: dict[int, list[Path]] = {}
    # BẬC ƯU TIÊN THEO THƯ MỤC. `shared/` là đường LÙI khi ngôn ngữ thiếu ảnh — nhưng hàm
    # xếp hạng cũ không có bậc nào cho thư mục, nên ảnh chung và ảnh bản địa tranh chỗ bằng
    # THỨ TỰ BẢNG CHỮ CÁI: đặt một file `01-a-shared.png` vào shared/ là nó thắng
    # `01-hook-dictionary.png` của chính ngôn ngữ, và ảnh sai ngôn ngữ lên thẳng cửa hàng
    # mà không cổng nào thấy. Hôm nay shared/ rỗng ở mọi sản phẩm nên cái bẫy chưa nổ.
    tier_of: dict[Path, int] = {}
    for tier, folder in enumerate((base / locale, base / cfg["fallback_dir"])):
        if not folder.is_dir():
            continue
        for path in sorted(folder.iterdir()):
            if not path.is_file():
                continue
            m = pattern.match(path.name.lower())
            if not m:
                continue
            order = int(m.group("order"))
            tier_of[path] = tier
            out.setdefault(order, []).append(path)
    for order, paths in out.items():
        def rank(p: Path):
            m = pattern.match(p.name.lower())
            qualifier = m.group("qualifier") or ""
            return (
                tier_of.get(p, 9),                       # ngôn ngữ của lượt THẮNG shared/
                0 if (cfg["prefer_unqualified"] and not qualifier) else 1,
                len(qualifier),
                ext_rank.get(m.group("ext"), 99),
                p.name,
            )
        out[order] = sorted(paths, key=rank)
    return out


def screen_catalog(locale: str, code: str | None = None) -> dict:
    """Danh mục màn hình có thật của một ngôn ngữ — tra được bằng TÊN MÀN hoặc TÊN FILE.

    `asset_index` tra theo số thứ tự, hợp với thứ tự mặc định. Nhưng sổ khai dãy bằng TÊN
    màn hình ("jlpt trước, kanji cuối") — con số trong tên file là chuyện của thư viện ảnh,
    người viết brief không cần biết. Danh mục này là cầu nối giữa hai cách gọi đó.

    Trả {"by_screen": {tên màn -> Path tốt nhất}, "by_file": {tên file -> Path},
         "screens": [tên màn theo thứ tự số]}
    """
    import re as _re
    pattern = _re.compile(contract()["asset"]["name_pattern"])
    index = asset_index(locale, code=code)
    by_screen, by_file, screens = {}, {}, []
    for order in sorted(index):
        for path in index[order]:
            m = pattern.match(path.name.lower())
            sid = m.group("screen_id")
            by_file[path.name] = path
            if sid not in by_screen:      # bản xếp hạng cao nhất thắng, xếp hạng đã làm ở trên
                by_screen[sid] = path
                screens.append(sid)
    return {"by_screen": by_screen, "by_file": by_file, "screens": screens}


def rel_to_root(path: Path) -> str:
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return Path(path).as_posix()


def say(msg: str) -> None:
    print(f"[aso-listing] {msg}")
