#!/usr/bin/env python3
"""Nền dùng chung cho bộ báo cáo tuần UA — đường dẫn, registry, số, in ra tiếng Việt.

KHÔNG chứa tên sản phẩm / mã thị trường / định danh app. Mọi giá trị riêng của sản phẩm
đọc từ config/ qua scripts/registry.py lúc chạy (CLAUDE.md §Nhân bản sang sản phẩm khác).
"""
from __future__ import annotations

import sys
from pathlib import Path


def utf8_stdout() -> None:
    """Windows mặc định cp1252 — không in được tiếng Việt có dấu."""
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


utf8_stdout()

SCRIPTS = Path(__file__).resolve().parent.parent
ROOT = SCRIPTS.parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import registry  # noqa: E402  (cần sys.path ở trên)
import product  # noqa: E402  (bộ giải đường dẫn theo sản phẩm)

# Repo chứa NHIỀU sản phẩm: dữ liệu và báo cáo của mỗi sản phẩm nằm dưới
# products/<MÃ>/. Gõ cứng "Raw Data" / "Reports" ở gốc nghĩa là sản phẩm thứ hai
# đọc và GHI ĐÈ đúng chỗ của sản phẩm thứ nhất — sai kiểu này không crash.
RAW = product.raw_dir()
ASO_DIR = product.raw_dir("UA", "ASO")
PAID_DIR = product.raw_dir("UA", "Paid Ads")
# Báo cáo tuần phủ TOÀN BỘ sản phẩm trong danh mục (mỗi lát mang mã sản phẩm) nên nó
# thuộc tầng danh mục, không thuộc app nào. Để trong products/<MÃ>/ thì người đọc thư
# mục của app khác không tìm thấy báo cáo của chính mình, và một app trở thành "chủ"
# số liệu của cả nhà.
REPORT_DIR = product.portfolio_dir("Reports", "UA", "weekly")


# ----------------------------------------------------------------- registry
def main_product() -> str:
    """Mã dự án đang chạy (env PROJECT_CODE > default_project của registry)."""
    return registry.project_code()


def product_names() -> dict:
    """{mã dự án: tên hiển thị} cho các dự án đang active."""
    out = {}
    for code in registry.project_codes(active_only=True):
        rec = registry.project(code) or {}
        out[code] = rec.get("name") or code
    main = main_product()
    if main not in out:
        out[main] = (registry.project(main) or {}).get("name") or main
    return out


def product_codes() -> list:
    """Mã dự án theo thứ tự: dự án chính trước, còn lại theo bảng chữ cái."""
    main = main_product()
    rest = sorted(c for c in product_names() if c != main)
    return [main] + rest


def markets() -> list:
    """Thị trường THẬT theo thứ tự khai trong registry (không có nhóm gộp)."""
    return registry.market_codes()


# ------------------------------------------------- thị trường CÓ DÒNG RIÊNG của một kỳ
#
# VÌ SAO KHÔNG DÙNG THẲNG DANH SÁCH REGISTRY. `registry.market_codes()` là 5 nước được
# chốt khi danh mục chỉ có một sản phẩm. Danh mục bây giờ có 14 sản phẩm và 216 mã nước
# có lượt cài, nên 5 nước đó bỏ những nước lớn hơn cả chúng vào rổ "Other": đo tháng
# 7/2026 thì Hàn Quốc 28.014 và Ấn Độ 22.809 đều lớn hơn Nhật 20.575, mà cả hai đều nằm
# trong rổ gộp — rổ đó chiếm 40,6% lượt cài Android, trong khi luật MECE của repo coi
# nhánh "other" quá 20% là dấu hiệu chia sai (knowledge-base/frameworks/
# hypothesis-building.md).
#
# LUẬT GIẢI DANH SÁCH (chốt với Leader MKT 23/08/2026):
#   1. luôn có đủ thị trường core của registry — không kỳ nào làm mất dòng của chúng;
#   2. top `TOP_N` theo lượt cài của KỲ NÀY;
#   3. top `TOP_N` theo lượt cài của KỲ SO SÁNH — đây là luật "sticky", và là thứ duy
#      nhất bắt được nước SẬP: nước tụt từ 29.269 xuống 2.000 sẽ rơi khỏi top của kỳ này
#      nhưng vẫn phải có dòng, nếu không mức sập của nó biến mất khỏi báo cáo;
#   4. hợp ba tập trên rồi cắt còn `CAP` dòng theo max(kỳ này, kỳ so sánh).
# Phủ hết 90% lượt cài là KHÔNG khả thi trong một bảng đọc nổi: đuôi dài tới mức phải
# liệt kê 29 nước mới đủ 90%. Vì vậy rổ "Other" vẫn tồn tại và trang phải ghi kèm số
# nước + tỉ trọng của nó, không được để người đọc tưởng đó là một thị trường.
TOP_N = 12
CAP = 15
# Hai giá trị này TRÔNG như mã nước trong bản xuất của Google nhưng là rổ gộp: "Other" là
# nhóm dưới ngưỡng phát hành của Play, "ZZ" là "không xác định được nước". Cho chúng ứng cử
# làm thị trường có dòng riêng thì báo cáo có một dòng tên "Không xác định" nằm cạnh Nhật.
BUCKET_CODES = ("OTHER", "ZZ", "")
_POOL: dict = {"label": None, "list": None, "set": None, "meta": None}


