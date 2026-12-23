#!/usr/bin/env python3
"""Tầng SỐ của báo cáo danh mục UA — đọc lát của bộ báo cáo tuần rồi gộp lên tầng chiến lược.

Không tự đọc CSV thô, không tự tính lại lượt cài. Đúng ba việc:
  1. lấy ba file lát của MỘT kỳ (tự chạy bộ tuần nếu kỳ đó chưa dựng);
  2. gộp lên (nền tảng × thị trường × nhóm ngôn ngữ × sản phẩm) theo luật TẬP GHÉP;
  3. phân rã biến động thành *phần do chi* và *phần do giá* — tầng 0 của phần "vì sao".

Mọi phép so kỳ đi qua `common.d_paired`, nên không có con số so-hai-rổ-khác-nhau nào lọt ra.
"""
from __future__ import annotations

import csv
import json
import os
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

PLATFORMS = ("iOS", "Android")


# ------------------------------------------------------------------ nạp lát

def period_dir(label: str) -> Path:
    return C.WEEKLY_DIR / label


def slices_ready(label: str) -> bool:
    """Kỳ này có lát để dựng không — VÀ lát đó còn khớp kho thô hiện tại không.

    Chỉ phép `.exists()` là chưa đủ: lát nằm trong git nên nó luôn "có", kể cả khi kho dữ
    liệu thô đã được kéo thêm hoặc bộ dựng tuần đã đổi cách đo. Đo 26/08/2026 trên kỳ
    2026-07: lát dựng 23/08 vẫn được dùng lại y nguyên để ghi đè 54 bảng danh mục, không một
    dòng cảnh báo — trong khi bộ tuần đã lên bản đa tài khoản (25/08) và kho thô Google Ads
    đã có thêm bản kéo mới (26/08). Vì vậy hàm này CÔNG BỐ độ tươi trước khi trả lời.

    Trả về vẫn là "có lát hay không" (bộ dựng tự chạy lại bộ tuần khi thiếu). Lát cũ thì
    CẢNH BÁO chứ không tự dựng lại: dựng lại lát là đổi số của cả báo cáo tuần lẫn báo cáo
    danh mục — việc đó phải do người chạy quyết, không phải hệ quả phụ của một lệnh dựng.
    """
    d = period_dir(label)
    ok = all((d / f).exists() for f in ("aso_slices.json", "paid_slices.json", "ov_slices.json"))
    if ok:
        announce_freshness(label)
    return ok


# ------------------------------------------------------- độ tươi của lát (cổng D6)

_FRESH: dict[str, dict] = {}
_MANIFEST = None
_MANIFEST_LOI: str | None = None


def _git(*args: str) -> str:
    """Chạy một lệnh git CHỈ ĐỌC ở gốc kho; trả chuỗi rỗng khi không chạy được."""
    try:
        res = subprocess.run(["git", *args], cwd=str(C.ROOT), capture_output=True,
                             text=True, encoding="utf-8", errors="replace", timeout=60)
    except Exception:  # noqa: BLE001  (không có git / không phải kho git → coi như không kiểm được)
        return ""
    return res.stdout.strip() if res.returncode == 0 else ""


