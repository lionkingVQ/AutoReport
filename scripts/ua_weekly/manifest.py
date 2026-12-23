#!/usr/bin/env python3
"""Sổ nguồn của MỘT tuần — file nào đã được đọc, phiên bản nào, số có đến ngày nào.

VÌ SAO CÓ FILE NÀY. Dựng lại cùng một tuần hai lần có thể ra số khác: bản xuất
"ongoing" của cửa hàng bị ghi lại (Apple/Google chốt lại số của những ngày đã qua),
nên tuần W28 in hôm nay không giống bản in tuần trước. Cấu trúc thì giống, số thì
khác — và trước đây trên trang không có một dấu vết nào nói điều đó.

Sổ nguồn giải quyết ba việc cùng lúc:

  1. **Mốc "số có đến ngày X" tự sinh** — trước đây dòng này do người gõ tay vào
     `week-notes.sources`, gõ sai hoặc bỏ trống thì không ai chặn. Nay mốc lấy từ
     chính dữ liệu đã đọc.
  2. **Phát hiện số bị ghi lại** — so sổ của lần dựng trước với lần này, in ra đúng
     nguồn nào đổi (kèm mã băm cũ → mới) và ghi vào trang.
  3. **Dựng lại được** — biết chính xác lần dựng đó đã đọc file nào, phiên bản nào.

Sổ này KHÔNG chứa giờ dựng: bản HTML phải giống nhau từng byte khi dữ liệu không đổi
(đó là cách duy nhất để biết một thay đổi trên trang là do dữ liệu, không do máy).
Giờ dựng nằm riêng ở `build-stamp.json`.
"""
from __future__ import annotations

import json
from pathlib import Path

from common import ROOT, sha256_lf, sha256_of

FILE = "data_manifest.json"
STAMP = "build-stamp.json"

#: Khoá của khối dấu vết nguồn nhúng trong TỪNG file lát (`*_slices.json`).
PROV_KEY = "_provenance"
#: Số hiệu khuôn — đổi hình dạng khối thì tăng số này để bên đọc biết mà xử.
PROV_SCHEMA = 1
#: Tên thuật toán ghi thẳng vào khối, để bên đọc không phải đoán là băm nguyên byte
#: hay băm sau chuẩn hoá xuống dòng (hai thứ cho kết quả khác nhau, xem `common.sha256_lf`).
PROV_HASH = "sha256-lf"