def _country_installs(P) -> tuple:
    """({nước: lượt cài kỳ này}, {nước: lượt cài kỳ so sánh}) từ bản xuất Play theo nước.

    Đọc ĐÚNG file và ĐÚNG cột mà `build_ov` dùng làm tổng của Android (`Daily Device
    Installs`), nên danh sách nước và số của báo cáo không thể lệch nhau.
    """
    import csv
    import glob
    from collections import defaultdict

    cur, pop = defaultdict(float), defaultdict(float)
    lo = min(P.cur[0], P.pop[0]).isoformat()
    hi = max(P.cur[1], P.pop[1]).isoformat()
    for code in product_codes():
        folder = product.raw_dir("UA", "ASO", "Play Console", "GCS", code=code)
        for path in glob.glob(str(folder / "PlayGCS_Installs_byCountry_Daily_*.csv")):
            try:
                fh = open(path, encoding="utf-8")
            except OSError:
                continue
            with fh:
                for r in csv.DictReader(fh):
                    d = (r.get("Date") or "")[:10]
                    if d < lo or d > hi:
                        continue
                    try:
                        v = float(r.get("Daily Device Installs") or 0)
                    except ValueError:
                        continue
                    if not v:
                        continue
                    c = (r.get("Country") or r.get("Country / region") or "").strip().upper()
                    if not c:
                        continue
                    if P.cur[0].isoformat() <= d <= P.cur[1].isoformat():
                        cur[c] += v
                    elif P.pop[0].isoformat() <= d <= P.pop[1].isoformat():
                        pop[c] += v
    return dict(cur), dict(pop)


def resolve_market_pool(P) -> list:
    """Giải danh sách thị trường có dòng riêng cho kỳ `P` rồi ghim vào tiến trình.

    Gọi ở đầu mỗi bộ dựng. Gọi lại cùng kỳ thì trả bản đã tính; gọi với kỳ khác trong
    cùng tiến trình là lỗi lập trình (hai kỳ trộn danh sách nhau) nên báo lỗi ngay.
    """
    lbl = getattr(P, "label", None) or str(P)
    if _POOL["label"] == lbl:
        return list(_POOL["list"])
    if _POOL["label"] is not None:
        raise SystemExit(
            f"[thị trường] tiến trình đã ghim danh sách của kỳ {_POOL['label']}, không "
            f"thể giải lại cho kỳ {lbl} — chạy mỗi kỳ một tiến trình.")
    core = list(markets())
    cur, pop = _country_installs(P)
    def rank(d):
        return [c for c, _ in sorted(d.items(), key=lambda kv: -kv[1])
                if c not in BUCKET_CODES][:TOP_N]

    top_cur, top_pop = rank(cur), rank(pop)
    seen, names = set(), []
    for c in core + top_cur + top_pop:
        if c and c not in seen:
            seen.add(c)
            names.append(c)
    if len(names) > CAP:
        forced = set(core)
        rest = sorted((c for c in names if c not in forced),
                      key=lambda c: -max(cur.get(c, 0.0), pop.get(c, 0.0)))
        names = [c for c in names if c in forced] + rest[:max(0, CAP - len(forced))]
        names = [c for c in (core + rest) if c in set(names)]
    tot = sum(cur.values()) or 1.0
    named = sum(cur.get(c, 0.0) for c in names)
    meta = {
        "named": names,
        "n_countries_total": sum(1 for v in cur.values() if v > 0),
        "n_countries_other": sum(1 for c, v in cur.items() if v > 0 and c not in set(names)),
        "share_named_pct": named / tot * 100,
        "share_other_pct": (tot - named) / tot * 100,
        "rule": (f"đủ thị trường core + top {TOP_N} kỳ này + top {TOP_N} kỳ so sánh, "
                 f"trần {CAP} dòng"),
        "movers_outside": sorted(
            ((c, cur.get(c, 0.0) - pop.get(c, 0.0))
             for c in set(list(cur) + list(pop)) if c not in set(names)),
            key=lambda kv: -abs(kv[1]))[:6],
    }
    _POOL.update(label=lbl, list=names, set=set(names), meta=meta)
    return list(names)