def weekly_manifest():
    """Nạp NGUYÊN BẢN `scripts/ua_weekly/manifest.py` — sổ nguồn của bộ dựng tuần.

    NHẬP KHẨU LẠI, KHÔNG CHÉP TAY. Phép so ở dưới là băm SAU KHI CHUẨN HOÁ XUỐNG DÒNG
    (`sha256_lf` của bộ tuần). Chép tay hàm băm sang đây nghĩa là hai bản sẽ trôi khỏi
    nhau: bộ tuần chỉnh cách chuẩn hoá (ví dụ luật cho một CR đơn độc ở cuối file) thì bên
    này vẫn băm kiểu cũ và báo "lệch" cho TOÀN BỘ nguồn mà không ai hiểu vì sao.

    Nạp theo ĐƯỜNG DẪN chứ không `import manifest` thẳng, vì hai lý do đã đo:
      · hai gói có module trùng tên (`common`, `render`, `run`, `gate`). `import manifest`
        chạy `from common import …` bên trong nó, và `common` lúc đó là `common` CỦA GÓI
        NÀY → `ImportError: cannot import name 'sha256_lf' from 'common'`.
      · `common` của bộ tuần giải bốn đường dẫn RIÊNG SẢN PHẨM ngay lúc nạp
        (`product.raw_dir()`), nên nạp nó từ một lệnh cấp danh mục — vốn không có
        `--product` — sẽ chết với "12 sản phẩm đang hoạt động nên KHÔNG có sản phẩm mặc
        định". Sổ nguồn KHÔNG đụng tới bốn đường dẫn đó (nó chỉ cần `ROOT` + hai hàm băm),
        nên chỗ này thay ĐÚNG MỘT hàm `raw_dir` bằng bản giả, chỉ trong lúc nạp, rồi trả
        `sys.modules` về nguyên trạng — tuyệt đối không chọn hộ một sản phẩm.

    Nạp hỏng → trả `None` và giữ lý do ở `_MANIFEST_LOI`; bên gọi hạ xuống "không xác minh
    được", KHÔNG được coi là "khớp".
    """
    global _MANIFEST, _MANIFEST_LOI
    if _MANIFEST is not None or _MANIFEST_LOI is not None:
        return _MANIFEST
    import importlib.util
    import types

    wk = C.ROOT / "scripts" / "ua_weekly"

    def _nap(ten: str, bi_danh: str):
        spec = importlib.util.spec_from_file_location(bi_danh, wk / f"{ten}.py")
        mod = importlib.util.module_from_spec(spec)
        sys.modules[bi_danh] = mod
        try:
            spec.loader.exec_module(mod)
        except BaseException:
            sys.modules.pop(bi_danh, None)
            raise
        return mod

    cu_product, cu_common = sys.modules.get("product"), sys.modules.get("common")
    try:
        import product as _product  # bản THẬT — chỉ thay đúng một hàm trên bản sao
        gia = types.ModuleType("product")
        gia.__dict__.update(vars(_product))
        gia.raw_dir = lambda *a, **k: C.ROOT   # không ai đọc, chỉ cần có hình dạng Path
        sys.modules["product"] = gia
        wcommon = _nap("common", "_ua_weekly_common")
        sys.modules["common"] = wcommon        # để `from common import …` của manifest trúng
        _MANIFEST = _nap("manifest", "_ua_weekly_manifest")
    except BaseException as e:  # noqa: BLE001
        _MANIFEST, _MANIFEST_LOI = None, f"{type(e).__name__}: {e}"
    finally:
        for ten, cu in (("product", cu_product), ("common", cu_common)):
            if cu is None:
                sys.modules.pop(ten, None)
            else:
                sys.modules[ten] = cu
    return _MANIFEST


def _ke_ten(ds: list, tong: int, cap: int = 5) -> str:
    """Liệt kê tối đa `cap` đường dẫn rồi nói còn bao nhiêu — người sửa cần TÊN, không cần số đếm."""
    con = tong - min(len(ds), cap)
    return "; ".join(ds[:cap]) + (f" … và {con} nguồn nữa" if con > 0 else "")


def _nguon_chua_vao_so(files: dict) -> list:
    """Tín hiệu PHỤ: thư mục nguồn có file chưa vào sổ kho (git) — có thể là bản kéo mới.

    Phép so từng file chỉ phủ được những nguồn lát ĐÃ đọc. Một bản kéo mới nằm CẠNH bản cũ
    (đợt kéo đẻ tên file mới chứ không ghi đè) thì không nguồn nào trong sổ đổi cả, và kết
    luận vẫn là "khớp" — đúng, vì lát là ảnh chụp trung thực của tập nguồn nó đã đọc. Dòng
    ghi chú này nói ra khả năng "ngoài kia có số mới hơn" mà KHÔNG đổi kết luận.

    Một lệnh `git status` cho cả kho rồi lọc trong Python: truyền vài trăm thư mục làm tham
    số dòng lệnh sẽ vượt trần độ dài dòng lệnh của Windows.
    """
    thu_muc = {str(Path(p).parent).replace("\\", "/") for p in files}
    if not thu_muc:
        return []
    n = 0
    for dong in _git("status", "--porcelain").splitlines():
        p = dong[3:].strip().strip('"')
        if " -> " in p:                        # file đổi tên: chỉ vế đích mới có thật
            p = p.split(" -> ")[-1].strip().strip('"')
        if str(Path(p).parent).replace("\\", "/") in thu_muc:
            n += 1
    if not n:
        return []
    return [f"{n} file trong các thư mục nguồn chưa vào sổ kho (git) — nếu đó là bản kéo mới "
            f"thì lát chưa đọc chúng, phần đó nằm ngoài tầm đối chiếu"]


