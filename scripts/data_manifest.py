#!/usr/bin/env python3
"""SỔ TAY DỮ LIỆU — git giữ danh mục, kho ngoài giữ byte.

Vì sao có script này (kế hoạch đa sản phẩm, hạng mục 7):
Dữ liệu thô đang nằm trong git. Một sản phẩm thì còn chịu được; danh mục nhiều sản phẩm thì
mỗi lần thêm là repo phồng thêm, và git **không bao giờ quên** — người mới clone tải cả lịch
sử. Nhưng gỡ dữ liệu ra khỏi repo mà không để lại gì thì sinh lỗi ngược, còn tệ hơn: skill quét
thư mục, không thấy file, kết luận **"chưa có data"** rồi đi kéo lại thứ đang có sẵn ở kho ngoài.

Sổ tay này là mảnh còn lại trong git: mỗi dòng nói **file nào, nặng bao nhiêu, mã băm gì, thuộc
sản phẩm/ngành nào, kéo lại bằng cách nào**. Nhờ vậy repo vẫn BIẾT dữ liệu tồn tại mà không
phải chứa nó, và `data_sync.py` biết chính xác phải kéo gì về.

Sổ tay là dữ liệu SẮP THỨ TỰ theo đường dẫn (JSONL) để diff git đọc được từng dòng.

CLI:
    python scripts/data_manifest.py --build                 # quét nhánh đã khai → ghi sổ
    python scripts/data_manifest.py --build --only "Raw Data/Market Metrics/**"
    python scripts/data_manifest.py --verify                # so sổ với đĩa (không sửa gì)
    python scripts/data_manifest.py --list --missing        # file có trong sổ nhưng KHÔNG có trên đĩa
    python scripts/data_manifest.py --selftest
"""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from registry import repo_root  # noqa: E402

LAKE_REL = "config/data_lake.json"
CHUNK = 1 << 20


def load_lake(root: Path | None = None) -> dict:
    root = root or repo_root()
    path = root / LAKE_REL
    if not path.exists():
        raise SystemExit(
            f"[manifest] Không tìm thấy {LAKE_REL} — file khai kho dữ liệu ngoài PHẢI được commit."
        )
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise SystemExit(f"[manifest] Không đọc được {LAKE_REL}: {exc}")


def managed_globs(lake: dict) -> list:
    out = []
    for item in lake.get("managed") or []:
        g = str((item or {}).get("glob") or "").strip()
        if g:
            out.append(g)
    if not out:
        raise SystemExit(
            f"[manifest] {LAKE_REL} chưa khai nhánh nào trong `managed` — không có gì để lập sổ. "
            "Khai glob + lý do trước (chỉ nhánh khai ở đó mới được đẩy ra kho ngoài)."
        )
    return out


def is_managed(rel: str, globs: list) -> bool:
    rel = rel.replace("\\", "/")
    return any(fnmatch.fnmatch(rel, g) for g in globs)


def iter_managed_files(root: Path, globs: list):
    """Quét đĩa theo glob đã khai. Bỏ thư mục rác để không lập sổ cho thứ tái tạo được."""
    skip_dirs = {".git", "node_modules", "__pycache__", ".venv", "_filtered"}
    for g in globs:
        # Tách phần tiền tố tĩnh để không phải quét cả repo cho từng glob.
        parts = g.replace("\\", "/").split("/")
        static = []
        for p in parts:
            if any(ch in p for ch in "*?["):
                break
            static.append(p)
        base = root.joinpath(*static) if static else root
        if not base.exists():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in skip_dirs]
            for fn in filenames:
                p = Path(dirpath) / fn
                rel = p.relative_to(root).as_posix()
                if is_managed(rel, [g]):
                    yield p, rel


def file_hash(path: Path, algo: str = "sha256") -> str:
    h = hashlib.new(algo)
    with path.open("rb") as fh:
        while True:
            b = fh.read(CHUNK)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def entry_for(path: Path, rel: str, algo: str, lake: dict) -> dict:
    st = path.stat()
    return {
        "path": rel,
        "size": st.st_size,
        "hash": f"{algo}:{file_hash(path, algo)}",
        "scope": scope_of(rel),
        "object": None,  # data_sync điền khi đẩy lên kho
    }