def market_pool() -> set:
    """Tập thị trường có dòng riêng đang ghim. Chưa giải thì lùi về danh sách registry."""
    return set(_POOL["set"]) if _POOL["set"] else set(markets())


def market_list() -> list:
    """Danh sách thị trường của bảng, kèm rổ gộp ở cuối."""
    base = list(_POOL["list"]) if _POOL["list"] else list(markets())
    return base + ["Other"]


def market_pool_meta() -> dict:
    """Số liệu về chính danh sách: rổ Other gồm bao nhiêu nước, chiếm bao nhiêu phần."""
    return dict(_POOL["meta"] or {})


def market_of(code: str, core: set | None = None) -> str:
    """Chuẩn hoá mã thị trường; ngoài danh sách có dòng riêng thì dồn vào rổ “Other”."""
    c = (code or "").strip().upper()
    pool = core if core is not None else market_pool()
    return c if c in pool else "Other"


# --------------------------------------------------------------------- số
def num(x) -> float:
    """Số kiểu Anh–Mỹ: 1,234.5 → 1234.5. Rỗng/– → 0."""
    s = str(x or "").strip().replace(",", "")
    if not s or s in ("-", "–", "None", "nan"):
        return 0.0
    try:
        return float(s)
    except ValueError:
        return 0.0


def vn_num(x) -> float:
    """Số kiểu Việt (bản xuất Play locale VN): 1.234,5 → 1234.5."""
    s = str(x or "").strip().replace("%", "").replace('"', "")
    if not s or s in ("-", "–"):
        return 0.0
    return float(s.replace(".", "").replace(",", ".")) if "," in s else float(s.replace(".", ""))


def vn_money(x) -> str:
    try:
        return f"{round(float(x)):,}".replace(",", ".")
    except (TypeError, ValueError):
        return str(x)


def latest(paths) -> str | None:
    p = sorted(paths)
    return p[-1] if p else None


# ------------------------------------------------------- chọn file theo kỳ
_RANGE = None


def _range_of(name: str):
    """Đọc cặp ngày ở cuối tên file: ..._2025-01-01_2026-08-08.csv"""
    global _RANGE
    if _RANGE is None:
        import re
        _RANGE = re.compile(r"_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.[A-Za-z]+$")
    m = _RANGE.search(name)
    if not m:
        return None
    from datetime import date
    return date.fromisoformat(m.group(1)), date.fromisoformat(m.group(2))


def pick_daily(pattern: str, need_from, need_to):
    """Chọn bản pull PHỦ ĐƯỢC cửa sổ cần, rộng nhất; báo rõ khi không có bản nào phủ đủ.

    Vì sao không lấy “file mới nhất”: trong cùng thư mục có cả bản pull dài
    (2025-01-01 → nay) và bản pull ngắn cho một đợt kiểm (2026-07-01 → 2026-07-20).
    Sắp theo tên thì bản NGẮN đứng sau, và chuỗi 8 tuần lặng lẽ mất nửa lịch sử.

    Trả (đường dẫn, cảnh báo|None). Không có file nào khớp mẫu → (None, lý do).
    """
    import glob as _g

    hits = []
    for p in _g.glob(pattern):
        rg = _range_of(Path(p).name)
        hits.append((p, rg))
    if not hits:
        return None, f"Không có file nào khớp mẫu {Path(pattern).name}"
    covering = [(p, rg) for p, rg in hits if rg and rg[0] <= need_from and rg[1] >= need_to]
    if covering:
        best = max(covering, key=lambda x: ((x[1][1] - x[1][0]).days, x[1][1]))
        return best[0], None
    dated = [(p, rg) for p, rg in hits if rg]
    if not dated:
        best = sorted(hits)[-1][0]
        return best, f"{Path(best).name}: tên file không ghi khoảng ngày, không kiểm được độ phủ"
    def overlap(rg):
        lo, hi = max(rg[0], need_from), min(rg[1], need_to)
        return (hi - lo).days
    best, rg = max(dated, key=lambda x: (overlap(x[1]), (x[1][1] - x[1][0]).days))
    return best, (f"{Path(best).name} chỉ phủ {rg[0]} → {rg[1]}, thiếu so với "
                  f"{need_from} → {need_to}: chuỗi tuần sẽ bị cắt")