def slice_freshness(label: str) -> dict:
    """Lát của kỳ `label` còn khớp KHO THÔ ĐANG NẰM TRÊN ĐĨA không — soi TỪNG FILE.

    CÁCH ĐO. Mỗi file lát mang sẵn khối `_provenance` do bộ tuần ghi lúc dựng: đường dẫn
    tương đối + kích thước + băm của MỌI file thô nó đã thật sự đọc. Ở đây băm lại từng file
    đó trên đĩa rồi so, nên câu trả lời không phải "hình như cũ" mà là đích danh "nguồn X đã
    đổi nội dung kể từ lúc lát được dựng".

    BA THỨ CỐ TÌNH KHÔNG DÙNG:

    · **Giờ sửa file** (`st_mtime`) — bị `git pull`/`git checkout` viết lại, cùng một commit
      cho hai đáp án trên hai máy. Thêm nữa, đợt kéo dữ liệu KHÔNG ghi đè file cũ mà đẻ tên
      file mới, nên file mà lát trỏ tới chẳng bao giờ mới hơn lát.
    · **Băm nguyên byte** — đo 26/08/2026 trên bản kê nguồn kỳ 2026-07: 534/726 nguồn lệch
      kích thước thuần tuý vì CRLF↔LF bị viết lại lúc checkout, trong khi 0 nguồn đổi nội
      dung thật. Một cổng kêu 534 lần ở bản sao sạch là cổng không ai đọc nữa. Vì vậy phép so
      dùng ĐÚNG hàm băm-sau-chuẩn-hoá-xuống-dòng của bộ tuần (`sha256_lf`, nhập khẩu qua
      `weekly_manifest`), không phải một bản chép tay.
    · **Mốc commit của thư mục nguồn** (mức tạm của vòng trước) — nó chỉ nói "có gì đó trong
      thư mục này đổi sau khi lát dựng", không nói được nguồn nào, và kêu oan sau mỗi lần
      pull. Thứ duy nhất giữ lại từ mức đó nằm ở `ghi_chu` và KHÔNG đổi kết luận.

    Trả `{"trang_thai": "khop|lech|khong_kiem_duoc", "ly_do": [...], ...}`. Ba kết quả, không
    hai: lát dựng từ trước khi bộ tuần biết ghi sổ nguồn thì phải nói là KHÔNG BIẾT — đó là
    khác biệt giữa một cổng và một con dấu.
    """
    if label in _FRESH:
        return _FRESH[label]
    d = period_dir(label)
    out = {"trang_thai": "khong_kiem_duoc", "ly_do": [], "ky": label, "muc": None,
           "dung_luc": None, "n_nguon": 0, "hash": None,
           "mat_file": [], "n_mat_file": 0, "doi_noi_dung": [], "n_doi_noi_dung": 0,
           "weekly_rev": None, "weekly_dirty": None, "ghi_chu": []}
    _FRESH[label] = out

    M = weekly_manifest()
    if M is None:
        out["ly_do"].append("không nạp được sổ nguồn của bộ báo cáo tuần "
                            f"(scripts/ua_weekly/manifest.py) — {_MANIFEST_LOI}")
        return out

    # Lát cũ (dựng trước khi bộ tuần biết ghi sổ nguồn) KHÔNG có khối này. Giữ nguyên nhánh
    # "không xác minh được" cho chúng: không biết thì nói là không biết, và tuyệt đối không
    # để một lát không sổ đi qua như một lát đã kiểm.
    thieu = [n for n in M.SLICE_FILES if not M.provenance_of(d, n)]
    if thieu:
        out["ly_do"].append("lát của kỳ này chưa mang dấu vết nguồn (" + ", ".join(thieu)
                            + ") — dựng bằng bản bộ tuần cũ nên không đối chiếu được với kho "
                              "thô; dựng lại kỳ này một lần để có sổ")
        return out

    out["muc"] = "tung_file"
    moc = [(M.provenance_of(d, n) or {}).get("built_at") for n in M.SLICE_FILES]
    out["dung_luc"] = max([m for m in moc if m], default=None)

    v = M.verify_provenance(d)          # băm lại từng nguồn trên đĩa, bằng chính hàm của bộ tuần
    out["n_nguon"] = int(v.get("n_files") or 0)
    out["hash"] = v.get("hash")
    out["weekly_rev"] = v.get("weekly_rev")
    out["weekly_dirty"] = bool(v.get("weekly_dirty"))
    out["mat_file"] = list(v.get("mat_file") or [])
    out["n_mat_file"] = int(v.get("n_mat_file") or 0)
    out["doi_noi_dung"] = list(v.get("doi_noi_dung") or [])
    out["n_doi_noi_dung"] = int(v.get("n_doi_noi_dung") or 0)

    if out["n_doi_noi_dung"]:
        out["ly_do"].append(f"{out['n_doi_noi_dung']}/{out['n_nguon']} nguồn ĐÃ ĐỔI NỘI DUNG kể "
                            f"từ lúc lát được dựng: "
                            + _ke_ten(out["doi_noi_dung"], out["n_doi_noi_dung"]))
    if out["n_mat_file"]:
        out["ly_do"].append(f"{out['n_mat_file']}/{out['n_nguon']} nguồn KHÔNG CÒN trên đĩa: "
                            + _ke_ten(out["mat_file"], out["n_mat_file"]))
    if v.get("rev_lech"):
        out["rev_lech"] = v["rev_lech"]
        out["ly_do"].append("ba file lát dựng bằng ba bản mã khác nhau của bộ tuần ("
                            + " · ".join(f"{k}={(x or '?')[:8]}" for k, x in v["rev_lech"].items())
                            + ") — kỳ này chắp vá từ nhiều lượt chạy")
    if v.get("verdict") == "lệch":
        out["trang_thai"] = "lech"
        if not out["ly_do"]:
            out["ly_do"].append("sổ nguồn báo lệch nhưng không nêu được nguồn nào — "
                                "dựng lại kỳ này rồi kiểm lại")
    else:
        out["trang_thai"] = "khop"
    out["ghi_chu"] = _nguon_chua_vao_so(M.provenance_files(d))
    return out


