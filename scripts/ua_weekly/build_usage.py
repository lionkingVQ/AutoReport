#!/usr/bin/env python3
"""Tầng SỐ của chiều **Prod Usage** — bốn chỉ số dùng-sản-phẩm cho trang bổ danh mục.

Chạy:
    python scripts/ua_weekly/build_usage.py --period 2026-08
    python scripts/ua_weekly/build_usage.py --week 2026-08-01:2026-08-31 --out <thư mục>

BỐN CHỈ SỐ (Leader MKT chốt 13/09/2026: *"bổ sung Retention D1 D7, DAU/MAU, Session/AU vào report
khi decomposition, đặt tên các mục này là Prod Usage"*):

    Retention D1 · Retention D7 · DAU/MAU · Session/AU

VÌ SAO CHẶNG NÀY ĐỨNG Ở ĐÂY, KHÔNG Ở `ua_portfolio/`. Luật §1 của bộ dựng danh mục: trang bổ
**KHÔNG có đường ống dữ liệu riêng** — nó chỉ đọc file lát mà bộ tuần sinh ra. Chặng này vì thế là
nơi duy nhất chạm vào kho thô `Product Performance Metrics`, và nó ghi `usage_slices.json` đứng
CẠNH `ov_slices.json` / `paid_slices.json` / `aso_slices.json` / `bus_slices.json`.

═════════════════════════════════════════════════════════════════════════════════════════════════
ĐIỀU KHOẢN GỐC: **KHÔNG CÓ MỘT PHÉP CỘNG NÀO TRONG FILE NÀY.**

Bốn chỉ số này là TỈ LỆ, và **mẫu số thật của chúng KHÔNG nằm trong bất kỳ cột nào của nguồn**.
Suy ngược phân số từ chính tỉ lệ (`Fraction(...).limit_denominator`) trên một ô thật kỳ 08/2026:
mẫu số của `R7 Rate1` ra **2** trong khi `New User1` của đúng ô ấy là **162**. Nguồn đếm đoàn hệ
theo một định nghĩa riêng mà nó không phơi ra.

Hệ quả đo được — ba phép cộng "hiển nhiên đúng" đều SAI:

  · cộng theo NGÀY để ra một tháng   → không có mẫu số để cân, mọi trọng số đều là phỏng đoán;
  · cộng ANDROID + iOS               → một ngày thật: Android 11,54% (đoàn hệ 470) + iOS 50,00%
                                        (đoàn hệ 162) cho 21,46%, trong khi dòng `App` của CHÍNH
                                        nguồn ngày đó là 12,03% — lệch **+78%**, dù `New User1`
                                        cộng khớp TỪNG NGƯỜI (470 + 162 = 632);
  · cộng ngang THỊ TRƯỜNG            → 13 sản phẩm kỳ 08/2026: `Retention D1` lệch +2,5%..+316%,
                                        `Retention D7` lệch +5,7%..**+1.310%**.

⇒ Vì vậy MỌI ô mà trang cần đọc đều do **chính Power BI tính sẵn ở đúng độ cắt ấy**, ở hạt THÁNG:
   từng thị trường lẻ × {Android · iOS · App} · hai rổ `Other` · dòng `Total`.
   File này chỉ CHỌN ô, không cộng ô. Độ cắt nào nguồn không có thì trang in `—` kèm lý do.

   > ĐÍNH CHÍNH (13/09/2026). Lúc hỏi Leader, con số đưa ra là *"+0,6%..+2,4%, sản phẩm nhỏ tới
   > +59%"* và Leader chọn *"gộp một phần thì đánh dấu ≈"*. Đo lại bằng đúng mẫu số của nguồn thì
   > biên độ thật là **+2,5%..+1.310%**; ở biên độ đó một dấu ≈ là mời người đọc tin một con số sai
   > gấp mười bốn lần, nên chỗ ấy chuyển sang `—`. Phần Leader chốt mà VẪN GIỮ NGUYÊN: *"node phủ
   > đủ thị trường thì lấy thẳng dòng tổng của Power BI"* — đó chính là dòng `Total`.

NGOẠI LỆ DUY NHẤT, và nó được khai chứ không giấu: **gộp NHIỀU SẢN PHẨM**. Nguồn không có và không
thể có một dòng "cả danh mục" — hai app là hai tập người dùng khác nhau. Node nhóm ngôn ngữ / nhóm
team / cả danh mục vì thế là TRUNG BÌNH CÓ TRỌNG SỐ giữa các sản phẩm, đúng khuôn mà mọi chỉ số
danh mục khác đang dùng, và trọng số đi kèm từng ô ngay trong file này (`w_new` cho hai dòng
Retention, `w_dau`/`w_mau` cho hai dòng còn lại). Trang PHẢI nói ra điều đó ở node như vậy.

═════════════════════════════════════════════════════════════════════════════════════════════════
KỲ ĐỐI CHIẾU CỦA CHIỀU NÀY LÀ **THÁNG DƯƠNG LỊCH**, KHÁC KỲ ĐỐI CHIẾU CỦA TRANG — và đó là hệ quả
bắt buộc của điều khoản trên, không phải một lựa chọn.

Trang so `liền kỳ` bằng ĐÚNG SỐ NGÀY liền trước (kỳ tháng 7 có 31 ngày → liền kỳ là 31/05–30/06),
mà nguồn chỉ tính được tỉ lệ cho một THÁNG TRỌN. Không có đường nào dựng ra con số của một cửa sổ
lệch ngày: cộng ngày lại là quay về đúng phép cộng vừa bị cấm. Vì vậy chiều này đọc:

    cur = tháng dương lịch của kỳ (kỳ phải PHỦ TRỌN tháng ấy, nếu không thì không có số)
    pop = tháng dương lịch liền trước          yoy = cùng tháng năm trước

Trang in câu ấy ngay ở khối đọc; hai kỳ đối chiếu KHÔNG được trộn với hai kỳ của phần còn lại.

`Web` KHÔNG CÓ Ở ĐÂY: đo một sản phẩm T7/2026, Web có 1.017.676 "người dùng mới" so với 96.541 của
app và R1 0,7% so với 19,8% — nó là một giống khác, không phải nền tảng thứ ba. Vũ trụ của bốn chỉ
số này là **App = Android + iOS**, đúng như nguồn và như trang report đã chốt.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import manifest
from common import REPORT_DIR, utf8_stdout
from period import Period

utf8_stdout()

import product  # noqa: E402  (common đã đưa scripts/ vào sys.path)
import registry  # noqa: E402

PERIODS = ("cur", "pop", "yoy")
OUT_NAME = "usage_slices.json"

#: Trần cỡ gói nhúng, cùng khuôn `build_bus.SIZE_CAP`. Vượt thì DỪNG — không nén thành
#: mảng-theo-vị-trí (đúng cái bẫy `explore.py` đầu file đã khai), và KHÔNG nới con số này.
SIZE_CAP = 160 * 1024

#: Họ dữ liệu — khai trong `config/data_scopes.json`, cùng tên mà bộ kéo ghi ra.
FAMILY = "Product Performance Metrics"

#: Nền tảng vào file lát. `App` CÓ MẶT như một giá trị thật (nguồn tính riêng), vì node không cắt
#: theo nền tảng phải đọc nó chứ không được cộng Android với iOS — xem điều khoản gốc.
PLATS = ("Android", "iOS", "App")
APP = "App"

TOTAL_MKT = "Total"
BUCKET_MKT = "Other"
BUCKET_CORE_MKT = "OtherCore"

#: Tên cột GIỮ NGUYÊN VĂN của Power BI. Đổi tên cho gọn là mất đường tra ngược về đo nào trên BI.
SRC = {"r1": "R1 Rate1", "r7": "R7 Rate1", "daumau": "DAU/MAU1", "sessau": "Session/AU1"}
COL_NEW, COL_DAU, COL_MAU = "New User1", "DAU1", "MAU1"

#: BỐN CHỈ SỐ, nhưng chỉ BA trường được LƯU — và trường thứ tư vắng vì nó DỰNG LẠI ĐƯỢC KHÍT.
#:
#: `DAU/MAU` của nguồn bằng ĐÚNG `DAU1 / MAU1` của chính dòng đó (cổng 5 đo lại điều này trên mọi ô
#: mỗi lượt chạy, dung sai 1e-9). Mà `DAU1` và `MAU1` đã phải có mặt làm TRỌNG SỐ cho phép gộp
#: nhiều sản phẩm, nên lưu thêm cột `daumau` là lưu cùng một sự thật hai lần — vừa tốn gói vừa mở
#: đúng cửa mà §36 canh: hai con số cùng tên trôi khỏi nhau ở lần làm tròn sau.
#:
#: `w`: trọng số dùng khi gộp NHIỀU SẢN PHẨM — ngoại lệ duy nhất của luật "không cộng".
METRICS = (
    ("r1", "pct", "w_new"),
    ("r7", "pct", "w_new"),
    ("sessau", "num", "w_dau"),
)
#: Chỉ số DỰNG LẠI lúc đọc: `(tên, tử, mẫu, kiểu)` — cùng khuôn `explore.DERIVED_*`.
DERIVED = (("daumau", "w_dau", "w_mau", "pct"),)
WEIGHTS = ("w_new", "w_dau", "w_mau")
FIELDS = tuple(m[0] for m in METRICS) + WEIGHTS

#: Số chữ số thập phân khi ghi. Bốn chữ số của một tỉ lệ là 19,17% — đủ cho mọi chỗ trang in, và
#: 0,01 điểm nhỏ hơn mọi ngưỡng trang dùng. Trọng số là phép ĐẾM NGƯỜI nên về số nguyên. Làm tròn
#: ở đây KHÔNG đụng phép cộng nào (file này không có phép cộng nào) — nó chỉ là chuyện cỡ gói.
ROUND = {"r1": 6, "r7": 6, "sessau": 4} | {w: 0 for w in WEIGHTS}

#: Trần tin được của một tỉ lệ đọc từ nguồn. Nguồn CÓ ô `DAU/MAU1` > 1 ở hạt quá nhỏ — đó là đo
#: hỏng, không phải "thị trường tốt bất thường"; ô như vậy ghi `None` kèm đếm ở `_coverage`.
RATE_MAX = 1.0


def _num(x):
    if x is None:
        return None
    s = str(x).strip()
    if not s:
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    return v if v == v and v not in (float("inf"), float("-inf")) else None


def month_key(a: date, b: date):
    """Nhãn tháng của một cửa sổ — hoặc `None` nếu cửa sổ KHÔNG phủ trọn một tháng dương lịch.

    `None` không phải một thiếu sót: nguồn chỉ tính được tỉ lệ cho một tháng trọn, nên một kỳ lệch
    ngày là một kỳ chiều này KHÔNG đọc được. Trả `None` rồi khoá còn hơn dựng một con số bằng phép
    cộng vừa bị cấm ở đầu file.
    """
    if a.day != 1:
        return None
    last = date(a.year + (a.month == 12), a.month % 12 + 1, 1) - timedelta(days=1)
    return a.isoformat() if b == last else None


def period_months(P: Period) -> dict:
    """{kỳ: nhãn tháng} — `cur` từ chính kỳ, `pop`/`yoy` là tháng dương lịch, KHÔNG theo `P.pop`.

    Xem phần "KỲ ĐỐI CHIẾU" ở đầu file: `P.pop` là "đúng số ngày liền trước", một cửa sổ lệch
    ngày mà nguồn không có số. Chiều này vì thế tự khai kỳ đối chiếu của nó và trang phải in ra.
    """
    cur = month_key(*P.cur)
    if cur is None:
        return {}
    y, m = int(cur[:4]), int(cur[5:7])
    pop = date(y - (m == 1), 12 if m == 1 else m - 1, 1).isoformat()
    yoy = date(y - 1, m, 1).isoformat()
    return {"cur": cur, "pop": pop, "yoy": yoy}


def _rows(code: str):
    """Mọi dòng hạt THÁNG của một sản phẩm. Thiếu file thì rỗng — không phải lỗi."""
    root = product.raw_dir(FAMILY, code=code)
    if not root.exists():
        return
    prefix = product.file_prefix(code)
    for year_dir in sorted(p for p in root.iterdir() if p.is_dir() and p.name.isdigit()):
        path = year_dir / f"{prefix}productPerf_monthly_{year_dir.name}.csv"
        if not path.exists():
            continue
        with path.open(encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                yield path, row


class Data:
    def __init__(self):
        self.cells: dict = {}       # (mã, nền tảng, thị trường) -> {trường: [cur, pop, yoy]}
        self.files: dict = {}
        self.prods: set = set()
        self.mkts: set = set()
        self.n_rows = 0
        self.dropped: dict = defaultdict(int)
        self.months: dict = {}
        #: Bằng chứng cho cổng 5 — (ô, kỳ, `DAU/MAU1` của nguồn, `DAU1/MAU1` dựng lại).
        self.dm_checked = 0
        self.dm_bad: list = []


def collect(P: Period, codes=None) -> Data:
    d = Data()
    d.months = period_months(P)
    if not d.months:
        return d
    want = {v: i for i, v in enumerate(d.months[p] for p in PERIODS)}
    for code in (codes if codes is not None else registry.project_codes()):
        for path, row in _rows(code):
            month = (row.get("Month") or "").strip()
            mkt = (row.get("Market") or "").strip()
            plat = (row.get("Platform") or "").strip()
            if month not in want:
                continue
            if not mkt or plat not in PLATS:
                if plat and plat not in PLATS:
                    d.dropped[f"nền tảng ngoài vũ trụ App ({plat})"] += 1
                continue
            idx = want[month]
            rec = d.files.setdefault(path, [0, code])
            rec[0] += 1
            d.n_rows += 1
            cell = d.cells.setdefault((code, plat, mkt),
                                      {f: [None, None, None] for f in FIELDS})
            for name, _kind, _w in METRICS:
                v = _num(row.get(SRC[name]))
                if v is None:
                    continue
                if name != "sessau" and not (0 <= v <= RATE_MAX):
                    d.dropped[f"{SRC[name]} ngoài 0..1"] += 1
                    continue
                cell[name][idx] = v
            for w, col in (("w_new", COL_NEW), ("w_dau", COL_DAU), ("w_mau", COL_MAU)):
                cell[w][idx] = _num(row.get(col))
            # Bằng chứng cho cổng 5: cột `DAU/MAU1` của nguồn KHÔNG được lưu, nên phải chứng minh
            # ở đây rằng nó dựng lại được khít từ hai trọng số — mỗi lượt chạy, trên mọi ô.
            dm, wd, wm = _num(row.get(SRC["daumau"])), cell["w_dau"][idx], cell["w_mau"][idx]
            if dm is not None and wd is not None and wm:
                d.dm_checked += 1
                if abs(dm - wd / wm) > 1e-9:
                    d.dm_bad.append((f"{code}|{plat}|{mkt}", PERIODS[idx], dm, wd / wm))
            if mkt not in (TOTAL_MKT,):
                d.mkts.add(mkt)
            d.prods.add(code)
    return d


def gate_period(d: Data, P: Period) -> list:
    """CỔNG 1 — kỳ phải PHỦ TRỌN một tháng dương lịch, nếu không thì chiều này không có số."""
    if d.months:
        return []
    a, b = P.cur
    return [f"cổng 1 · kỳ {a} → {b} không phủ trọn một tháng dương lịch. Nguồn chỉ tính được bốn "
            f"tỉ lệ Prod Usage cho một THÁNG TRỌN (xem đầu file), nên không có con số nào dựng "
            f"được cho kỳ này — dựng bằng phép cộng là đúng cái bị cấm. Chạy kỳ tháng, hoặc bỏ "
            f"chặng này khỏi lượt dựng."]


def gate_grid(d: Data) -> list:
    """CỔNG 2 — mỗi sản phẩm có số phải có ĐỦ bộ độ cắt mà trang sẽ tra.

    Thiếu một độ cắt là một node trên trang mất số mà không ai thấy: mọi node khác vẫn đầy, và
    không có phép cộng nào để đối chiếu vì file này cố ý không có phép cộng nào.
    """
    errs = []
    for code in sorted(d.prods):
        have = {(p, m) for (c, p, m) in d.cells if c == code}
        plats = sorted({p for (p, _m) in have})
        # NỀN TẢNG NÀO CÓ MẶT THÌ ĐÒI ĐỦ BA RỔ Ở NỀN TẢNG ẤY — không đòi đủ ba nền tảng.
        # Sản phẩm mới nối vào report có thể chỉ có dòng `App` (đo 13/09/2026: một sản phẩm có
        # đúng 27 dòng, toàn bộ là `App`, không một dòng Android/iOS nào). Đòi đủ ba nền tảng ở đó
        # là chặn một lượt dựng vì một sự thật của nguồn, chứ không vì một lỗi.
        if not plats:
            errs.append(f"cổng 2 · {code}: có mặt trong kho mà không có dòng nào ở nền tảng nào")
            continue
        for plat in plats:
            for mkt in (TOTAL_MKT, BUCKET_MKT, BUCKET_CORE_MKT):
                if (plat, mkt) not in have:
                    errs.append(f"cổng 2 · {code}: có dòng ở nền tảng `{plat}` mà thiếu rổ "
                                f"`{mkt}` — kéo lại bằng `powerbi_api_productperf.py --monthly`, "
                                f"đừng cộng tay từ các dòng khác")
    return errs


def gate_markets(d: Data) -> list:
    """CỔNG 3 — mọi mã kéo lẻ đã khai phải CÓ MẶT ở ít nhất một sản phẩm.

    Mã khai mà không kéo về dòng nào thì gần như chắc chắn `powerbi_name` sai, và cái sai đó im
    lặng tuyệt đối: thị trường ấy rơi vào rổ, file vẫn đủ dòng, chỉ thiếu đúng một node trên trang.
    """
    want = set(registry.market_codes("product_perf", include_inactive=True))
    missing = sorted(want - d.mkts)
    if not missing:
        return []
    return [f"cổng 3 · {missing} khai trong view `product_perf` mà kho thô hạt tháng không có "
            f"dòng nào — soi lại `powerbi_name` trong config/markets.json"]


def gate_app(d: Data) -> tuple:
    """CỔNG 4 — dòng `App` của nguồn phải NẰM GIỮA Android và iOS ở mọi ô có cả hai.

    Đây là phép DƯƠNG rẻ nhất chứng minh ba dòng nền tảng nói về cùng một tập người: một trung
    bình có trọng số luôn nằm giữa hai vế của nó. Nó KHÔNG kiểm được trọng số (mẫu số thật của
    nguồn không phơi ra — xem đầu file), nhưng nó bắt được đúng cái hỏng nguy hiểm: `App` lệch
    HẲN ra ngoài khoảng, tức ba dòng không cùng một phép đo.
    """
    errs, checked = [], 0
    for (code, plat, mkt), cell in sorted(d.cells.items()):
        if plat != APP:
            continue
        a = d.cells.get((code, "Android", mkt))
        b = d.cells.get((code, "iOS", mkt))
        if not a or not b:
            continue
        for name, _kind, _w in METRICS:
            for i, per in enumerate(PERIODS):
                x, y, z = a[name][i], b[name][i], cell[name][i]
                if x is None or y is None or z is None:
                    continue
                checked += 1
                lo, hi = min(x, y), max(x, y)
                if z < lo - 1e-9 or z > hi + 1e-9:
                    errs.append(f"cổng 4 · {code}|{mkt}|{per} · {name}: dòng `App` ra {z:.6f} mà "
                                f"Android {x:.6f} và iOS {y:.6f} — trung bình có trọng số không "
                                f"thể nằm ngoài khoảng của hai vế")
    return errs, checked


def gate_daumau(d: Data) -> list:
    """CỔNG 5 — `DAU/MAU` của nguồn phải bằng ĐÚNG `DAU1 / MAU1` của cùng dòng.

    Cột `DAU/MAU1` KHÔNG được lưu vào file lát (xem `METRICS`), nên điều khoản ấy phải được ĐO chứ
    không được tin: nguồn đổi cách tính `DAU/MAU` mà ta vẫn dựng lại từ hai trọng số thì trang in
    một con số KHÁC hẳn con số trên dashboard, và không có gì kêu.
    """
    if not d.dm_bad:
        return []
    head = d.dm_bad[:5]
    return [f"cổng 5 · {len(d.dm_bad)}/{d.dm_checked} ô có `DAU/MAU1` khác `DAU1/MAU1` — "
            f"trường `daumau` không dựng lại được nữa, phải lưu thẳng cột của nguồn. "
            + " · ".join(f"{k}|{p}: nguồn {a:.9f} vs dựng lại {b:.9f}" for k, p, a, b in head)]


def payload(d: Data, P: Period) -> dict:
    cells = {}
    for (code, plat, mkt), cell in sorted(d.cells.items()):
        out = {}
        for f in FIELDS:
            col = cell[f]
            if all(x is None for x in col):
                continue
            # BA KỲ LÀ MỘT MẢNG THEO VỊ TRÍ, và thứ tự của nó là HỢP ĐỒNG (`_periods`) — đúng
            # khuôn mà gói lá của trang đã dùng (`explore.leaf_payload` → `v: {trường: [c,p,y]}`).
            # Dạng `{"cur":…,"pop":…,"yoy":…}` đọc dễ hơn nhưng tốn 24 byte mỗi trường: đo trên
            # đúng bộ ô này, cả file phồng từ 116 KB lên 217 KB và vượt trần.
            out[f] = [None if col[i] is None else
                      (int(round(col[i])) if ROUND[f] == 0 else round(col[i], ROUND[f]))
                      for i in range(len(PERIODS))]
        if out:
            cells[f"{code}|{plat}|{mkt}"] = out
    return {
        "_unit": "tỉ lệ 0..1 do CHÍNH Power BI tính ở đúng độ cắt của dòng — không cộng dòng nào",
        "_period": P.as_meta(),
        "_months": dict(d.months),
        "_periods": list(PERIODS),
        "_fields": {"metrics": [m[0] for m in METRICS], "weights": list(WEIGHTS)},
        "_metrics": [[m[0], m[1], m[2]] for m in METRICS],
        "_derived": [list(x) for x in DERIVED],
        "_plats": list(PLATS),
        "_buckets": {"product_perf": BUCKET_MKT, "core": BUCKET_CORE_MKT},
        "_luat_cong": (
            "KHÔNG cộng dòng nào. Mẫu số thật của bốn tỉ lệ không có trong nguồn (đo: mẫu số R7 "
            "của một ô là 2 trong khi New User1 của ô ấy là 162), nên mọi độ cắt trang cần đọc "
            "đều đã được Power BI tính sẵn ở hạt THÁNG. Ngoại lệ DUY NHẤT là gộp nhiều SẢN PHẨM "
            "— nguồn không thể có dòng 'cả danh mục' — và khi đó dùng trọng số đi kèm "
            "(w_new cho Retention, w_mau cho DAU/MAU, w_dau cho Session/AU)."),
        "_ky_doi_chieu": (
            "Kỳ đối chiếu của chiều này là THÁNG DƯƠNG LỊCH (liền trước · cùng tháng năm trước), "
            "KHÁC kỳ đối chiếu của trang (đúng số ngày liền trước). Nguồn chỉ tính được tỉ lệ cho "
            "một tháng trọn nên không có đường nào dựng số cho một cửa sổ lệch ngày."),
        "cells": cells,
        "_coverage": {
            "n_prod": len(d.prods),
            "n_mkt": len(d.mkts),
            "prods": sorted(d.prods),
            "mkts": sorted(d.mkts),
            "n_dong": d.n_rows,
            "bo_qua": dict(sorted(d.dropped.items())),
        },
    }


def embed_bytes(res: dict) -> int:
    trim = {k: v for k, v in res.items() if k != manifest.PROV_KEY}
    return len(json.dumps(trim, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


def gate_size(res: dict) -> list:
    n = embed_bytes(res)
    if n <= SIZE_CAP:
        return []
    return [f"cổng 6 · gói nhúng {n:,} byte, vượt trần {SIZE_CAP:,} — ĐỪNG nới trần và ĐỪNG nén "
            f"thành mảng-theo-vị-trí; bớt độ cắt mới là câu trả lời đúng"]


def _stop(errs: list) -> int:
    print(f"✗ build_usage DỪNG — {len(errs)} phép tự kiểm chưa đạt, KHÔNG ghi {OUT_NAME}:")
    for e in errs[:40]:
        print(f"   · {e}")
    if len(errs) > 40:
        print(f"   · … còn {len(errs) - 40} dòng nữa")
    return 2


def _period_arg(spec: str) -> str:
    y, m = (spec or "").split("-")
    y, m = int(y), int(m)
    last = date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)
    return f"{y}-{m:02d}-01:{last.isoformat()}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Tầng số của chiều Prod Usage (retention/engagement)")
    ap.add_argument("--week", default=None, help="tuần ISO hoặc khoảng ngày")
    ap.add_argument("--period", default=None, help="tháng lịch, vd 2026-08")
    ap.add_argument("--out", default=None, help="thư mục ghi payload")
    a = ap.parse_args(argv)

    spec = _period_arg(a.period) if a.period else a.week
    P = Period.from_iso_week(spec) if spec else Period.latest_complete()
    d = collect(P)
    errs = gate_period(d, P)
    if errs:
        return _stop(errs)
    print(f"Kỳ {P.label} · chiều Prod Usage đọc THÁNG DƯƠNG LỊCH: "
          f"cur {d.months['cur'][:7]} · pop {d.months['pop'][:7]} · yoy {d.months['yoy'][:7]}")

    errs4, checked = gate_app(d)
    errs = errs4 + gate_grid(d) + gate_markets(d) + gate_daumau(d)
    if errs:
        return _stop(errs)

    res = payload(d, P)
    errs6 = gate_size(res)
    if errs6:
        return _stop(errs6)

    out = Path(a.out) if a.out else (REPORT_DIR / P.label)
    out.mkdir(parents=True, exist_ok=True)
    r = manifest.Recorder("build_usage")
    for path, (rows, code) in d.files.items():
        r.add(path, "productperf", rows=rows, product=code)
    size = embed_bytes(res)
    res[manifest.PROV_KEY] = r.provenance()
    p = out / OUT_NAME
    # LF tường minh: `.gitattributes` khai LF, còn `write_text` trên Windows đổi `\n` thành `\r\n`.
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, ensure_ascii=False, separators=(",", ":"))

    print(f"Ghi {p}")
    print(f"  lát: {len(res['cells'])} ô · {len(d.prods)} sản phẩm · {len(d.mkts)} thị trường "
          f"· {len(PLATS)} nền tảng")
    print(f"  cổng 1 kỳ phủ trọn tháng dương lịch: đạt")
    print(f"  cổng 2 nền tảng nào có mặt thì đủ ba rổ — {len(d.prods)} sản phẩm: đạt")
    print(f"  cổng 3 mã kéo lẻ có mặt: {len(d.mkts)} mã")
    print(f"  cổng 4 dòng `App` nằm giữa Android và iOS: {checked} ô × kỳ, đạt")
    print(f"  cổng 5 `DAU/MAU1` = `DAU1/MAU1`: {d.dm_checked} ô × kỳ, khớp trong 1e-9")
    print(f"  cổng 6 gói nhúng {size:,} byte / trần {SIZE_CAP:,}")
    if d.dropped:
        print("  ô bỏ qua: " + " · ".join(f"{k} ×{v}" for k, v in sorted(d.dropped.items())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