# ------------------------------------------- thứ tự file TẤT ĐỊNH (không dùng mtime)
_NAME_WIN = None


def name_window(name: str):
    """Cửa sổ ngày đọc từ TÊN file. Trả `(đầu, cuối)` hoặc `None` nếu tên không ghi.

    VÌ SAO KHÔNG DÙNG GIỜ SỬA FILE (`os.path.getmtime`): `git pull` / `git checkout`
    đặt lại giờ sửa, nên cùng một commit + cùng một bộ dữ liệu vẫn cho thứ tự gộp
    khác nhau trên máy khác — báo cáo ra số khác mà không ai thấy. Thứ tự phải suy từ
    TÊN file, thứ duy nhất đi cùng dữ liệu qua mọi lần sao chép.

    Nhận các dạng đang có trên đĩa:
        _2026-07-01_2026-07-31.csv      -> (2026-07-01, 2026-07-31)
        _ongoing_2026-07-01_latest.csv  -> (2026-07-01, ngày-vô-cực)
        _2026-04_2026-06.csv            -> (2026-04-01, 2026-06-30)
        _2025-01_latest.csv             -> (2025-01-01, ngày-vô-cực)
        _2025_Q1-2026.csv               -> (2025-01-01, 2026-12-31)
    """
    global _NAME_WIN
    if _NAME_WIN is None:
        import re as _re
        _NAME_WIN = [
            _re.compile(r"_(\d{4})-(\d{2})-(\d{2})_(\d{4})-(\d{2})-(\d{2})\.[A-Za-z]+$"),
            _re.compile(r"_(\d{4})-(\d{2})-(\d{2})_latest\.[A-Za-z]+$"),
            _re.compile(r"_(\d{4})-(\d{2})_(\d{4})-(\d{2})\.[A-Za-z]+$"),
            _re.compile(r"_(\d{4})-(\d{2})_latest\.[A-Za-z]+$"),
            _re.compile(r"_(\d{4})_Q\d-(\d{4})\.[A-Za-z]+$"),
        ]
    from calendar import monthrange
    from datetime import date as _d

    def eom(y, m):
        return _d(y, m, monthrange(y, m)[1])

    m = _NAME_WIN[0].search(name)
    if m:
        g = [int(x) for x in m.groups()]
        return _d(g[0], g[1], g[2]), _d(g[3], g[4], g[5])
    m = _NAME_WIN[1].search(name)
    if m:
        g = [int(x) for x in m.groups()]
        return _d(g[0], g[1], g[2]), _d.max
    m = _NAME_WIN[2].search(name)
    if m:
        g = [int(x) for x in m.groups()]
        return _d(g[0], g[1], 1), eom(g[2], g[3])
    m = _NAME_WIN[3].search(name)
    if m:
        g = [int(x) for x in m.groups()]
        return _d(g[0], g[1], 1), _d.max
    m = _NAME_WIN[4].search(name)
    if m:
        g = [int(x) for x in m.groups()]
        return _d(g[0], 1, 1), _d(g[1], 12, 31)
    return None


def name_order(paths) -> list:
    """Sắp danh sách file theo cửa sổ ĐỌC TỪ TÊN, để gộp last-wins ra kết quả tất định.

    Thứ tự: file không đọc được cửa sổ đứng TRƯỚC (nền lịch sử), rồi tăng dần theo
    `(đầu, cuối, tên)`. Bản pull lại cho một cửa sổ GẦN hơn có `đầu` muộn hơn nên được
    áp SAU — đúng ý "bản pull mới nhất thắng ở những ngày nó phủ", nhưng không để bản
    lịch sử dài ghi đè lên bản pull lại.
    """
    from datetime import date as _d

    def key(p):
        w = name_window(Path(p).name)
        if w is None:
            return (0, _d.min, _d.min, str(p))
        return (1, w[0], w[1], str(p))

    return sorted(paths, key=key)