def ngay_vn(iso: str) -> str:
    """`2026-08-23T14:32:57+00:00` → `23/08/2026`."""
    p = (iso or "")[:10].split("-")
    return f"{p[2]}/{p[1]}/{p[0]}" if len(p) == 3 else (iso or "?")


def announce_freshness(label: str) -> dict:
    """In độ tươi của lát ĐÚNG MỘT LẦN mỗi lượt chạy (mọi lần sau chỉ trả lại kết quả)."""
    f = slice_freshness(label)
    if f.get("_da_in"):
        return f
    f["_da_in"] = True
    if f["trang_thai"] == "lech":
        print(f"    ⚠ Lát của kỳ {label} dựng ngày {ngay_vn(f['dung_luc'])} KHÔNG CÒN khớp kho "
              f"dữ liệu thô — báo cáo sẽ dựng lại từ số cũ:")
        for ly in f["ly_do"]:
            print(f"      · {ly}")
        print("      → muốn số mới thì dựng lại lát trước: "
              f"python scripts/ua_weekly/run.py --week {label} --product <MÃ> --no-deep")
    elif f["trang_thai"] == "khong_kiem_duoc":
        for ly in f["ly_do"] or ["không rõ"]:
            print(f"    ⚠ Chưa kiểm được độ tươi của lát kỳ {label}: {ly}")
    for gc in f.get("ghi_chu") or []:
        print(f"    · {gc}")
    return f


def build_weekly(spec: str, product: str | None = None) -> None:
    """Chạy bộ báo cáo tuần cho kỳ này để có ba file lát (một lệnh, đúng thứ tự, có cổng kiểm)."""
    # Bộ tuần cần MỘT mã sản phẩm để giải đường dẫn (nó tự quét mọi sản phẩm bên trong);
    # lấy sản phẩm focus trong sổ khai thay vì gõ cứng mã vào engine.
    import json as _json
    code = product
    if not code:
        cfg = _json.loads((C.ROOT / "config" / "projects.json").read_text(encoding="utf-8"))
        code = cfg.get("focus_project") or cfg.get("default_project")
    if not code:
        raise SystemExit("config/projects.json chưa khai focus_project — truyền --product")
    cmd = [sys.executable, "scripts/ua_weekly/run.py", "--week", spec,
           "--product", code, "--no-deep"]
    print("  → dựng lát bằng bộ báo cáo tuần: " + " ".join(cmd[1:]))
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    res = subprocess.run(cmd, cwd=str(C.ROOT), env=env, capture_output=True, text=True,
                         encoding="utf-8", errors="replace")
    if res.returncode != 0:
        tail = "\n".join((res.stdout or "").splitlines()[-25:])
        raise SystemExit(f"Bộ báo cáo tuần không chạy được cho kỳ {spec}:\n{tail}\n{res.stderr[-800:]}")


