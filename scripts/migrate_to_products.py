#!/usr/bin/env python3
"""Dời dữ liệu/báo cáo/tri thức của một sản phẩm sang `products/<MÃ>/` — bằng `git mv`.

Vì sao script này được COMMIT chứ không phải chạy-một-lần-rồi-xoá: nó là **bằng chứng**
của việc di trú (bảng đối chiếu cũ→mới) và là đường lùi (`--reverse`).

Nguyên tắc an toàn:
  * **Chỉ `git mv`, không copy.** Không có bản trùng để phân kỳ; `git revert` là rename ngược.
  * **Một VÙNG một lượt** (`--area`), để cờ `migrated` trong `config/data_scopes.json` bật
    cùng commit. Trạng thái "đã dời 3 vùng, còn 3 vùng" là HỢP LỆ — bộ giải đọc cờ.
  * **Từ chối chạy trên cây bẩn.** `git mv` file đang sửa vẫn chạy, nhưng trộn thay-đổi-nội-dung
    vào commit rename là phá mất bằng chứng "chỉ có R100".
  * **Không ghi đè.** Đích đã tồn tại → dừng. Không có cờ `--force`.
  * `Raw Data/` dời theo TỪNG HỌ, chỉ họ khai `scope: product`; họ vertical/global ở lại gốc.

Chỉ dùng thư viện chuẩn (giữ zero-setup).

CLI:
    python scripts/migrate_to_products.py --plan                    # bảng đối chiếu, không ghi
    python scripts/migrate_to_products.py --area Reports --apply     # dời 1 vùng
    python scripts/migrate_to_products.py --area Reports --verify    # 4 phép kiểm sau khi dời
    python scripts/migrate_to_products.py --reverse --area Reports   # lùi lại
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from product import AREAS  # noqa: E402
from registry import repo_root  # noqa: E402

SCOPES_REL = "config/data_scopes.json"
MAP_REL = "docs/migration/product-layout-map.csv"

# Thứ tự khuyến nghị: rủi ro tăng dần, mỗi vùng một commit.
AREA_ORDER = ["Audited", "Finalized", "Reports", "knowledge-base", "product-info", "Raw Data"]


def sh(args: list, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(args, cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", errors="replace")


def load_scopes(root: Path) -> dict:
    return json.loads((root / SCOPES_REL).read_text(encoding="utf-8-sig"))


def worktree_ready(root: Path) -> list:
    """Điều kiện bắt buộc trước khi dời — kiểm bằng máy, không bằng lời nhắc."""
    problems = []
    st = sh(["git", "status", "--porcelain"], root)
    dirty = [ln for ln in st.stdout.splitlines() if ln.strip()]
    if dirty:
        problems.append(f"cây làm việc chưa sạch ({len(dirty)} mục) — commit hoặc dọn trước khi dời")
    disposable = [str(d).rstrip("/") for d in (load_scopes(root).get("disposable_dirs") or [])]
    ig = sh(["git", "status", "--porcelain", "--ignored"], root)
    ignored_inside = []
    for ln in ig.stdout.splitlines():
        if not ln.startswith("!!"):
            continue
        rel = ln[3:].strip().strip('"').rstrip("/")
        if not any(rel.startswith(a) for a in AREA_ORDER):
            continue
        if any(rel == d or rel.startswith(d + "/") for d in disposable):
            continue  # cache khai là bỏ được — xử lý bằng --drop-cache
        ignored_inside.append(rel)
    if ignored_inside:
        problems.append(
            "có file/thư mục bị gitignore NẰM TRONG vùng sắp dời (không khai là cache bỏ được): "
            + ", ".join(ignored_inside[:5])
            + " — `git mv` bỏ chúng lại ở đường cũ, engine mới sẽ không thấy chúng"
        )
    lp = sh(["git", "config", "core.longpaths"], root)
    if (lp.stdout or "").strip().lower() != "true":
        problems.append("core.longpaths chưa bật (git config core.longpaths true) — đường dẫn dài thêm 1 cấp")
    return problems


def plan_for_area(root: Path, area: str, code: str) -> list:
    """Trả danh sách (nguồn, đích) ở mức THƯ MỤC (git mv cả thư mục, không từng file)."""
    scopes = load_scopes(root)
    pairs: list = []
    if area == "Raw Data":
        fams = scopes.get("families") or {}
        default_scope = scopes.get("default_scope", "product")
        src_root = root / "Raw Data"
        for child in sorted(p for p in src_root.iterdir() if p.is_dir()):
            fam = child.name
            spec = fams.get(fam) or {}
            scope = str(spec.get("scope") or default_scope)
            if scope != "product":
                continue
            pairs.append((f"Raw Data/{fam}", f"products/{code}/Raw Data/{fam}"))
            # Thư mục con khai override sang phạm vi khác → dời trả về gốc sau đó.
            for sub, sub_scope in (spec.get("overrides") or {}).items():
                sub_scope = str(sub_scope)
                if sub_scope == "product":
                    continue
                if not (child / sub).exists():
                    continue
                # `portfolio` về tầng danh mục; `vertical`/`global` ở lại gốc repo.
                dst = (f"Portfolio/Raw Data/{fam}/{sub}" if sub_scope == "portfolio"
                       else f"Raw Data/{fam}/{sub}")
                pairs.append((f"products/{code}/Raw Data/{fam}/{sub}", dst))
        for f in sorted(p for p in src_root.iterdir() if p.is_file()):
            pairs.append((f"Raw Data/{f.name}", f"products/{code}/Raw Data/{f.name}"))
    elif area == "knowledge-base":
        shared = set(scopes.get("knowledge_base_shared") or [])
        src_root = root / "knowledge-base"
        for child in sorted(p for p in src_root.iterdir()):
            if child.name in shared:
                continue
            if child.name == "README.md":
                continue
            pairs.append((f"knowledge-base/{child.name}", f"products/{code}/knowledge-base/{child.name}"))
    elif area == "product-info":
        pairs.append(("references/product-info", f"products/{code}/product-info"))
    else:
        # Thư mục thuộc tầng danh mục (so ngang nhiều sản phẩm) đi về Portfolio/, không vào
        # products/<MÃ>/ — dữ liệu đó không thuộc sản phẩm nào.
        port = [p for p in (scopes.get("portfolio_dirs") or []) if str(p).startswith(area + "/")]
        for rel in sorted(port):
            if (root / rel).exists():
                pairs.append((rel, f"Portfolio/{rel}"))
        remaining = [
            p for p in sorted((root / area).iterdir())
            if f"{area}/{p.name}" not in set(port)
        ] if (root / area).is_dir() else []
        if port:
            for p in remaining:
                pairs.append((f"{area}/{p.name}", f"products/{code}/{area}/{p.name}"))
        else:
            pairs.append((area, f"products/{code}/{area}"))
    return pairs


def do_move(root: Path, pairs: list, apply: bool) -> int:
    rc = 0
    rows = []
    for src, dst in pairs:
        s, d = root / src, root / dst
        if not s.exists():
            print(f"  — bỏ qua (không có): {src}")
            continue
        if d.exists():
            print(f"  XX đích đã tồn tại, DỪNG (không ghi đè): {dst}", file=sys.stderr)
            return 2
        rows.append((src, dst))
        if not apply:
            print(f"  → {src}  ==>  {dst}")
            continue
        d.parent.mkdir(parents=True, exist_ok=True)
        r = sh(["git", "mv", src, dst], root)
        if r.returncode != 0:
            print(f"  XX git mv thất bại: {src} → {dst}\n     {r.stderr.strip()[:300]}", file=sys.stderr)
            return 1
        print(f"  ✓ {src}  ==>  {dst}")
    if apply and rows:
        mp = root / MAP_REL
        mp.parent.mkdir(parents=True, exist_ok=True)
        exists = mp.exists()
        with mp.open("a", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            if not exists:
                w.writerow(["old_path", "new_path"])
            w.writerows(rows)
        print(f"  ghi bảng đối chiếu: {MAP_REL} (+{len(rows)} dòng)")
    return rc


def set_flag(root: Path, area: str, value: bool) -> None:
    p = root / SCOPES_REL
    cfg = json.loads(p.read_text(encoding="utf-8-sig"))
    cfg.setdefault("migrated", {})[area] = value
    p.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"  cờ migrated['{area}'] = {str(value).lower()}")


def verify(root: Path, expect_total: int | None) -> int:
    """4 phép kiểm — bắt đúng lớp lỗi 'dời xong mà đổi nội dung / bung gitignore'."""
    bad = 0
    st = sh(["git", "diff", "--cached", "--numstat"], root)
    # `-\t-\t` = file NHỊ PHÂN (png/xlsx) — git không đếm dòng cho chúng. Không phải "đổi nội
    # dung"; phép kiểm rename 100% ngay dưới mới là chỗ bắt thay đổi nội dung của file nhị phân.
    changed = [
        ln for ln in st.stdout.splitlines()
        if ln.strip() and not ln.startswith("0\t0\t") and not ln.startswith("-\t-\t")
    ]
    if changed:
        print(f"  XX có {len(changed)} file ĐỔI NỘI DUNG trong lượt dời (phải là 0):", file=sys.stderr)
        for ln in changed[:5]:
            print(f"     {ln}", file=sys.stderr)
        bad += 1
    else:
        print("  ✓ 0 byte nội dung thay đổi")

    ns = sh(["git", "diff", "--cached", "--name-status", "-M100%"], root)
    lines = [ln for ln in ns.stdout.splitlines() if ln.strip()]
    non_rename = [ln for ln in lines if not ln.startswith("R100")]
    if non_rename:
        print(f"  XX có {len(non_rename)} mục KHÔNG phải rename 100%:", file=sys.stderr)
        for ln in non_rename[:5]:
            print(f"     {ln}", file=sys.stderr)
        bad += 1
    else:
        print(f"  ✓ toàn bộ {len(lines)} mục là rename 100%")

    ls = sh(["git", "ls-files"], root)
    total = len([ln for ln in ls.stdout.splitlines() if ln.strip()])
    if expect_total is not None and total != expect_total:
        print(f"  XX số file trong git đổi: {expect_total} → {total} "
              "(tăng = luật .gitignore bị lệch neo, file rác đã thành trackable)", file=sys.stderr)
        bad += 1
    else:
        print(f"  ✓ số file trong git: {total}" + (" (không đổi)" if expect_total is not None else ""))

    stray = sh(["git", "status", "--porcelain"], root)
    unstaged = [ln for ln in stray.stdout.splitlines() if ln.strip() and not ln.startswith("R ")]
    outside = [ln for ln in unstaged if not ln.startswith(("A ", "D ", "M "))]
    if outside:
        print(f"  ⚠ còn {len(outside)} mục chưa staged — kiểm trước khi commit:", file=sys.stderr)
        for ln in outside[:5]:
            print(f"     {ln}", file=sys.stderr)
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Dời dữ liệu sang bố cục products/<MÃ>/")
    ap.add_argument("--area", choices=AREA_ORDER, help="vùng cần dời")
    ap.add_argument("--product", "-P", help="mã sản phẩm (mặc định: sản phẩm đang focus)")
    ap.add_argument("--plan", action="store_true", help="in kế hoạch, không ghi")
    ap.add_argument("--apply", action="store_true", help="chạy git mv + bật cờ migrated")
    ap.add_argument("--verify", action="store_true", help="4 phép kiểm trên phần đã staged")
    ap.add_argument("--reverse", action="store_true", help="lùi lại (dời ngược + tắt cờ)")
    ap.add_argument("--expect-total", type=int, help="số file trong git trước khi dời (cho --verify)")
    ap.add_argument("--skip-preflight", action="store_true", help="bỏ kiểm điều kiện cây làm việc")
    ap.add_argument("--drop-cache", action="store_true",
                    help="xoá thư mục cache khai trong data_scopes.disposable_dirs trước khi dời")
    args = ap.parse_args()

    root = repo_root()
    from product import focus  # noqa: E402
    code = (args.product or focus()).strip().upper()

    if args.verify:
        return verify(root, args.expect_total)

    if not args.area:
        ap.error("cần --area (hoặc --verify)")

    if args.drop_cache:
        import shutil
        for d in (load_scopes(root).get("disposable_dirs") or []):
            p = root / str(d)
            if p.exists():
                shutil.rmtree(p, ignore_errors=True)
                print(f"[migrate] xoá cache: {d}")

    if args.apply and not args.skip_preflight:
        problems = worktree_ready(root)
        if problems:
            print("[migrate] Chưa đủ điều kiện để dời:", file=sys.stderr)
            for p in problems:
                print(f"  - {p}", file=sys.stderr)
            return 2

    pairs = plan_for_area(root, args.area, code)
    if args.reverse:
        pairs = [(d, s) for s, d in reversed(pairs)]

    print(f"[migrate] Vùng '{args.area}' · sản phẩm {code} · {len(pairs)} thao tác"
          + (" (LÙI LẠI)" if args.reverse else ""))
    rc = do_move(root, pairs, apply=args.apply)
    if rc:
        return rc
    if args.apply:
        set_flag(root, args.area, not args.reverse)
        print("[migrate] Xong. Chạy `--verify --expect-total <N>` rồi commit CẢ hai "
              "(rename + cờ + .gitignore liên quan) trong MỘT commit.")
    else:
        print("[migrate] (kế hoạch — chưa ghi gì)")
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(main())
