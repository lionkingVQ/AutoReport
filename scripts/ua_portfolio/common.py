#!/usr/bin/env python3
"""Nền dùng chung của báo cáo danh mục UA — đường dẫn, nhóm ngôn ngữ, gộp lát theo tập ghép.

VỊ TRÍ TRONG HỆ THỐNG. Báo cáo này KHÔNG có đường ống dữ liệu riêng. Nó đọc đúng ba file lát mà
bộ báo cáo tuần (`scripts/ua_weekly/`) sinh ra cho một kỳ — `aso_slices.json`, `paid_slices.json`,
`ov_slices.json` — rồi gộp lên (nền tảng × thị trường × nhóm ngôn ngữ). Nhờ vậy hai báo cáo không
thể nói hai con số khác nhau; muốn đổi cách đo thì sửa ở bộ tuần, chỗ này tự theo.

LUẬT SỐ HỌC QUAN TRỌNG NHẤT — SO KỲ TRÊN TẬP GHÉP. Cộng thẳng mọi lát của kỳ này rồi so với tổng
của kỳ trước là so hai rổ khác nhau: kỳ trước thiếu lát nào thì mức tăng thành ảo. Đo 23/08/2026
trên chính kỳ tháng 7: cộng thô ra iOS "+317% cùng kỳ" chỉ vì báo cáo phân tích của Apple giữ
khoảng 7 tháng nên tháng 7/2025 chỉ có một sản phẩm có số. Vì vậy mọi phép so kỳ ở đây chỉ tính
trên các lát CÓ SỐ Ở CẢ HAI KỲ, và luôn trả kèm số lát ghép được để người đọc thấy mẫu số.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# APPEND, không insert: bộ tuần có module trùng tên với bộ này (common, render, run, gate...).
# Chèn lên đầu đường tìm kiếm thì `import render` của bộ này lại nạp render của bộ tuần, và lỗi chỉ
# hiện ra tuỳ THỨ TỰ import của file gọi — đã dính khi viết cổng kiểm.
for _p in (ROOT / "scripts", ROOT / "scripts" / "ua_weekly"):
    if str(_p) not in sys.path:
        sys.path.append(str(_p))

from product import portfolio_dir  # noqa: E402

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

# Thư mục kỳ của bộ báo cáo tuần — nguồn lát của báo cáo này.
WEEKLY_DIR = portfolio_dir("Reports", "UA", "weekly")
AUDITED = portfolio_dir("Audited", "ua-portfolio", ensure=True)
VISUAL = portfolio_dir("Reports", "Visual", ensure=True)
NOTES_DIR = VISUAL / "_notes"
MOCK_DIR = VISUAL / "_mock"
ASA_AUDITED = portfolio_dir("Audited", "asa-category")

PERIODS = ("cur", "pop", "yoy")
PERIOD_VN = {"cur": "kỳ này", "pop": "liền kỳ", "yoy": "cùng kỳ năm trước"}


# ------------------------------------------------------------------ nhóm ngôn ngữ

def lang_groups() -> dict:
    """{mã nhóm: {label, apps}} — đọc config/keyword_taxonomy.json, không gõ cứng ở đây."""
    cfg = json.loads((ROOT / "config" / "keyword_taxonomy.json").read_text(encoding="utf-8"))
    groups = (cfg.get("portfolio_categories") or {}).get("language_groups") or {}
    if not groups:
        raise SystemExit("config/keyword_taxonomy.json thiếu portfolio_categories.language_groups")
    return groups


def lang_of_product() -> dict:
    """{mã sản phẩm: mã nhóm ngôn ngữ}."""
    out = {}
    for code, spec in lang_groups().items():
        for app in (spec.get("apps") or []):
            out[app] = code
    return out


def team_groups() -> dict:
    """{mã team: {label, apps}} — cùng sổ khai, cùng khuôn với `lang_groups`.

    Nhóm TEAM trả lời "ai chịu trách nhiệm", nhóm NGÔN NGỮ trả lời "thị trường tiếng nào" — hai câu
    hỏi khác nhau nên hai bảng khác nhau, dù cùng nằm trên một tập sản phẩm. Khoá `_doc` bị bỏ vì
    nó là chú thích của file, không phải một nhóm.
    """
    cfg = json.loads((ROOT / "config" / "keyword_taxonomy.json").read_text(encoding="utf-8"))
    groups = (cfg.get("portfolio_categories") or {}).get("team_groups") or {}
    groups = {k: v for k, v in groups.items() if not k.startswith("_") and isinstance(v, dict)}
    if not groups:
        raise SystemExit("config/keyword_taxonomy.json thiếu portfolio_categories.team_groups")
    return groups


def team_of_product() -> dict:
    """{mã sản phẩm: mã team}. Sản phẩm chưa khai team → KHÔNG có khoá, và `paired_sum` bỏ ô đó."""
    out = {}
    for code, spec in team_groups().items():
        for app in (spec.get("apps") or []):
            out[app] = code
    return out


def team_label(code: str) -> str:
    return (team_groups().get(code) or {}).get("label") or code


def lang_label(code: str) -> str:
    if code == "ALL":
        return "Tất cả"
    g = lang_groups().get(code) or {}
    return g.get("label") or code


# ------------------------------------------------------------------ số & chữ

def num(x, d=0.0) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return d


def vn(x, dec: int = 0) -> str:
    """Số kiểu Việt: 1234.5 -> '1.234,5'. None -> '—'."""
    if x is None:
        return "—"
    s = f"{float(x):,.{dec}f}"
    return s.replace(",", "\x00").replace(".", ",").replace("\x00", ".")


def pct(x, dec: int = 1) -> str:
    return "—" if x is None else f"{vn(x, dec)}%"


def signed(x, dec: int = 1, unit: str = "%") -> str:
    if x is None:
        return "—"
    return ("+" if x >= 0 else "−") + vn(abs(x), dec) + unit


def delta_pct(cur, base):
    """% chênh lệch, None khi không so được (thiếu số hoặc gốc bằng 0)."""
    if cur is None or base in (None, 0):
        return None
    return (cur - base) / base * 100


# ------------------------------------------------------------------ gộp lát

FIELDS = ("total", "ads", "organic", "spend")


def slice_key(key: str) -> tuple:
    """Tách khoá lát 'MÃ|Store|ThịTrường' thành tuple 3 phần."""
    parts = key.split("|")
    if len(parts) != 3:
        raise ValueError(f"khoá lát không đúng 3 thành phần: {key!r}")
    return tuple(parts)


# Tỉ số hai trường: mẫu số và tử số PHẢI đo trên cùng một tập lát, nếu không thì ra tỉ trọng mua
# 105,6% (đã dính khi soi trang: `ads` ghép được 24 lát mà `total` chỉ 5). Mỗi cặp dưới đây được
# cộng riêng, chỉ trên những lát có ĐỦ CẢ HAI trường ở CẢ HAI kỳ.
RATIO_PAIRS = (("ads", "total"), ("spend", "total"), ("organic", "ads"),
               ("spend", "ads"))


def paired_sum(slices: dict, keyf, want_lang: str | None = None,
               lang_map: dict | None = None, *,
               fields: tuple = FIELDS, ratio_pairs: tuple = RATIO_PAIRS) -> dict:
    """Gộp lát theo `keyf`, mỗi ô trả cả bản CỘNG THÔ và bản CỘNG TRÊN TẬP GHÉP.

    Trả {ô: {
        'cur' / 'pop' / 'yoy':            tổng thô từng kỳ (chỉ để biết quy mô)
        'n_ok':                           số lát có số ở kỳ này
        'pair_pop' / 'pair_yoy':          số lát ghép được
        'cur_vs_pop' / 'pop_paired':      cặp số để so liền kỳ  (chỉ trên tập ghép)
        'cur_vs_yoy' / 'yoy_paired':      cặp số để so cùng kỳ
      }} cho từng trường trong `fields`, tên khoá dạng '<trường>_<hậu tố>'.

    `fields` / `ratio_pairs` THAM SỐ HOÁ, mặc định đúng bằng hai hằng UA ở trên — nên mọi lời gọi
    cũ đi qua đây không đổi một bit. Có tham số vì tab Business đo BỘ TRƯỜNG KHÁC (doanh thu, chi
    phí, số đơn) trên cùng một luật tập-ghép; dựng một hàm gộp thứ hai cho nó là dựng một đường số
    thứ hai, và hai đường số rồi sẽ trôi khỏi nhau ở đúng chỗ khó nhất (nhánh dự phòng của
    `_ratio`). Một hàm, hai bảng khai.
    """
    lang_map = lang_map or lang_of_product()
    acc: dict = defaultdict(lambda: defaultdict(float))
    cnt: dict = defaultdict(lambda: defaultdict(int))
    for key, sl in slices.items():
        if (sl or {}).get("state") != "ok":
            continue
        code, plat, mkt = slice_key(key)
        if want_lang and want_lang != "ALL" and lang_map.get(code) != want_lang:
            continue
        cell = keyf(code, plat, mkt)
        if cell is None:
            continue
        cnt[cell]["n_ok"] += 1
        for f in fields:
            vals = sl.get(f) or {}
            cur = vals.get("cur")
            if isinstance(cur, (int, float)):
                acc[cell][f"{f}_cur"] += cur
                cnt[cell][f"{f}_n"] += 1
            for other in ("pop", "yoy"):
                base = vals.get(other)
                if isinstance(base, (int, float)):
                    acc[cell][f"{f}_{other}"] += base
                # tập ghép: chỉ khi CẢ HAI kỳ đều có số
                if isinstance(cur, (int, float)) and isinstance(base, (int, float)):
                    acc[cell][f"{f}_cur_vs_{other}"] += cur
                    acc[cell][f"{f}_{other}_paired"] += base
                    cnt[cell][f"{f}_pair_{other}"] += 1
        for a, bfield in ratio_pairs:
            va, vb = sl.get(a) or {}, sl.get(bfield) or {}
            for other in ("cur", "pop", "yoy"):
                if other == "cur":
                    xa, xb = va.get("cur"), vb.get("cur")
                    if isinstance(xa, (int, float)) and isinstance(xb, (int, float)):
                        acc[cell][f"r_{a}_{bfield}_cur_a"] += xa
                        acc[cell][f"r_{a}_{bfield}_cur_b"] += xb
                        cnt[cell][f"r_{a}_{bfield}_n_cur"] += 1
                    continue
                ca, cb = va.get("cur"), vb.get("cur")
                oa, ob = va.get(other), vb.get(other)
                if all(isinstance(x, (int, float)) for x in (ca, cb, oa, ob)):
                    acc[cell][f"r_{a}_{bfield}_{other}_a"] += oa
                    acc[cell][f"r_{a}_{bfield}_{other}_b"] += ob
                    cnt[cell][f"r_{a}_{bfield}_n_{other}"] += 1
    out = {}
    for cell, vals in acc.items():
        row = dict(vals)
        row.update({k: v for k, v in cnt[cell].items()})
        out[cell] = row
    return out


def d_paired(row: dict, field: str, other: str):
    """% chênh lệch của `field` so với kỳ `other`, TÍNH TRÊN TẬP GHÉP. None khi không ghép được."""
    n = row.get(f"{field}_pair_{other}") or 0
    if not n:
        return None
    return delta_pct(row.get(f"{field}_cur_vs_{other}"), row.get(f"{field}_{other}_paired"))


def _ratio(row: dict, a: str, b: str, period: str):
    """Tỉ số `a/b` ở một kỳ, ưu tiên tập lát có ĐỦ CẢ HAI trường.

    Cộng riêng từng trường rồi chia là bẫy: kỳ nào một trường đo được nhiều lát hơn trường kia thì
    tỉ số ra sai lệch — tỉ trọng mua từng ra 105,6% vì tử số có 24 lát mà mẫu số chỉ 5.
    """
    if row.get(f"r_{a}_{b}_n_{period}"):
        num, den = row.get(f"r_{a}_{b}_{period}_a"), row.get(f"r_{a}_{b}_{period}_b")
    else:  # hàng dựng theo lối cũ, không có cặp ghép
        num, den = row.get(f"{a}_{period}"), row.get(f"{b}_{period}")
    if not den or num is None:
        return None
    return num / den


def mix(row: dict, period: str = "cur"):
    """Tỉ trọng phần mua trên tổng (%), None khi tổng rỗng."""
    r = _ratio(row, "ads", "total", period)
    return None if r is None else r * 100


def mix_over(row: dict, period: str = "cur") -> bool:
    """True khi lượt cài các kênh tự báo NHIỀU HƠN tổng của cửa hàng.

    Không phải lỗi cộng: hai số đến từ hai phép đo khác nhau (cửa hàng đếm theo thiết bị, kênh tự
    báo theo lượt gán). Khi đó phần tự nhiên là số dư âm nên bộ tuần để trống, và tỉ trọng mua vượt
    100%. Phải hiện kèm cảnh báo, KHÔNG được lặng lẽ in ra như một tỉ trọng bình thường.
    """
    m = mix(row, period)
    return m is not None and m > 100.5


def organic_leverage(row: dict, period: str = "cur"):
    """Đòn gánh tự nhiên = user tự nhiên trên mỗi user mua. None khi chưa đo được phần mua."""
    return _ratio(row, "organic", "ads", period)


def cost_per_user(row: dict, period: str = "cur"):
    return _ratio(row, "spend", "total", period)


def mix_paired(row: dict, other: str):
    """Tỉ trọng mua của kỳ so sánh — cùng luật tập ghép như kỳ này."""
    return mix(row, other)


def cpu_paired(row: dict, other: str):
    """Chi mỗi user của kỳ so sánh — cùng luật tập ghép như kỳ này."""
    return cost_per_user(row, other)


def ratio_pairs_n(row: dict, a: str, b: str, other: str) -> int:
    """Số lát dùng để tính tỉ số `a/b` ở kỳ `other` — luôn ghi cạnh tỉ số làm mẫu số."""
    return int(row.get(f"r_{a}_{b}_n_{other}") or 0)


def cpi(row: dict, period: str = "cur"):
    return _ratio(row, "spend", "ads", period)