def scope_of(rel: str) -> str:
    """Nhãn phạm vi đọc từ chính đường dẫn — để người đọc sổ biết dữ liệu này của ai.

    KHÔNG suy diễn gì thêm: `products/<MÃ>/…` là của một sản phẩm; nhánh dọc ngành mang tên
    ngành ở đường dẫn; còn lại là dùng chung.
    """
    parts = rel.split("/")
    if len(parts) > 2 and parts[0] == "products":
        return f"product:{parts[1]}"
    if len(parts) > 3 and parts[0] == "Raw Data" and parts[1] == "Market Metrics":
        return f"vertical:{parts[2]}"
    if "research_voice" in parts:
        i = parts.index("research_voice")
        if i + 1 < len(parts):
            return f"vertical:{parts[i + 1]}"
    return "shared"


def read_manifest(root: Path, rel: str) -> dict:
    path = root / rel
    out = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            e = json.loads(line)
        except Exception:
            continue
        if e.get("path"):
            out[e["path"]] = e
    return out


def write_manifest(root: Path, rel: str, entries: dict) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(entries[k], ensure_ascii=False, sort_keys=True) for k in sorted(entries)]
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8", newline="\n")
    return path


def build(root: Path, lake: dict, only: str | None = None) -> tuple[dict, dict]:
    globs = managed_globs(lake)
    if only:
        globs = [g for g in globs if fnmatch.fnmatch(g, only) or g.startswith(only.rstrip("*"))] or [only]
    algo = (lake.get("policy") or {}).get("hash") or "sha256"
    man_rel = lake.get("manifest") or "manifests/data-lake.jsonl"
    old = read_manifest(root, man_rel)
    new = dict(old) if only else {}
    stats = {"scanned": 0, "added": 0, "updated": 0, "unchanged": 0, "bytes": 0}
    for p, rel in iter_managed_files(root, globs):
        stats["scanned"] += 1
        st = p.stat()
        prev = old.get(rel)
        if prev and prev.get("size") == st.st_size:
            # Cùng kích thước → giữ mã băm cũ (băm lại 250 MB mỗi lần chạy là vô ích).
            new[rel] = prev
            stats["unchanged"] += 1
            stats["bytes"] += st.st_size
            continue
        e = entry_for(p, rel, algo, lake)
        if prev:
            e["object"] = prev.get("object")
            stats["updated"] += 1
        else:
            stats["added"] += 1
        new[rel] = e
        stats["bytes"] += st.st_size
    return new, stats


def verify(root: Path, lake: dict, deep: bool = False) -> dict:
    man_rel = lake.get("manifest") or "manifests/data-lake.jsonl"
    entries = read_manifest(root, man_rel)
    res = {"total": len(entries), "missing": [], "size_changed": [], "hash_changed": [], "untracked": []}
    for rel, e in entries.items():
        p = root / rel
        if not p.exists():
            res["missing"].append(rel)
            continue
        if p.stat().st_size != e.get("size"):
            res["size_changed"].append(rel)
            continue
        if deep and e.get("hash"):
            algo, _, want = str(e["hash"]).partition(":")
            if file_hash(p, algo) != want:
                res["hash_changed"].append(rel)
    globs = managed_globs(lake)
    for _p, rel in iter_managed_files(root, globs):
        if rel not in entries:
            res["untracked"].append(rel)
    return res