def load_slices(label: str) -> dict:
    d = period_dir(label)
    out = {}
    for name in ("ov", "paid", "aso"):
        p = d / f"{name}_slices.json"
        if not p.exists():
            raise SystemExit(f"Thiếu {p} — chạy bộ báo cáo tuần cho kỳ này trước.")
        out[name] = json.loads(p.read_text(encoding="utf-8"))
    # `bus_slices.json` là file lát THỨ TƯ (doanh thu / chi phí / số đơn), do `ua_weekly/build_bus.py`
    # sinh. THIẾU FILE → `None`, KHÔNG dừng: những kỳ dựng trước khi bộ này ra đời vẫn phải dựng lại
    # được nguyên vẹn tab UA. `None` khác `{}` ở đây là có chủ ý — `{}` đọc ra "có file mà rỗng",
    # tức "kỳ này không có đồng nào", đúng lớp lỗi mà cả bộ này đang canh.
    bus = d / "bus_slices.json"
    out["bus"] = json.loads(bus.read_text(encoding="utf-8")) if bus.exists() else None
    # `usage_slices.json` là file lát THỨ NĂM (bốn chỉ số dùng-sản-phẩm), do
    # `ua_weekly/build_usage.py` sinh. Cùng luật với `bus`: THIẾU FILE → `None`, KHÔNG dừng.
    # Và ở đây `None` còn có một nghĩa THỨ HAI, hợp lệ không kém: kỳ đang dựng không phủ trọn một
    # tháng dương lịch, nên chặng kia CỐ Ý không ghi file — nguồn chỉ tính được bốn tỉ lệ ấy cho
    # một tháng trọn. Chiều Prod Usage khi đó khoá kèm lý do, phần còn lại của trang không đổi.
    usage = d / "usage_slices.json"
    out["usage"] = json.loads(usage.read_text(encoding="utf-8")) if usage.exists() else None
    for name in ("paid_ops", "aso_ops", "paid_short"):
        p = d / f"{name}.json"
        out[name] = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    notes = d / "week-notes.json"
    out["notes"] = json.loads(notes.read_text(encoding="utf-8")) if notes.exists() else {}
    return out


# ------------------------------------------------------------------ gộp

def rollups(ov: dict, lang: str) -> dict:
    """Mọi bảng gộp cho một nhóm ngôn ngữ (hoặc 'ALL')."""
    sl = ov.get("slices") or {}
    lm = C.lang_of_product()
    P = lambda keyf: C.paired_sum(sl, keyf, lang, lm)  # noqa: E731
    G = lm.get  # nhóm ngôn ngữ của một mã sản phẩm; chưa khai nhóm → None
    T = C.team_of_product().get  # team phụ trách; chưa khai team → None (ô bị BỎ, không gán "khác")
    return {
        "head": P(lambda c, p, m: "ALL"),
        "platform": P(lambda c, p, m: p),
        "market": P(lambda c, p, m: m),
        "platform_market": P(lambda c, p, m: f"{p}|{m}"),
        "product": P(lambda c, p, m: c),
        "platform_product": P(lambda c, p, m: f"{p}|{c}"),
        "platform_market_product": P(lambda c, p, m: f"{p}|{m}|{c}"),
        # Bốn bảng cho phép phân rã sáu tầng (Tổng -> Category -> Country -> Project -> Platform ->
        # Paid/Organic). Sản phẩm chưa khai nhóm → trả None để `paired_sum` BỎ ô, không gán nhóm
        # mặc định: gán mặc định là mượn số của nhóm khác ngay ở tầng gộp, không ai thấy bằng mắt.
        # Cố tình KHÔNG có `lang_market_product` — đã đo, nó trùng khít `market_product` (cùng 156 ô)
        # vì `paired_sum` đã lọc theo nhóm TRƯỚC khi gộp; thêm = bảng thứ hai cùng số, chờ ngày trôi.
        "lang": P(lambda c, p, m: G(c)),
        # Bảng gộp theo ĐỘI NGŨ — cùng luật với `lang`: sản phẩm chưa khai team thì trả None để
        # `paired_sum` BỎ ô, không dồn vào "Team khác". Dồn vào là gán số của người này cho người
        # kia ngay ở tầng gộp, và không ai thấy bằng mắt.
        "team": P(lambda c, p, m: T(c)),
        "lang_market": P(lambda c, p, m: None if G(c) is None else f"{G(c)}|{m}"),
        "market_product": P(lambda c, p, m: f"{m}|{c}"),
        "platform_lang": P(lambda c, p, m: None if G(c) is None else f"{p}|{G(c)}"),
    }