def weekly_rev() -> tuple:
    """`(băm cây của scripts/ua_weekly ở commit hiện tại, đang-sửa-dở?)`.

    Băm CÂY của riêng gói dựng, KHÔNG phải HEAD của cả kho: sửa một skill marketing
    không liên quan mà làm mọi lát cũ bị coi là "dựng bằng bản khác" thì cổng lại kêu
    oan. Không hỏi được git (không cài git, hoặc thư mục không phải kho) → trả
    `(None, None)`, và bên đọc hiểu là "không xác minh được", không phải "khớp".
    """
    import subprocess

    def _git(*args):
        try:
            r = subprocess.run(["git", *args], cwd=str(ROOT), capture_output=True,
                               text=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return None
        return r.stdout.strip() if r.returncode == 0 else None

    rev = _git("rev-parse", "HEAD:scripts/ua_weekly")
    if rev is None:
        return None, None
    # `rev` là cây ĐÃ COMMIT. Đang sửa dở trong thư mục làm việc thì cây đó không mô tả
    # đúng bộ mã vừa dựng ra lát — phải khai ra, đừng để sổ nguồn nói chắc hơn sự thật.
    dirty = _git("status", "--porcelain", "--", "scripts/ua_weekly")
    return rev, bool(dirty)

# Nhãn tiếng Việt của từng họ nguồn — in ra phần "Nguồn dữ liệu" của báo cáo.
KIND_LABEL = {
    "asc": "App Store Connect — bản xuất theo ngày (iOS)",
    "play_ui": "Play Console — bản xuất giao diện theo nguồn (Android)",
    "play_gcs": "Play Console — bản xuất tự động theo thị trường (Android)",
    "play_gcs_src": "Play Console — bản xuất tự động theo nguồn truy cập (Android)",
    "play_gcs_install": "Play Console — lượt cài trên thiết bị theo thị trường (Android)",
    "asa": "Apple Search Ads",
    "asa_bid": "Apple Search Ads — giá thầu từ khoá theo ngày",
    "google_ads": "Google Ads",
    "google_ads_history": "Google Ads — lịch sử thay đổi cài đặt",
    "meta": "Meta Ads",
    "tiktok": "TikTok Ads",
    "paid_khac": "Kênh quảng cáo khác",
    "fx": "Tỷ giá USD/VND",
}
# Tab nào in dòng nguồn của họ nào. `ov` là tab Overview — nó ghép hai nửa nên phần
# `assemble` của render còn cộng thêm mọi dòng của hai tab kia vào.
KIND_TAB = {
    "asc": "aso", "play_ui": "aso", "play_gcs": "aso", "play_gcs_src": "aso",
    "play_gcs_install": "ov",
    "asa": "paid", "asa_bid": "paid", "google_ads": "paid",
    "google_ads_history": "paid", "meta": "paid", "tiktok": "paid",
    "paid_khac": "paid", "fx": "paid",
}


def rel(path) -> str:
    p = Path(path).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return p.as_posix()


class Recorder:
    """Thu thập nguồn trong MỘT chặng rồi ghi vào sổ chung của tuần."""

    def __init__(self, stage: str):
        self.stage = stage
        self.rows: dict[str, dict] = {}

    def add(self, path, kind: str, *, rows: int | None = None,
            dmin: str | None = None, dmax: str | None = None,
            product: str | None = None, note: str | None = None) -> None:
        """Ghi một file đã đọc. Gọi nhiều lần cho cùng file thì hợp nhất mốc ngày."""
        p = Path(path)
        if not p.exists():
            return
        key = rel(p)
        cur = self.rows.get(key)
        if cur is None:
            # Hai mã băm, hai việc khác nhau — đừng bỏ cái nào:
            #   `sha256`    băm nguyên byte, giữ lại vì sổ cũ trên đĩa đang dùng khoá này;
            #   `sha256_lf` băm SAU khi chuẩn hoá xuống dòng — đây là mã dùng để so
            #               phiên bản dữ liệu, vì `git checkout` viết lại CRLF↔LF
            #               (đo 26/08/2026: 534/726 nguồn lệch byte, 0 nguồn đổi nội dung).
            lf, nlf = sha256_lf(p)
            cur = {"file": key, "kind": kind, "sha256": sha256_of(p),
                   "sha256_lf": lf, "bytes": p.stat().st_size, "bytes_lf": nlf,
                   "rows": 0,
                   "date_min": None, "date_max": None, "products": []}
            self.rows[key] = cur
        if rows:
            cur["rows"] += int(rows)
        for field, val, pick in (("date_min", dmin, min), ("date_max", dmax, max)):
            if val:
                cur[field] = val if cur[field] is None else pick(cur[field], val)
        if product and product not in cur["products"]:
            cur["products"].append(product)
        if note:
            cur["note"] = note

    def provenance(self) -> dict:
        """Khối `_provenance` nhúng vào file lát của chặng này — DANH TÍNH TẬP NGUỒN.

        VÌ SAO CẦN, dù đã có `data_manifest.json`. Báo cáo danh mục
        (`scripts/ua_portfolio/`) đọc ba file lát rồi gộp lên 54 bảng, và cổng của nó
        chỉ hỏi "ba file lát có tồn tại không". Lát dựng bằng bộ mã cũ, từ một tập file
        thô hẹp hơn tập hôm nay, vẫn qua cổng và vẫn ghi đè 54 bảng bằng số cũ mà không
        một dòng cảnh báo (đo kỳ 2026-07: bộ chọn hôm nay ra 18 file Google Ads, lát cũ
        chỉ ghi 11 — chênh 82 dòng của T7/2025, tức mẫu số cùng kỳ). Sổ nguồn phải đi
        THEO file lát, không nằm ở file bên cạnh, thì bên đọc mới đối chiếu được.

        KHÔNG DÙNG GIỜ SỬA FILE để đo "còn mới". Đợt kéo dữ liệu không ghi đè file cũ mà
        đẻ tên file mới, nên file mà lát cũ trỏ tới chẳng bao giờ mới hơn lát; ngược lại
        `git pull` chạm mọi file thô khiến mọi kỳ bỗng "cũ". Danh tính tập nguồn (đường
        dẫn + băm) là thứ duy nhất đúng theo cả hai chiều.
        """
        from datetime import datetime
        rev, dirty = weekly_rev()
        files = [{"path": r["file"],
                  # `bytes` là số byte SAU chuẩn hoá xuống dòng (so được giữa các máy);
                  # `bytes_raw` là số byte trên đĩa của máy dựng, chỉ để tham khảo.
                  "bytes": r.get("bytes_lf"),
                  "bytes_raw": r.get("bytes"),
                  "sha256_lf": r.get("sha256_lf"),
                  "kind": r.get("kind")}
                 for r in (self.rows[k] for k in sorted(self.rows))]
        return {
            "schema": PROV_SCHEMA,
            "stage": self.stage,
            "built_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            "weekly_rev": rev,
            "weekly_dirty": dirty,
            "hash": PROV_HASH,
            "n_files": len(files),
            "bytes": sum(f["bytes"] or 0 for f in files),
            "files": files,
        }

    def write(self, week_dir: Path) -> dict:
        """Trộn phần của chặng này vào sổ chung; trả về danh sách nguồn ĐỔI so với lần trước."""
        path = Path(week_dir) / FILE
        book = {}
        if path.exists():
            try:
                book = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                book = {}
        prev = {r["file"]: r for r in (book.get("stages", {}).get(self.stage, {}).get("sources") or [])}
        new = [self.rows[k] for k in sorted(self.rows)]
        changed = []
        for r in new:
            old = prev.get(r["file"])
            # So bằng mã băm ĐÃ CHUẨN HOÁ XUỐNG DÒNG. Bản cũ so nguyên byte nên một lần
            # `git pull` đổi CRLF↔LF là in ra hàng trăm dòng "nguồn bị ghi lại" trong khi
            # cửa hàng chẳng chốt lại số nào (đo 26/08/2026: 534/726 nguồn lệch byte, 0
            # nguồn đổi nội dung). Sổ cũ chưa có khoá `sha256_lf` thì KHÔNG so — không
            # xác minh được thì im, đừng đoán thành "bị ghi lại".
            if not old or not old.get("sha256_lf"):
                continue
            if old["sha256_lf"] != r["sha256_lf"]:
                changed.append({"file": r["file"], "kind": r["kind"],
                                "sha256_truoc": old["sha256_lf"][:12],
                                "sha256_sau": r["sha256_lf"][:12],
                                "den_ngay_truoc": old.get("date_max"),
                                "den_ngay_sau": r.get("date_max")})
        book.setdefault("stages", {})[self.stage] = {"sources": new}
        # Danh sách "đã bị ghi lại" tích luỹ qua các chặng của cùng một lần dựng.
        acc = {c["file"]: c for c in (book.get("restated") or [])}
        for c in changed:
            acc[c["file"]] = c
        book["restated"] = [acc[k] for k in sorted(acc)]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(book, ensure_ascii=False, indent=2), encoding="utf-8")
        for c in changed:
            print(f"  ⟳ nguồn bị ghi lại: {c['file']} "
                  f"(đến ngày {c['den_ngay_truoc']} → {c['den_ngay_sau']})")
        return {"changed": changed}