def _selftest() -> int:
    """Ca thử trên cây giả trong thư mục tạm — không đụng repo thật."""
    import shutil
    import tempfile

    ok = True

    def chk(label, cond, extra=""):
        nonlocal ok
        print(f"  {'OK  ' if cond else 'FAIL'} {label} {extra}")
        ok = ok and bool(cond)

    tmp = Path(tempfile.mkdtemp(prefix="manifest_selftest_"))
    try:
        (tmp / "Raw Data/Market Metrics/ja/2026/AppTweak/_raw").mkdir(parents=True)
        (tmp / "Raw Data/Market Metrics/ja/2026/AppTweak/_raw/a.json").write_text("{}", encoding="utf-8")
        (tmp / "Raw Data/Market Metrics/ja/2026/AppTweak/kw.csv").write_text("a,b\n1,2\n", encoding="utf-8")
        (tmp / "products/MA/Raw Data/Social Data/_media_cache").mkdir(parents=True)
        (tmp / "products/MA/Raw Data/Social Data/_media_cache/v.mp4").write_bytes(b"x" * 100)

        lake = {
            "manifest": "manifests/data-lake.jsonl",
            "policy": {"hash": "sha256"},
            "managed": [
                {"glob": "Raw Data/Market Metrics/*/*/AppTweak/_raw/**"},
                {"glob": "products/*/Raw Data/Social Data/_media_cache/**"},
            ],
        }
        entries, stats = build(tmp, lake)
        chk("chỉ lập sổ nhánh ĐÃ KHAI (không gom file ngoài glob)", stats["scanned"] == 2, f"{stats['scanned']} file")
        chk("không lập sổ cho CSV đã chuẩn hoá ngoài glob",
            all("kw.csv" not in k for k in entries))
        chk("nhãn phạm vi đọc từ đường dẫn: dọc ngành",
            entries["Raw Data/Market Metrics/ja/2026/AppTweak/_raw/a.json"]["scope"] == "vertical:ja")
        chk("nhãn phạm vi đọc từ đường dẫn: sản phẩm",
            entries["products/MA/Raw Data/Social Data/_media_cache/v.mp4"]["scope"] == "product:MA")
        write_manifest(tmp, lake["manifest"], entries)

        res = verify(tmp, lake, deep=True)
        chk("sổ vừa lập phải sạch", res["missing"] == [] and res["hash_changed"] == [] and res["untracked"] == [])

        (tmp / "Raw Data/Market Metrics/ja/2026/AppTweak/_raw/a.json").unlink()
        res = verify(tmp, lake)
        chk("mất file trên đĩa → BÁO THIẾU (không im lặng coi như chưa có data)",
            res["missing"] == ["Raw Data/Market Metrics/ja/2026/AppTweak/_raw/a.json"])

        (tmp / "Raw Data/Market Metrics/ja/2026/AppTweak/_raw/a.json").write_text("{ }", encoding="utf-8")
        res = verify(tmp, lake, deep=True)
        chk("file đổi nội dung → BÁO KHÁC (băm hoặc kích thước)",
            bool(res["hash_changed"] or res["size_changed"]))

        (tmp / "Raw Data/Market Metrics/ja/2026/AppTweak/_raw/b.json").write_text("{}", encoding="utf-8")
        res = verify(tmp, lake)
        chk("file mới chưa vào sổ → BÁO CHƯA THEO DÕI",
            res["untracked"] == ["Raw Data/Market Metrics/ja/2026/AppTweak/_raw/b.json"])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Sổ tay dữ liệu ngoài git")
    ap.add_argument("--build", action="store_true", help="quét đĩa → ghi sổ")
    ap.add_argument("--verify", action="store_true", help="so sổ với đĩa")
    ap.add_argument("--deep", action="store_true", help="kiểm cả mã băm (chậm)")
    ap.add_argument("--list", action="store_true", help="in nội dung sổ")
    ap.add_argument("--missing", action="store_true", help="chỉ in file trong sổ mà đĩa không có")
    ap.add_argument("--only", help="giới hạn theo một glob đã khai")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return _selftest()

    root = repo_root()
    lake = load_lake(root)
    man_rel = lake.get("manifest") or "manifests/data-lake.jsonl"

    if args.build:
        entries, stats = build(root, lake, args.only)
        path = write_manifest(root, man_rel, entries)
        gb = stats["bytes"] / (1024 ** 3)
        print(f"[manifest] {path.relative_to(root).as_posix()}: {len(entries)} file "
              f"({gb:.2f} GB) — thêm {stats['added']}, cập nhật {stats['updated']}, giữ nguyên {stats['unchanged']}")
        return 0

    if args.verify:
        res = verify(root, lake, deep=args.deep)
        if args.json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            print(f"[manifest] sổ có {res['total']} file")
            for key, label in (("missing", "trong sổ mà đĩa KHÔNG có"),
                               ("size_changed", "khác kích thước"),
                               ("hash_changed", "khác mã băm"),
                               ("untracked", "trên đĩa mà sổ chưa có")):
                items = res[key]
                print(f"  {len(items):5d}  {label}")
                for x in items[:5]:
                    print(f"         - {x}")
                if len(items) > 5:
                    print(f"         … +{len(items) - 5}")
        bad = res["missing"] or res["size_changed"] or res["hash_changed"] or res["untracked"]
        return 1 if bad else 0

    entries = read_manifest(root, man_rel)
    if args.missing:
        entries = {k: v for k, v in entries.items() if not (root / k).exists()}
    if args.json:
        print(json.dumps(list(entries.values()), ensure_ascii=False, indent=2))
        return 0
    total = sum(int(e.get("size") or 0) for e in entries.values())
    print(f"[manifest] {len(entries)} file · {total / (1024 ** 3):.2f} GB")
    for k in list(entries)[:20]:
        e = entries[k]
        print(f"  {e.get('scope', '?'):12s} {int(e.get('size') or 0) / 1024:9.0f} KB  {k}")
    if len(entries) > 20:
        print(f"  … +{len(entries) - 20} file")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