def head_row(roll: dict) -> dict:
    return (roll["head"] or {}).get("ALL", {})


# ------------------------------------------------------------------ tầng 0: phân rã

def decompose(row: dict, other: str = "pop") -> dict | None:
    """Tách chênh lệch lượt mua thành *phần do chi* và *phần do giá* (trên tập ghép).

    ads = chi / giá-mỗi-lượt. Giữ giá kỳ gốc để tính phần do chi:
        do_chi  = (chi₁ − chi₀) / giá₀
        do_gia  = Δads − do_chi
    Thiếu một trong bốn số (hoặc kỳ gốc không có lượt mua) → None, không đoán.
    """
    ads1 = row.get(f"ads_cur_vs_{other}")
    ads0 = row.get(f"ads_{other}_paired")
    sp1 = row.get(f"spend_cur_vs_{other}")
    sp0 = row.get(f"spend_{other}_paired")
    if None in (ads1, ads0, sp1, sp0) or not ads0 or not sp0:
        return None
    price0 = sp0 / ads0
    if price0 <= 0:
        return None
    d_ads = ads1 - ads0
    by_spend = (sp1 - sp0) / price0
    return {
        "d_ads": d_ads,
        "by_spend": by_spend,
        "by_price": d_ads - by_spend,
        "price0": price0,
        "price1": (sp1 / ads1) if ads1 else None,
        "n_pair": row.get(f"ads_pair_{other}") or 0,
    }


def split_total(row: dict, other: str = "pop") -> dict | None:
    """Chênh lệch User tổng = phần mua + phần tự nhiên (trên tập ghép)."""
    t1, t0 = row.get(f"total_cur_vs_{other}"), row.get(f"total_{other}_paired")
    a1, a0 = row.get(f"ads_cur_vs_{other}"), row.get(f"ads_{other}_paired")
    o1, o0 = row.get(f"organic_cur_vs_{other}"), row.get(f"organic_{other}_paired")
    if None in (t1, t0):
        return None
    out = {"d_total": t1 - t0, "n_pair": row.get(f"total_pair_{other}") or 0}
    out["d_ads"] = (a1 - a0) if None not in (a1, a0) else None
    out["d_organic"] = (o1 - o0) if None not in (o1, o0) else None
    return out


# ------------------------------------------------------------------ thị trường nào tăng/giảm

def market_movers(roll: dict, plat: str, other: str = "pop", top: int = 5) -> list:
    """Thị trường xếp theo mức đóng góp TUYỆT ĐỐI vào chênh lệch User tổng của nền tảng.

    Xếp theo số tuyệt đối, không theo phần trăm: thị trường nhỏ tăng 300% vẫn không đáng
    bằng thị trường lớn giảm 5%, mà bảng xếp theo % thì cho kết quả ngược.
    """
    rows = []
    for cell, row in (roll["platform_market"] or {}).items():
        p, m = cell.split("|")
        if p != plat:
            continue
        sp = split_total(row, other)
        if not sp:
            continue
        rows.append({
            "market": m, "row": row, "split": sp,
            "d_total": sp["d_total"], "abs": abs(sp["d_total"]),
            "dec": decompose(row, other),
        })
    rows.sort(key=lambda r: -r["abs"])
    return rows[:top]


def product_drivers(roll: dict, plat: str, market: str, other: str = "pop",
                    min_share: float = 0.10) -> dict:
    """Sản phẩm nào kéo một (nền tảng × thị trường) lên/xuống.

    Sản phẩm giải thích dưới `min_share` mức biến động bị gộp vào "các sản phẩm khác" — bảng cấp
    CMO không đọc được 12 dòng cho một thị trường.
    """
    items = []
    for cell, row in (roll["platform_market_product"] or {}).items():
        p, m, code = cell.split("|")
        if p != plat or m != market:
            continue
        sp = split_total(row, other)
        if not sp:
            continue
        items.append({"code": code, "d_total": sp["d_total"], "row": row, "split": sp})
    total_move = sum(abs(i["d_total"]) for i in items) or 1.0
    big = [i for i in items if abs(i["d_total"]) / total_move >= min_share]
    small = [i for i in items if abs(i["d_total"]) / total_move < min_share]
    big.sort(key=lambda i: i["d_total"])
    return {
        "items": big,
        "other_n": len(small),
        "other_d": sum(i["d_total"] for i in small),
        "explained": sum(abs(i["d_total"]) for i in big) / total_move if items else 0.0,
    }


