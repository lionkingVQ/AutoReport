#!/usr/bin/env python3
"""Sinh bảng Data Registry từ thực tế thư mục `Raw Data/` — chống Data Gap giả.

Vì sao có script này (docs/plan-product-agnostic-migration.md, P1-6):
CLAUDE.md ra lệnh "BẮT BUỘC đọc Data Registry trước khi ghi không-có-data", nhưng
bảng đó viết tay và đã lệch thực tế — thiếu hẳn 2 thư mục dữ liệu đang dùng. Hệ quả
là skill kết luận "không có data" cho thứ đang nằm sẵn trên đĩa (Data Gap giả).

Bảng nay được SINH RA từ đĩa, đặt ở knowledge-base/data-notes/data-registry.md.
CLAUDE.md giữ nguyên câu mệnh lệnh, chỉ trỏ sang file này.

Chỉ dùng thư viện chuẩn Python (zero-setup).

CLI:
    python scripts/data_registry_scan.py            # ghi knowledge-base/data-notes/data-registry.md
    python scripts/data_registry_scan.py --stdout   # in ra màn hình, không ghi file
    python scripts/data_registry_scan.py --check    # exit 1 nếu file hiện tại đã lệch đĩa
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

REPO_ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[1])

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import ProductError, focus, kb_dir, raw_dir  # noqa: E402  (đặt sau sys.path là có chủ ý)

# Vì sao đi qua bộ giải product thay vì hằng số (kế hoạch đa sản phẩm, G0-4b):
# `RAW = REPO_ROOT / "Raw Data"` gõ cứng nghĩa là sau khi dữ liệu dời vào
# `products/<MÃ>/Raw Data/`, bảng này sinh ra RỖNG — và bảng rỗng chính là
# "Data Gap giả" mà script được viết ra để diệt (skill kết luận không-có-data
# cho 1,2 GB đang nằm trên đĩa). Đọc qua bộ giải thì cả hai bố cục đều đúng.
try:
    PRODUCT = focus()
except ProductError as _exc:
    # Fail-loud NHƯNG đọc được: chốt sản phẩm ở cấp module nghĩa là thiếu mã thì cả
    # `--help` cũng nổ ra một traceback. Traceback không phải "báo lỗi rõ" — nó chôn
    # câu hướng dẫn xuống dưới 8 dòng stack. In thẳng thông điệp của bộ chốt rồi thoát 2.
    print(f"[data-registry] {_exc}", file=sys.stderr)
    raise SystemExit(2)
RAW = raw_dir(code=PRODUCT)
OUT = kb_dir("data-notes", "data-registry.md", code=PRODUCT)

SKIP_DIRS = {"_filtered", "_cache", "__pycache__", ".git"}
DATE_RE = re.compile(r"(20\d{2})[-_]?(\d{2})?[-_]?(\d{2})?")

# Dòng bảng thư mục: `| \`<nhãn>/\` | file | dung lượng | định dạng | năm | file mới nhất |`
ROW_RE = re.compile(r"^\|\s*`.+/`\s*\|")
# Dòng file rời: `- \`<tên>\` (<n> KB)` — dung lượng cũng phụ thuộc máy, xem _signature().
LOOSE_RE = re.compile(r"^(- `[^`]+`) \(\d[\d.,]*\s[KMG]?B\)$")


def _signature(text: str) -> str:
    """Bản rút gọn của bảng DÙNG ĐỂ SO SÁNH — bỏ mọi cột phụ thuộc MÁY. Bảng render cho
    người đọc vẫn giữ đủ cột; chỉ phép so của `--check` là hẹp hơn.

    VÌ SAO phải hẹp: hai cột không tái lập được từ nội dung git, nên `--check` đỏ giả trên
    máy nào cũng vậy sau mỗi lượt pull/checkout (đo được: 13/13 sản phẩm đỏ ngay sau lượt
    ghép, dù không thiếu dữ liệu gì) — đúng thứ mà "pull về là chạy" cấm, và báo động giả
    lặp lại sẽ khiến người ta bỏ qua lúc bảng lệch THẬT:
      · "File mới nhất" lấy `st.st_mtime`, mà git KHÔNG giữ mtime → mọi checkout reset về
        giờ checkout. Đo: `products/MA/Raw Data/Brand Guideline/` không bị 4 commit ghép
        đụng tới, nhưng cả 4 file mtime 2026-08-24 08:59:0x (đồng loạt tới từng giây = dấu
        vết ghi lại cả cây) trong khi bảng đã commit ghi 2026-08-23.
      · "Dung lượng" đổi theo CRLF↔LF. Đo: `products/TS/Raw Data/Business Metrics` trên
        đĩa (LF) = 221.215 byte → in "216 KB"; cộng 3.827 dòng nếu là CRLF = 225.042 byte
        → in "220 KB" = ĐÚNG con số bảng đã commit. `.gitattributes` khai `*.csv text
        eol=lf` còn script pull ghi CRLF, nên hai bên không bao giờ khớp byte.
    Chuẩn hoá dung lượng theo kiểu git (trừ số dòng cho file văn bản) thì chính xác hơn
    nhưng phải đọc toàn bộ byte — riêng `Raw Data/Market Metrics/ja/` đã 267 MB × 13 sản
    phẩm — nên không đáng cho một cột chỉ để người đọc ước lượng.

    Còn lại trong chữ ký là thứ CÓ NGHĨA và tái lập được: thêm/mất thư mục, đổi số file,
    đổi định dạng, đổi năm có data, đổi cột của file mẫu.
    """
    out = []
    for ln in text.split("\n"):
        if ln.startswith("> **Cập nhật:**"):
            continue  # ngày sinh bảng, đổi mỗi ngày
        if ROW_RE.match(ln):
            c = ln.split("|")
            if len(c) >= 7:
                ln = f"|{c[1]}|{c[2]}|{c[4]}|{c[5]}|"  # bỏ cột 3 (dung lượng) + cột 6 (file mới nhất)
        else:
            m = LOOSE_RE.match(ln)
            if m:
                ln = m.group(1)
        out.append(ln)
    return "\n".join(out)


def human_size(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n/1:.0f} {unit}"
        n /= 1024
    return f"{n:.0f} GB"


def scan_dir(d: Path) -> dict:
    files, total, exts, years = 0, 0, {}, set()
    newest = None
    for dirpath, dirnames, filenames in os.walk(d):
        dirnames[:] = [x for x in dirnames if x not in SKIP_DIRS]
        for fn in filenames:
            fp = Path(dirpath) / fn
            try:
                st = fp.stat()
            except OSError:
                continue
            files += 1
            total += st.st_size
            ext = fp.suffix.lower().lstrip(".") or "(không đuôi)"
            exts[ext] = exts.get(ext, 0) + 1
            m = DATE_RE.search(fn)
            if m:
                years.add(m.group(1))
            if newest is None or st.st_mtime > newest:
                newest = st.st_mtime
    return {
        "files": files,
        "size": total,
        "exts": exts,
        "years": sorted(years),
        "newest": dt.date.fromtimestamp(newest).isoformat() if newest else "—",
    }


def csv_columns(path: Path, limit: int = 8) -> str:
    try:
        with path.open("r", encoding="utf-8-sig", newline="", errors="ignore") as fh:
            hdr = next(csv.reader(fh), [])
    except Exception:
        return ""
    hdr = [h.strip() for h in hdr if h.strip()]
    if not hdr:
        return ""
    shown = ", ".join(hdr[:limit])
    return shown + (f" … (+{len(hdr) - limit} cột)" if len(hdr) > limit else "")


def sample_csv(d: Path) -> Path | None:
    for dirpath, dirnames, filenames in os.walk(d):
        dirnames[:] = [x for x in dirnames if x not in SKIP_DIRS]
        for fn in sorted(filenames):
            if fn.lower().endswith(".csv"):
                return Path(dirpath) / fn
    return None


def _shared_families() -> list:
    """Đường dẫn dữ liệu KHÔNG thuộc riêng sản phẩm — ở lại gốc repo.

    Gồm hai loại: (a) cả họ khai scope khác `product` (Market Metrics, FX); (b) thư mục
    CON khai override sang phạm vi khác (xu hướng tìm kiếm, voice cộng đồng, ASA danh mục).
    Thiếu loại (b) là bảng độ phủ báo thiếu vài chục file mà không ai biết vì sao.
    """
    try:
        cfg = json.loads((REPO_ROOT / "config" / "data_scopes.json").read_text(encoding="utf-8-sig"))
    except Exception:
        return []
    default = str(cfg.get("default_scope") or "product")
    out = []
    for fam, spec in (cfg.get("families") or {}).items():
        spec = spec or {}
        if str(spec.get("scope") or default) != "product":
            out.append(fam)
            continue
        for sub, sub_scope in (spec.get("overrides") or {}).items():
            if str(sub_scope) != "product":
                out.append(f"{fam}/{sub}")
    return out


def dir_label(d) -> str:
    """Nhãn thư mục: đường dẫn tương đối (gốc dữ liệu của sản phẩm, hoặc gốc repo nếu dùng chung).

    Chỉ lấy tên lá là không đủ khi dữ liệu dọc ngành chia theo ngành: hai nhánh khác nhau cùng
    có lá `ja/`, bảng ra hai dòng trùng nhãn.
    """
    for base in (RAW, REPO_ROOT):
        try:
            return d.resolve().relative_to(base.resolve()).as_posix()
        except ValueError:
            continue
    return d.name


def build() -> str:
    if not RAW.exists():
        raise SystemExit(
            f"Không thấy {RAW}. Sản phẩm '{PRODUCT}' chưa có thư mục dữ liệu — kiểm cờ migrated "
            "trong config/data_scopes.json hoặc tạo thư mục sản phẩm trước."
        )
    today = dt.date.today().strftime("%d/%m/%Y")
    lines = [
        "# Data Notes — Data Registry (sinh tự động)",
        "",
        f"> **Cập nhật:** {today} | **Sản phẩm:** {PRODUCT} | **Nguồn:** `python scripts/data_registry_scan.py`"
        f" quét thẳng `{RAW.relative_to(REPO_ROOT).as_posix()}/`",
        "> Bảng này **sinh ra từ đĩa**, không viết tay. CLAUDE.md §Data Registry chỉ giữ câu mệnh lệnh"
        " và trỏ về đây — bảng viết tay từng lệch thực tế và đẻ ra \"Data Gap\" giả"
        " (skill kết luận không-có-data cho thứ đang nằm sẵn).",
        "> Chạy lại sau mỗi lần nhận data mới. Kiểm lệch: `python scripts/data_registry_scan.py --check`.",
        "> `--check` **cố ý bỏ qua** cột *Dung lượng* và *File mới nhất*: hai cột đó đổi theo MÁY"
        " (dung lượng theo CRLF↔LF, file mới nhất theo `mtime` mà git không giữ) nên so nguyên văn"
        " sẽ đỏ sau mỗi lượt `git pull`. Cổng chỉ gác phần tái lập được: thư mục, số file, định dạng,"
        " năm có data.",
        "",
        "---",
        "",
        "## Thư mục dữ liệu",
        "",
        "| Thư mục | File | Dung lượng | Định dạng | Năm có data | File mới nhất |",
        "|---|---:|---:|---|---|---|",
    ]
    tops = sorted([p for p in RAW.iterdir() if p.is_dir() and p.name not in SKIP_DIRS], key=lambda x: x.name.lower())
    # Thêm các họ dữ liệu KHÔNG thuộc riêng sản phẩm (scope vertical/global/portfolio khai
    # trong config/data_scopes.json) — chúng ở lại gốc repo nên vòng iterdir trên không thấy.
    seen = {d.resolve() for d in tops}
    for fam in _shared_families():
        head, *tail = str(fam).split("/")
        d = raw_dir(head, *tail, code=PRODUCT)
        if d.is_dir() and d.resolve() not in seen:
            tops.append(d)
            seen.add(d.resolve())
    tops.sort(key=lambda x: dir_label(x).lower())

    details = []
    counted = 0
    for d in tops:
        info = scan_dir(d)
        if not info["files"]:
            continue
        counted += 1
        exts = ", ".join(f"{k} ({v})" for k, v in sorted(info["exts"].items(), key=lambda x: -x[1])[:4])
        years = ", ".join(info["years"]) if info["years"] else "—"
        size_mb = info["size"] / 1048576
        size = f"{size_mb:.1f} MB" if size_mb >= 1 else f"{info['size']/1024:.0f} KB"
        lines.append(f"| `{dir_label(d)}/` | {info['files']} | {size} | {exts} | {years} | {info['newest']} |")
        s = sample_csv(d)
        if s is not None:
            cols = csv_columns(s)
            if cols:
                # Thư mục dùng chung (vertical/global) nằm ngoài gốc dữ liệu của sản phẩm →
                # lấy đường dẫn tương đối với GỐC REPO, không phải với gốc sản phẩm.
                try:
                    rel = s.relative_to(RAW).as_posix()
                except ValueError:
                    rel = s.relative_to(REPO_ROOT).as_posix()
                details.append(f"- **`{dir_label(d)}/`** — mẫu `{rel}`: {cols}")

    loose = sorted([p for p in RAW.iterdir() if p.is_file()], key=lambda x: x.name.lower())
    if loose:
        lines += ["", "## File rời ở gốc `Raw Data/`", ""]
        for f in loose:
            lines.append(f"- `{f.name}` ({f.stat().st_size/1024:.0f} KB)")

    if details:
        lines += ["", "## Cột của file mẫu (để biết data có gì trước khi kết luận thiếu)", ""]
        lines += details

    lines += [
        "",
        "---",
        "",
        "*Sinh bởi `scripts/data_registry_scan.py`. Sửa tay sẽ bị ghi đè ở lần chạy sau.*",
        "",
    ]
    # Hàng rào chống "bảng rỗng trông như sạch": bảng không có thư mục nào KHÔNG BAO GIỜ là
    # trạng thái hợp lệ của repo này. Thà dừng có lý do còn hơn ghi bảng rỗng rồi để skill
    # kết luận "không có data" cho hàng GB đang nằm trên đĩa.
    if counted == 0:
        raise SystemExit(
            f"Quét {RAW.relative_to(REPO_ROOT).as_posix()} không thấy thư mục dữ liệu nào. "
            "Gần như chắc chắn là đọc sai chỗ (cờ migrated trong config/data_scopes.json, "
            "hoặc sai mã sản phẩm) — KHÔNG ghi bảng rỗng."
        )
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Sinh bảng Data Registry từ Raw Data/")
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--stdout", action="store_true", help="in ra màn hình, không ghi file")
    ap.add_argument("--check", action="store_true", help="exit 1 nếu file hiện tại lệch đĩa")
    args = ap.parse_args()

    content = build()
    if args.stdout:
        print(content)
        return 0
    if args.check:
        if not OUT.exists():
            print(f"[data-registry] Chưa có {OUT.relative_to(REPO_ROOT).as_posix()}", file=sys.stderr)
            return 1
        cur = OUT.read_text(encoding="utf-8")
        # So bằng CHỮ KÝ, không so nguyên văn: xem _signature() — hai cột phụ thuộc máy
        # (dung lượng theo CRLF, file mới nhất theo mtime) không tái lập được từ git.
        if _signature(cur) != _signature(content):
            print("[data-registry] Bảng đã LỆCH so với đĩa — chạy `python scripts/data_registry_scan.py`", file=sys.stderr)
            return 1
        print("[data-registry] OK — bảng khớp đĩa.")
        return 0

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(content, encoding="utf-8")
    print(f"[data-registry] Đã ghi {OUT.relative_to(REPO_ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
