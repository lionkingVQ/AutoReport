#!/usr/bin/env python3
"""Dựng thư mục làm việc cho một sản phẩm — `products/<MÃ>/` từ khung mẫu.

Vì sao có script này (kế hoạch đa sản phẩm, G1): thêm sản phẩm vào repo phải là việc
"khai báo + một lệnh", không phải "tạo tay 6 thư mục rồi nhớ đủ file .gitkeep". Bộ giải
đường dẫn (`scripts/product.py`) CỐ Ý không tự tạo thư mục khi đọc — im lặng tạo thư mục
rỗng là cách nhanh nhất để sinh ra "Data Gap giả".

Chỉ dùng thư viện chuẩn (giữ zero-setup).

Ngoài thư mục, script còn CHÉP KHUNG MẦM từ `templates/product-seed/` (tri thức trống,
brand token trống, README từng vùng) — chỉ chép file CHƯA CÓ, không bao giờ ghi đè. Nhờ
vậy bản engine giao cho đội khác không bị rỗng trơn: họ có form để điền thay vì phải đoán
cần viết gì. Bỏ khung mầm bằng `--no-seed`.

CLI:
    python scripts/product_init.py <MÃ>            # dựng thư mục + chép khung mầm
    python scripts/product_init.py <MÃ> --no-seed  # chỉ dựng thư mục
    python scripts/product_init.py <MÃ> --check    # chỉ kiểm, không ghi (exit 1 nếu thiếu)
    python scripts/product_init.py --all           # dựng cho mọi sản phẩm đang hoạt động
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from product import AREAS, ProductError, is_migrated  # noqa: E402
from registry import project, project_codes, repo_root  # noqa: E402

# Thư mục con của knowledge-base thuộc riêng sản phẩm (phần dùng chung ở gốc repo).
KB_SUBDIRS = ["actions", "brand", "data-notes", "insights", "product", "resources", "strategy"]

# Khung mầm chép vào cây sản phẩm mới. KHÔNG ghi đè file đã có.
SEED_DIR = "templates/product-seed"

README_TMPL = """# {name} ({code}) — thư mục làm việc của sản phẩm

> **Loại:** Product Info
> **Cập nhật:** tự dựng bởi `python scripts/product_init.py {code}`
> Mọi thứ RIÊNG của sản phẩm này sống ở đây. Engine (`scripts/`, `.claude/`, `tools/`,
> `config/`) dùng chung cho cả danh mục và **không** được mang tên sản phẩm.

---

## Trong thư mục có gì

| Thư mục | Chứa gì |
|---|---|
| `Raw Data/` | Dữ liệu thô của sản phẩm này (immutable — không sửa tay) |
| `Audited/` | Dữ liệu đã phân loại (đầu ra của `scripts/`) |
| `Reports/` | Báo cáo theo bộ phận |
| `Finalized/` | File đã chốt |
| `knowledge-base/` | Tri thức riêng sản phẩm: định vị, insight, gói/giá, mùa vụ, action |
| `product-info/` | Brand guideline, brand token, font, mascot, KPI, spec ảnh store |

Tri thức DÙNG CHUNG mọi sản phẩm (framework, phương pháp, KOL, benchmark ngành) nằm ở
`knowledge-base/` gốc repo — đừng nhân bản vào đây.

Dữ liệu **không thuộc riêng sản phẩm nào** (thị phần/đối thủ theo dọc ngành, tỷ giá, xu
hướng tìm kiếm) nằm ở `Raw Data/` gốc repo, khai trong `config/data_scopes.json`.

## Cần điền gì để sản phẩm chạy được