# ------------------------------------------------------------------ xuất bảng kiểm

def spine_markets(S: dict) -> dict:
    """Danh sách thị trường của kỳ, đọc từ ba file lát của bộ báo cáo tuần.

    Ba file phải khai GIỐNG NHAU. Lệch nhau nghĩa là một file dựng bằng danh sách khác — trộn
    trục thị trường thì không ai thấy bằng mắt, nên dừng ngay chứ không dựng tiếp.
    """
    got = {}
    for name in ("ov", "paid", "aso"):
        blk = (S.get(name) or {}).get("_markets") or {}
        if blk.get("named"):
            got[name] = tuple(blk["named"])
    if not got:
        return {}
    if len(set(got.values())) > 1:
        raise SystemExit("[thị trường] ba file lát khai ba danh sách khác nhau: "
                         + " · ".join(f"{k}={list(v)}" for k, v in got.items())
                         + " — dựng lại kỳ bằng scripts/ua_weekly/run.py")
    for name in ("ov", "paid", "aso"):
        blk = (S.get(name) or {}).get("_markets") or {}
        if blk.get("named"):
            return blk
    return {}


# Tên kênh trong lát là tên NGƯỜI ĐỌC ("Apple Search Ads"), không phải mã ngắn. Khai bảng tra ở
# đây để không ai lại so chuỗi "asa" với "apple search ads" rồi ra 0 mà tưởng là không chi đồng nào
# (đã dính 25/08/2026: trang ghi "nhóm tiếng Đức không chi ASA trong kỳ" trong khi nhóm này chi
# 2.128 USD).
CHANNEL_ALIASES = {
    "asa": ("apple search ads", "apple"),
    "google": ("google ads",),
    "meta": ("meta", "facebook"),
    "tiktok": ("tiktok",),
}


def channel_spend(S: dict, channel: str, apps: list | None = None) -> float:
    """Chi của MỘT kênh trong kỳ, theo đơn vị tiền gốc của kênh, cho tập sản phẩm cho trước.

    Dùng để phân biệt "nhóm không chi đồng nào ở kênh này" với "nhóm có chi mà mình chưa kéo được
    số" — hai chuyện đọc giống hệt nhau trên trang nếu chỉ nhìn một bảng rỗng.
    """
    # HAI tập lọc, HAI tên biến — đặt trùng tên là lỗi đã trả giá 25/08/2026: bản cũ dùng `want`
    # cho tập sản phẩm rồi gán đè CÙNG TÊN bằng alias kênh ngay trong vòng lặp, nên từ lát thứ hai
    # trở đi phép so là "mã sản phẩm nằm trong tập tên kênh" → luôn `continue`. Hàm chỉ cộng đúng
    # lát đầu tiên: chi ASA cả danh mục ra 2.370,5 USD trong khi số thật là 27.179,5.
    want_apps = set(apps) if apps else None
    want_ch = CHANNEL_ALIASES.get(channel.lower(), (channel.lower(),))  # tra MỘT LẦN, ngoài vòng lặp
    tot = 0.0
    for key, sl in ((S.get("paid") or {}).get("slices") or {}).items():
        if (sl or {}).get("state") != "ok":
            continue
        if want_apps is not None and key.split("|")[0] not in want_apps:
            continue
        for ch in (sl.get("channels") or []):
            name = (ch.get("channel") or "").lower()
            if not any(w in name for w in want_ch):
                continue
            sp = (ch.get("cur") or {}).get("spend")
            if isinstance(sp, (int, float)):
                tot += sp
    return tot