# ───────────────────────────────────── đọc lại sổ nguồn của một kỳ đã dựng
#: Ba file lát của bộ tuần — mỗi file mang sổ nguồn của CHẶNG dựng ra nó. Tập nguồn đầy
#: đủ của một kỳ = HỢP của ba danh sách (`build_ov` chỉ ghi phần nó tự đọc; số của nó
#: thừa hưởng từ hai chặng kia qua chính hai file lát đó, khai ở khoá `inherits`).
SLICE_FILES = ("aso_slices.json", "paid_slices.json", "ov_slices.json")


def provenance_of(week_dir: Path, name: str) -> dict | None:
    """Khối `_provenance` của MỘT file lát. Không có sổ → `None` (≠ sổ rỗng)."""
    p = Path(week_dir) / name
    if not p.exists():
        return None
    try:
        return (json.loads(p.read_text(encoding="utf-8")) or {}).get(PROV_KEY)
    except json.JSONDecodeError:
        return None


def provenance_files(week_dir: Path) -> dict:
    """`{đường dẫn tương đối: bản ghi nguồn}` — HỢP sổ nguồn của cả ba file lát."""
    out: dict = {}
    for name in SLICE_FILES:
        for f in ((provenance_of(week_dir, name) or {}).get("files") or []):
            out.setdefault(f.get("path"), f)
    out.pop(None, None)
    return out