Xem [`docs/add-new-product.md`](../../docs/add-new-product.md).
"""


def target_dirs(code: str) -> list:
    root = repo_root()
    base = root / "products" / code
    out = [base]
    for key, name in AREAS.items():
        out.append(base / name)
        if key == "kb":
            out += [base / name / sub for sub in KB_SUBDIRS]
    return out


def seed(code: str) -> list:
    """Chép khung mầm vào cây sản phẩm. Trả danh sách file vừa chép.

    Chỉ chép file CHƯA TỒN TẠI — chạy lại nhiều lần luôn an toàn, và không bao giờ đè
    lên tri thức người dùng đã viết.
    """
    root = repo_root()
    src = root / SEED_DIR
    if not src.is_dir():
        return []
    dst_root = root / "products" / code
    copied = []
    for f in sorted(src.rglob("*")):
        if not f.is_file() or f.name == ".gitkeep":
            continue
        rel = f.relative_to(src)
        dst = dst_root / rel
        if dst.exists():
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, dst)
        copied.append(dst.relative_to(root).as_posix())
    return copied


def init(code: str, check: bool) -> list:
    """Trả danh sách thư mục còn thiếu (sau khi tạo, nếu không phải --check)."""
    root = repo_root()
    proj = project(code)
    missing = [d for d in target_dirs(code) if not d.is_dir()]
    if check:
        return missing
    for d in target_dirs(code):
        d.mkdir(parents=True, exist_ok=True)
        keep = d / ".gitkeep"
        if not any(p for p in d.iterdir() if p.name != ".gitkeep") and not keep.exists():
            keep.write_text("", encoding="utf-8")
    readme = root / "products" / code / "README.md"
    if not readme.exists():  # noqa: SIM102 — README gốc luôn ghi trước khung mầm
        readme.write_text(README_TMPL.format(code=code, name=proj.get("name") or code), encoding="utf-8")
    return [d for d in target_dirs(code) if not d.is_dir()]


def main() -> int:
    ap = argparse.ArgumentParser(description="Dựng thư mục làm việc cho sản phẩm")
    ap.add_argument("code", nargs="?", help="mã sản phẩm trong config/projects.json")
    ap.add_argument("--all", action="store_true", help="mọi sản phẩm đang hoạt động")
    ap.add_argument("--check", action="store_true", help="chỉ kiểm, không ghi")
    ap.add_argument("--no-seed", action="store_true",
                    help=f"không chép khung mầm từ {SEED_DIR}/")
    args = ap.parse_args()

    if not args.code and not args.all:
        ap.error("cần <MÃ> hoặc --all")

    codes = project_codes(active_only=True) if args.all else [str(args.code).strip().upper()]
    rc = 0
    for code in codes:
        try:
            missing = init(code, args.check)
        except ProductError as exc:
            print(f"[product-init] {code}: {exc}", file=sys.stderr)
            rc = 1
            continue
        except Exception as exc:
            print(f"[product-init] {code}: {exc}", file=sys.stderr)
            rc = 1
            continue
        if missing:
            print(f"[product-init] {code}: còn thiếu {len(missing)} thư mục:", file=sys.stderr)
            for d in missing:
                print(f"  - {d.relative_to(repo_root()).as_posix()}", file=sys.stderr)
            rc = 1
            continue

        seeded = []
        if not args.check and not args.no_seed:
            try:
                seeded = seed(code)
            except Exception as exc:
                print(f"[product-init] {code}: chép khung mầm lỗi — {exc}", file=sys.stderr)
                rc = 1
        state = "đủ" if args.check else "đã dựng"
        extra = f", chép {len(seeded)} file khung mầm" if seeded else ""
        print(f"[product-init] {code}: {state} ({len(target_dirs(code))} thư mục{extra})")

    if not args.check:
        try:
            pending = [name for key, name in AREAS.items() if not is_migrated(key)]
            if pending:
                print("[product-init] LƯU Ý: các vùng chưa dời sang bố cục sản phẩm "
                      f"({', '.join(pending)}) — bộ giải vẫn trả đường dẫn cũ cho tới khi cờ "
                      "`migrated` trong config/data_scopes.json được bật.")
        except Exception:
            pass
    return rc


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(main())