def unpaired_spend(S: dict, fx: float, want_lang: str = "ALL",
                   lang_map: dict | None = None) -> dict:
    """Chi CÓ TRẢ mà KHÔNG ghép được với lát cửa hàng nào — phải nói ra, không được lặng lẽ bỏ.

    Spine của báo cáo (`ov_slices`) chỉ giữ được chi ở những lát có SỐ CỬA HÀNG đi kèm. Chỗ nào cửa
    hàng chưa bật báo cáo phân tích (phễu iOS của vài sản phẩm) thì lát đó không tồn tại, và tiền đã
    chi ở đó biến mất khỏi mọi con số — kể cả "chi mỗi user". Đo 23/08/2026 trên kỳ tháng 7: 507,7
    triệu VND (39% tổng chi) rơi ra ngoài đúng theo cách này, không có gì trên trang báo hiệu.

    Trả {vnd, share, n_slices, by_channel, rows} tính trên nhóm ngôn ngữ đang chọn.
    """
    lang_map = lang_map or C.lang_of_product()
    ov = {k for k, v in ((S.get("ov") or {}).get("slices") or {}).items()
          if (v or {}).get("state") == "ok"}
    out = {"vnd": 0.0, "paid_total": 0.0, "n_slices": 0, "by_channel": {}, "rows": []}
    for key, sl in ((S.get("paid") or {}).get("slices") or {}).items():
        if (sl or {}).get("state") != "ok":
            continue
        code = key.split("|")[0]
        if want_lang and want_lang != "ALL" and lang_map.get(code) != want_lang:
            continue
        tot, per_ch = 0.0, {}
        for ch in (sl.get("channels") or []):
            sp = (ch.get("cur") or {}).get("spend")
            if not isinstance(sp, (int, float)):
                continue
            vnd = sp * fx if (ch.get("currency") or "").upper() == "USD" else sp
            tot += vnd
            per_ch[ch.get("channel") or "?"] = per_ch.get(ch.get("channel") or "?", 0.0) + vnd
        out["paid_total"] += tot
        if key in ov or not tot:
            continue
        out["vnd"] += tot
        out["n_slices"] += 1
        out["rows"].append({"slice": key, "vnd": tot, "by_channel": per_ch})
        for ch, v in per_ch.items():
            out["by_channel"][ch] = out["by_channel"].get(ch, 0.0) + v
    out["rows"].sort(key=lambda r: -r["vnd"])
    out["share"] = (out["vnd"] / out["paid_total"] * 100) if out["paid_total"] else None
    return out


def write_audited(label: str, lang: str, roll: dict) -> list:
    """Ghi bảng gộp ra CSV để đối soát bằng tay — mỗi nhóm ngôn ngữ một bộ file."""
    out = []
    suffix = f"{lang.lower()}_{label}"
    for name in ("platform", "market", "platform_market", "product", "platform_product",
                 "lang", "lang_market", "market_product", "platform_lang"):
        rows = []
        for cell, row in sorted((roll[name] or {}).items(), key=lambda kv: -kv[1].get("total_cur", 0)):
            rec = {"o": cell, "so_lat": int(row.get("n_ok") or 0)}
            for f in C.FIELDS:
                rec[f] = round(row.get(f"{f}_cur") or 0, 1)
            rec["ti_trong_ads_pct"] = round(C.mix(row) or 0, 1)
            rec["don_ganh_organic"] = round(C.organic_leverage(row) or 0, 2)
            rec["chi_moi_user"] = round(C.cost_per_user(row) or 0, 0)
            rec["cpi"] = round(C.cpi(row) or 0, 0)
            for other in ("pop", "yoy"):
                for f in ("total", "ads", "organic", "spend"):
                    d = C.d_paired(row, f, other)
                    rec[f"d_{f}_{other}_pct"] = None if d is None else round(d, 1)
                rec[f"so_lat_ghep_{other}"] = int(row.get(f"total_pair_{other}") or 0)
            rows.append(rec)
        if not rows:
            continue
        p = C.AUDITED / f"{name}_{suffix}.csv"
        # `lineterminator="\n"` là BẮT BUỘC, không phải khẩu vị: `.gitattributes` khai
        # `*.csv text eol=lf`, còn `csv.DictWriter` mặc định nhả "\r\n". Hệ quả đo được
        # 26/08/2026: 54 bảng trong Portfolio/Audited/ua-portfolio/ hiện "M" ở `git status`
        # mà `git diff --numstat` ra RỖNG — nội dung y hệt, chỉ khác xuống dòng. Worktree bẩn
        # giả sau MỖI lần dựng, và người sau không tách được nhiễu với thay đổi thật.
        # Giữ `newline=""` ở dòng dưới: bỏ nó đi thì Python dịch thêm một lần nữa ra "\r\r\n".
        with p.open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        out.append(p)
    return out