def verify_provenance(week_dir: Path) -> dict:
    """Đối chiếu sổ nguồn của kỳ với KHO THÔ ĐANG NẰM TRÊN ĐĨA, ngay lúc này.

    Trả `{"verdict": "khớp"|"lệch"|"không xác minh được", …}`. Ba kết quả, không hai:
    lát dựng trước khi có sổ nguồn thì KHÔNG được coi là "khớp" — không biết thì phải
    nói là không biết, đó là khác biệt giữa một cổng và một con dấu.

    Phép so là băm ĐÃ CHUẨN HOÁ XUỐNG DÒNG (`common.sha256_lf`), nên `git pull` viết
    lại CRLF↔LF không làm cổng kêu oan.
    """
    missing_book = [n for n in SLICE_FILES if not provenance_of(week_dir, n)]
    if missing_book:
        return {"verdict": "không xác minh được",
                "vi_sao": ("chưa có sổ nguồn trong " + ", ".join(missing_book)
                           + " — lát dựng bằng bản cũ; dựng lại kỳ này để có sổ"),
                "thieu_so": missing_book, "n_files": 0,
                "mat_file": [], "doi_noi_dung": [], "weekly_rev": None}
    revs = {n: (provenance_of(week_dir, n) or {}).get("weekly_rev") for n in SLICE_FILES}
    dirty = any((provenance_of(week_dir, n) or {}).get("weekly_dirty") for n in SLICE_FILES)
    files = provenance_files(week_dir)
    gone, moved = [], []
    for rel_path, rec in sorted(files.items()):
        p = ROOT / rel_path
        if not p.exists():
            gone.append(rel_path)
            continue
        lf, _ = sha256_lf(p)
        if rec.get("sha256_lf") and lf != rec["sha256_lf"]:
            moved.append(rel_path)
    ok = not gone and not moved and len(set(revs.values())) == 1
    out = {"verdict": "khớp" if ok else "lệch",
           "n_files": len(files),
           "mat_file": gone[:20], "n_mat_file": len(gone),
           "doi_noi_dung": moved[:20], "n_doi_noi_dung": len(moved),
           "weekly_rev": revs[SLICE_FILES[0]],
           "weekly_dirty": dirty,
           "hash": PROV_HASH}
    if len(set(revs.values())) > 1:
        # Ba file lát dựng bằng ba bản mã khác nhau = kỳ này chắp vá từ nhiều lượt chạy.
        out["rev_lech"] = revs
    return out


def load(week_dir: Path) -> dict:
    p = Path(week_dir) / FILE
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def all_sources(book: dict) -> list:
    out = []
    for stage in sorted((book.get("stages") or {})):
        out.extend((book["stages"][stage].get("sources") or []))
    return out


def source_lines(book: dict) -> dict:
    """Dòng "Nguồn dữ liệu" TỰ SINH cho từng tab, mỗi dòng có mốc ngày thật.

    Gom theo họ nguồn (không liệt kê từng file — người đọc không cần tên file), lấy
    mốc `date_max` lớn nhất của họ đó. Trước đây dòng này gõ tay nên có thể trống hoặc
    ghi sai mốc; luật của hợp đồng cấu trúc là MỖI dòng phải có "số có đến ngày X".
    """
    agg: dict[str, dict] = {}
    for r in all_sources(book):
        k = r.get("kind") or "?"
        a = agg.setdefault(k, {"files": 0, "rows": 0, "dmax": None, "dmin": None})
        a["files"] += 1
        a["rows"] += int(r.get("rows") or 0)
        for field, key, pick in (("date_max", "dmax", max), ("date_min", "dmin", min)):
            v = r.get(field)
            if v:
                a[key] = v if a[key] is None else pick(a[key], v)
    out = {"aso": [], "paid": [], "ov": []}
    for k in sorted(agg, key=lambda x: (KIND_TAB.get(x, "paid"), x)):
        a = agg[k]
        tab = KIND_TAB.get(k, "paid")
        label = KIND_LABEL.get(k, k)
        mark = f"số có đến ngày {a['dmax']}" if a["dmax"] else "bản xuất không ghi mốc ngày"
        out[tab].append(f"{label} — {mark} · {a['files']} bản xuất")
    return out


def stamp(week_dir: Path, week: str, built_at: str | None = None) -> None:
    """Giờ dựng + mã băm bản HTML, để riêng khỏi bản HTML (giữ tính dựng-lại-giống-nhau)."""
    from datetime import datetime, timezone
    html = Path(week_dir) / "weekly-ua-report.html"
    rec = {"week": week,
           "built_at": built_at or datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "html_sha256": sha256_of(html) if html.exists() else None}
    (Path(week_dir) / STAMP).write_text(json.dumps(rec, ensure_ascii=False, indent=2),
                                       encoding="utf-8")