def sha256_of(path, chunk: int = 1 << 20) -> str:
    """Mã băm nội dung file — dùng làm dấu vết phiên bản dữ liệu trong sổ nguồn."""
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            b = fh.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def sha256_lf(path, chunk: int = 1 << 20) -> tuple:
    """Băm nội dung SAU KHI chuẩn hoá xuống dòng (CRLF/CR → LF). Trả `(băm, số byte)`.

    VÌ SAO KHÔNG BĂM NGUYÊN BYTE. Kho thô nằm trong git, và `git pull`/`git checkout`
    viết lại đầu dòng theo cấu hình từng máy. Đo ngày 26/08/2026 trên bản kê nguồn kỳ
    2026-07: **534/726 file thô lệch kích thước thuần tuý vì CRLF↔LF**, trong khi **0
    file đổi nội dung thật** (`git diff --numstat` trên cùng cây trả 0 dòng đổi). Sổ
    nguồn băm nguyên byte sẽ báo "lệch" cho gần ba phần tư số nguồn ngay sau một lần
    pull — tức là một cổng kêu suốt, và cổng kêu suốt thì không ai nghe nữa.

    `số byte` trả về là số byte ĐÃ CHUẨN HOÁ (đại lượng so sánh được giữa các máy), khác
    với `Path.stat().st_size` là số byte trên đĩa của máy này.
    """
    import hashlib
    h = hashlib.sha256()
    n = 0
    pending = b""
    with open(path, "rb") as fh:
        while True:
            b = fh.read(chunk)
            if not b:
                break
            b = pending + b
            pending = b""
            # CR ở cuối khối có thể là nửa đầu của một CRLF bị cắt giữa hai lần đọc —
            # giữ lại, ghép vào khối sau, nếu không cùng một file băm ra hai kết quả
            # tuỳ kích thước khối đọc.
            if b.endswith(b"\r"):
                pending, b = b[-1:], b[:-1]
            b = b.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
            h.update(b)
            n += len(b)
    if pending:                      # CR đơn độc ở cuối file cũng là một dấu xuống dòng
        h.update(b"\n")
        n += 1
    return h.hexdigest(), n


def keyword_groups() -> dict:
    """Nhóm từ khoá quảng cáo tìm kiếm — đọc `paid_ad_groups` của dự án đang chạy.

    Nhà của taxonomy này là config/keyword_taxonomy.json (vùng khai báo riêng sản phẩm).
    Thiếu khai báo thì BÁO LỖI RÕ, không lặng lẽ dùng taxonomy của sản phẩm khác.
    """
    import json
    p = ROOT / "config" / "keyword_taxonomy.json"
    if not p.exists():
        raise SystemExit("Thiếu config/keyword_taxonomy.json")
    cfg = json.loads(p.read_text(encoding="utf-8-sig"))
    code = main_product()
    block = ((cfg.get(code) or {}).get("paid_ad_groups")) or {}
    if not block.get("groups"):
        raise SystemExit(
            f"config/keyword_taxonomy.json chưa khai `{code}.paid_ad_groups` — "
            "khai nhóm từ khoá quảng cáo của sản phẩm đang chạy "
            "(xem scripts/ua_weekly/README.md)."
        )
    return {"fallback": block.get("fallback", "Khác"),
            "groups": [{"name": n, "pattern": rx} for n, rx in block["groups"]]}


def trend_days(P) -> dict:
    """{mã tuần ISO: số ngày của tuần đó THỰC SỰ nằm trong cửa sổ trend}.

    VÌ SAO PHẢI CÓ. Chuỗi 8 tuần cắt tại `CUR[1]`, mà kỳ báo cáo không nhất thiết kết
    thúc vào Chủ nhật: kỳ 01–07/08/2026 dừng ở thứ Sáu nên cột tuần cuối chỉ chứa 5
    ngày rồi bị đem so với 7 tuần đủ. Đo trên chính kỳ đó: trung vị cột cuối / cột liền
    trước = 0,697 (ASO) và 0,717 (Overview) — đúng bằng 5/7 = 0,714, tức gần như toàn
    bộ "mức giảm" của cột cuối là hiệu ứng độ dài cột. Trang khi ấy đóng dấu "bất
    thường" cho 87/94 lát ASO và 60/74 lát Paid, hầu hết là báo động giả.

    Con số này thuộc TẦNG DỮ LIỆU (luật 6 của bộ dựng): renderer chỉ được đọc, không
    được tự suy lại từ nhãn tuần.
    """
    from datetime import date, timedelta
    lo, hi = P.trend_from, P.cur[1]
    out = {}
    for w in P.trend_weeks:
        y, n = int(w[:4]), int(w.split("-W")[1])
        mon = date.fromisocalendar(y, n, 1)
        out[w] = sum(1 for i in range(7) if lo <= mon + timedelta(days=i) <= hi)
    return out
