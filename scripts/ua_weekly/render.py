#!/usr/bin/env python3
"""Dựng bản báo cáo tuần UA (một trang HTML) — CẤU TRÚC KHOÁ CỨNG.

File này là NƠI Ở của cấu trúc báo cáo. Báo cáo chạy hàng tuần nên cấu trúc phải giống
nhau tuần này qua tuần khác; nội dung thay đổi nằm ở Portfolio/Reports/UA/weekly/<tuần>/week-notes.json.

CẤU TRÚC ĐÃ CHỐT (sửa phải có lý do, và phải sửa cả .claude/skills/_shared/
ua-weekly-report-structure.md + chạy lại run.py --check):

  Thanh chọn      : 2 tab (ASO / Paid Ads) + 3 ô chọn (Sản phẩm / Store / Thị trường).
                    MỘT LẦN XEM = 1 sản phẩm x 1 store x 1 thị trường. Không trộn lát.
  Header          : Yêu cầu bởi · Phân tích bởi · Ngày báo cáo · Phạm vi · Nguồn dữ liệu
                    (mỗi nguồn phải ghi mốc "số có đến ngày X").
  Mục 1           : Executive Summary — sinh TỪ SỐ, không viết tay.
  Mục 2           : Trend 8 tuần — hộp tick chọn thứ muốn xem; tuần có thao tác gắn ▼,
                    hover ra danh sách thao tác + quan sát của đúng tuần đó.
  Mục 3           : Bảng số — HAI bảng (so liền kỳ, so cùng kỳ năm trước), mỗi bảng có
                    nhận xét riêng; rồi "Thao tác đã triển khai" (bắt buộc có cột
                    "Nguồn bản ghi"), rồi khối quan sát tách riêng, rồi giả thuyết.

BA LUẬT KHÔNG ĐƯỢC PHÁ:
  1. Chỉ thứ có BẢN GHI cài đặt được vào bảng "Thao tác đã triển khai". Thứ suy từ chỉ số
     đi xuống khối "Quan sát từ chi tiêu" / "Sự kiện ngoài", nhãn nói rõ là quan sát.
  2. Tab Paid: mỗi kênh giữ đơn vị tiền gốc, không cộng gộp, không so kênh với kênh.
  3. Mọi bảng số phải có CẢ so liền kỳ và so cùng kỳ năm trước.

Chạy:
    python scripts/ua_weekly/render.py --week 2026-W28
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

from common import REPORT_DIR, markets, product_codes, utf8_stdout
import manifest
import product as product_lib
from notes import load as load_notes
from period import Period

import metric_labels
import registry

utf8_stdout()

# ── NGUỒN CẤU TRÚC DUY NHẤT ───────────────────────────────────────────────────
# Trang HTML dưới đây được SINH RA từ bảng này, và `run.py` cũng NHẬP bảng này để
# dựng danh sách điểm neo của cổng kiểm. Trước đây cấu trúc được khai ở ba nơi rời
# nhau (khuôn HTML tĩnh · hai hằng số này · `ANCHORS` gõ tay trong run.py) và hai
# trong ba chỗ không ai đọc — sửa một nơi quên hai nơi kia thì không có gì báo.
#
# Mỗi mục: n = số thứ tự in trên trang · title = tiêu đề (điểm neo) · cap = chú
# thích in cạnh tiêu đề (cũng nằm trong điểm neo) · cap_id = chú thích do JS điền
# lúc chạy · body = phần thân · blocks = các khối con (tiêu đề khối cũng là điểm neo).
#
# THỨ TỰ TAB ở đây PHẢI trùng thứ tự ba khối view trong khuôn HTML (ov → aso → paid),
# vì `anchors()` kiểm cả thứ tự xuất hiện trong file.
SECTIONS = {
    "ov": [
        {"n": 1, "title": "Executive Summary",
         "cap": "toàn bộ hoạt động UA — tự nhiên và trả phí",
         "body": '<div id="ovSum"></div>'},
        {"n": 2, "title": "Trend 8 tuần",
         "cap": "User tổng tách hai nửa · ▼ tuần có thao tác (cả gian hàng và quảng cáo)",
         "body": '<div class="chart" id="ovChart"></div>\n    <p class="sub" id="ovChartNote"></p>'},
        {"n": 3, "title": "Bảng số", "cap_id": "ovCap",
         "body": '<div id="ovTbl"></div>',
         "blocks": [("Cộng hưởng hay lấn nhau", '<div class="hyp" id="ovCross"></div>'),
                    ("Thao tác đã triển khai", '<div id="ovActs"></div>'),
                    ("Quan sát", '<div id="ovObs"></div>')]},
    ],
    "aso": [
        # Cap KHÔNG được nói "organic" trống trơn: App Store cấp số đã loại quảng cáo
        # Apple (organic thật), còn Google Play chỉ cấp lượt tải MỌI NGUỒN theo thị
        # trường — kỳ 01–07/08/2026 có 74/96 lát ở dạng đó, và riêng Mazii·Android nhóm
        # “Quảng cáo & giới thiệu” chiếm 58,9% lượt tải. Gọi cả tab là organic là sai
        # nhãn ở đúng chỗ người đọc dùng để biết mình đang xem gì.
        {"n": 1, "title": "Executive Summary",
         "cap": "lượt tải từ cửa hàng — App Store là organic, Google Play là mọi nguồn (gồm quảng cáo)",
         "body": '<div id="sum"></div>'},
        {"n": 2, "title": "Trend 8 tuần",
         "cap": "chọn nguồn và chỉ số muốn xem · ▼ tuần có thao tác",
         "body": '<div class="chart" id="chart"></div>\n    <p class="sub" id="chartNote"></p>'},
        # Khối quan sát là MỘT KHỐI RIÊNG, ngang hàng với bảng thao tác. Bản cũ nhét nó
        # vào bên trong khối thao tác nên "tách riêng" chỉ đúng bằng mắt, không đúng
        # trong cấu trúc — và khối biến mất hẳn ở tuần không có quan sát nào, tức tuần
        # này có mục mà tuần khác không có.
        {"n": 3, "title": "Bảng số", "cap_id": "tblCap",
         "body": '<div id="tbl"></div>',
         "blocks": [("Thao tác đã triển khai", '<div id="acts"></div>'),
                    ("Sự kiện ngoài", '<div id="asoObs"></div>'),
                    ("Giả thuyết &amp; cách kiểm định", '<div class="hyp" id="hypo"></div>')]},
    ],
    "paid": [
        {"n": 1, "title": "Executive Summary", "cap": "quảng cáo trả phí",
         "body": '<div id="pSum"></div>'},
        {"n": 2, "title": "Trend 8 tuần",
         "cap": "chọn kênh muốn xem · ▼ tuần có thao tác",
         "body": '<div class="chart" id="pChart"></div>\n    <p class="sub" id="pChartNote"></p>'},
        {"n": 3, "title": "Bảng số theo kênh", "cap_id": "pCap",
         "body": '<div id="pTbl"></div>',
         "blocks": [("Thao tác đã triển khai", '<div id="pActs"></div>'),
                    ("Quan sát từ chi tiêu", '<div id="paidObs"></div>'),
                    ("Hụt / được ở đâu", '<div class="hyp" id="pHypo"></div>')]},
    ],
}
TABS = ("ov", "aso", "paid")
BLOCKS = {tab: [t for s in secs for t, _ in s.get("blocks", [])]
          for tab, secs in SECTIONS.items()}


def anchors() -> list:
    """Điểm neo cấu trúc, theo đúng thứ tự phải xuất hiện trong bản HTML.

    `run.py` nhập hàm này thay vì gõ lại danh sách — đổi cấu trúc ở `SECTIONS` là cổng
    kiểm tự đổi theo, không còn cửa cho hai bản chép tay lệch nhau.
    """
    out = []
    for tab in TABS:
        for s in SECTIONS[tab]:
            out.append(f'<h2>{s["title"]}</h2>' + (f'<em>{s["cap"]}</em>' if s.get("cap") else ""))
            for t, _ in s.get("blocks", []):
                out.append(f"<h3>{t}</h3>")
    return out


def view_html(tab: str) -> str:
    """Sinh khung mục của một tab từ `SECTIONS` — khuôn trang không còn viết tay."""
    parts = []
    for s in SECTIONS[tab]:
        if s.get("cap"):
            cap = f'<em>{s["cap"]}</em>'
        elif s.get("cap_id"):
            cap = f'<em id="{s["cap_id"]}"></em>'
        else:
            cap = ""
        blk = "".join(f'\n    <div class="blk"><h3>{t}</h3>{b}</div>'
                      for t, b in s.get("blocks", []))
        parts.append(f'  <section>\n'
                     f'    <div class="h"><span class="n">{s["n"]}</span>'
                     f'<h2>{s["title"]}</h2>{cap}</div>\n'
                     f'    {s["body"]}{blk}\n'
                     f'  </section>')
    return "\n\n".join(parts)


def market_names() -> dict:
    out = {}
    for m in registry.markets(include_buckets=True, include_inactive=True):
        out[m["code"]] = m.get("name_vi") or m["code"]
    out.setdefault("Other", "Thị trường khác")
    out.setdefault("ZZ", "Không xác định")
    return out


def market_order(pool=None) -> list:
    """Thứ tự thị trường CỐ ĐỊNH theo khai báo registry, cộng hai nhóm gộp ở cuối.

    Trước đây ô chọn thị trường sắp theo lượt tải giảm dần, nên tuần nào thứ tự cũng
    khác — người đọc hàng tuần mất mốc quen mắt. Thứ tự phải là hằng số của sản phẩm,
    không phải hàm của dữ liệu tuần.

    Danh sách thị trường có dòng riêng do dữ liệu của kỳ quyết (xem `common.resolve_market_pool`),
    nên thứ tự lấy từ chính danh sách đã giải: core trước (đúng thứ tự sổ khai), rồi các thị
    trường mới theo bảng chữ cái, rồi hai rổ gộp. Không đọc được danh sách thì lùi về sổ khai —
    lúc đó thị trường mới sẽ xếp sau `ZZ`, nên chỗ này phải đọc được mới đúng.
    """
    core = list(markets())
    named = list(pool or [])
    rest = sorted(c for c in named if c not in core)
    return core + rest + ["Other", "ZZ"]


_BM_FILE_RE = re.compile(r"^(?P<code>[A-Za-z0-9]+)_busMetrics_(?P<market>[A-Za-z]+)_(?P<plat>iOS|Adr)"
                          r"_Q\d_(?P<year>\d{4})\.csv$")


def market_revenue_by_product(P: Period) -> dict:
    """Doanh thu `Re` gộp Android+iOS theo (sản phẩm, thị trường) — CHỈ dùng để XẾP
    HẠNG 5 nút thị trường lớn nhất ở ô chọn, không phải một chỉ số hiển thị/phân tích.

    Cộng đúng các NGÀY THẬT nằm trong cửa sổ `P.cur` (đọc thẳng file quý trên đĩa,
    không qua `extract_bm_period`/`build_bus.py`) — nên KHÔNG vướng cổng "tháng cụt"
    của tầng Business: cổng đó canh việc TRÌNH BÀY một tháng chưa đủ ngày như tháng
    đủ; đây chỉ cộng vài ngày thật của đúng 1 tuần để xếp thứ tự nút bấm, không trình
    bày thành một con số doanh thu kỳ nào cả.
    """
    out: dict[str, dict[str, float]] = {}
    start, end = P.cur[0].isoformat(), P.cur[1].isoformat()
    for code in product_codes():
        bm_dir = product_lib.raw_dir("Business Metrics", code=code)
        if not bm_dir.exists():
            continue
        per_market: dict[str, float] = {}
        for csv_path in bm_dir.glob("*/*.csv"):
            m = _BM_FILE_RE.match(csv_path.name)
            if not m or m.group("code") != code:
                continue
            mkt = m.group("market")
            try:
                with csv_path.open(encoding="utf-8-sig", newline="") as f:
                    for row in csv.DictReader(f):
                        d = (row.get("Date") or "")[:10]
                        if not (start <= d <= end):
                            continue
                        re_v = row.get("Re")
                        if re_v not in (None, ""):
                            per_market[mkt] = per_market.get(mkt, 0.0) + float(re_v)
            except (OSError, ValueError):
                continue
        if per_market:
            out[code] = per_market
    return out


def default_slice(aso: dict, paid: dict, ov: dict | None = None) -> dict:
    """Lát mở đầu TẤT ĐỊNH: quét theo thứ tự khai báo (sản phẩm → store → thị trường)
    và lấy lát ĐẦU TIÊN có số theo thứ tự đó.

    Bản cũ quét theo thứ tự các khoá tình cờ nằm trong dữ liệu của tuần, nên tuần này
    mở ra thấy một thị trường, tuần sau thấy thị trường khác — báo cáo đọc hàng tuần
    thì đó là mất mốc so sánh, dù cấu trúc không đổi.
    """
    order_p = product_codes()
    order_c = market_order(((aso or {}).get("_markets") or {}).get("named"))
    combined = dict(paid or {})
    combined.update(aso.get("slices") or {})
    combined.update(ov or {})   # tab mở đầu là Overview nên trạng thái của nó thắng
    for p in order_p:
        for s in ("iOS", "Android"):
            for c in order_c:
                if (combined.get(f"{p}|{s}|{c}") or {}).get("state") == "ok":
                    return {"p": p, "s": s, "c": c}
    return {"p": order_p[0] if order_p else "?", "s": "iOS",
            "c": order_c[0] if order_c else "?"}


def assemble(week_dir: Path, nt: dict, P: Period) -> dict:
    DATA = json.loads((week_dir / "aso_slices.json").read_text(encoding="utf-8"))
    # Sổ nguồn của lát KHÔNG đi vào trang. Hai lý do, cả hai đều cứng:
    #   · nó mang GIỜ DỰNG, mà bản HTML phải giống nhau từng byte khi dữ liệu không đổi
    #     (xem đầu manifest.py) — đó là cách duy nhất để biết một thay đổi trên trang là
    #     do dữ liệu chứ không do máy;
    #   · nó là danh sách 500+ đường dẫn file, tức ~80 KB thêm vào trang cho thứ không ai
    #     đọc trên giao diện. Người đọc cần "số có đến ngày X", thứ đã có ở phần Nguồn dữ
    #     liệu; ai cần đường dẫn thì đọc chính file lát.
    DATA.pop("_provenance", None)
    paid = json.loads((week_dir / "paid_slices.json").read_text(encoding="utf-8"))
    DATA["paid"] = paid["slices"]
    DATA["fx"] = paid.get("_fx") or {}
    DATA["fxWeeks"] = paid.get("_fx_weeks") or {}
    DATA["paidGaps"] = paid.get("_gaps") or []
    DATA["excluded"] = paid.get("_excluded") or []
    pops = json.loads((week_dir / "paid_ops.json").read_text(encoding="utf-8"))
    DATA["paidOps"] = pops["ops"]
    DATA["paidObs"] = pops["obs"]
    DATA["paidShort"] = json.loads((week_dir / "paid_short.json").read_text(encoding="utf-8"))
    aops = json.loads((week_dir / "aso_ops.json").read_text(encoding="utf-8"))
    DATA["asoOps"] = aops["ops"]
    DATA["asoObs"] = aops["obs"]
    ov = json.loads((week_dir / "ov_slices.json").read_text(encoding="utf-8"))
    DATA["ov"] = ov["slices"]
    DATA["ovTh"] = ov.get("_th") or {}
    DATA["unpairedSpend"] = ov.get("_unpaired_spend") or {}
    DATA["seasonal"] = nt.get("seasonal") or {}

    # Mốc "số có đến ngày X" LẤY TỪ DỮ LIỆU, không phải từ chữ người gõ. Dòng người
    # viết trong week-notes vẫn được in (ghi chú thêm về cách đọc nguồn) nhưng không
    # còn là chỗ duy nhất mang mốc ngày — trước đây gõ trống hoặc gõ sai thì không ai
    # chặn, mà hợp đồng cấu trúc lại bắt buộc mỗi dòng phải có mốc.
    book = manifest.load(week_dir)
    auto = manifest.source_lines(book)
    human = nt.get("sources") or {}
    DATA["meta"]["sources"] = auto["aso"] + list(human.get("aso") or [])
    DATA["meta"]["sources_paid"] = auto["paid"] + list(human.get("paid") or [])
    # Tab Overview ghép hai nửa nên nguồn của nó là HỢP của cả hai, cộng nguồn riêng
    # của chính nó (bảng lượt cài theo thị trường).
    ov_auto = auto["aso"] + auto["paid"] + auto["ov"]
    ov_human = (list(human.get("aso") or []) + list(human.get("paid") or [])
                + list(human.get("overview") or []))
    DATA["ovSources"] = ov_auto + ov_human
    DATA["meta"]["sources_auto"] = {"aso": len(auto["aso"]), "paid": len(auto["paid"]),
                                    "ov": len(ov_auto)}
    DATA["meta"]["restated"] = book.get("restated") or []

    # Chú nghĩa nhãn chỉ số lấy TỪ SỔ KHAI (config/portfolio_metrics.json qua
    # scripts/metric_labels.py) — trang không tự viết lại định nghĩa, nên nhãn và nghĩa
    # không thể lệch nhau giữa hai báo cáo.
    DATA["meta"]["metric_gloss"] = metric_labels.gloss_line()
    DATA["meta"]["market_names"] = market_names()
    # Danh sách thị trường của kỳ nằm trong chính ba file lát (bộ dựng ghi ra), không giải
    # lại ở đây. Ba bản phải giống nhau — nếu lệch thì báo ngay, vì lệch trục thị trường là
    # thứ không ai thấy bằng mắt.
    pools = {n: ((b.get("_markets") or {}).get("named") or None)
             for n, b in (("aso", DATA), ("paid", paid), ("ov", ov))}
    got = {n: tuple(v) for n, v in pools.items() if v}
    if len(set(got.values())) > 1:
        raise SystemExit("[thị trường] ba file lát khai ba danh sách khác nhau: "
                         + " · ".join(f"{n}={list(v)}" for n, v in got.items())
                         + " — dựng lại kỳ này bằng scripts/ua_weekly/run.py")
    pool = list(next(iter(got.values()))) if got else None
    DATA["meta"]["market_order"] = market_order(pool)
    DATA["meta"]["market_revenue"] = market_revenue_by_product(P)
    DATA["meta"]["markets_meta"] = (DATA.get("_markets") or ov.get("_markets") or {})
    DATA["meta"]["product_order"] = product_codes()
    # Số ngày THẬT của từng cột trong chuỗi 8 tuần. Kỳ báo cáo không nhất thiết kết thúc
    # vào Chủ nhật, nên cột cuối có thể là tuần cụt; so cột cụt với cột đủ là tự tạo ra
    # một "mức giảm" bằng đúng tỷ lệ ngày thiếu. Ba file lát phải khai giống nhau — lệch
    # nghĩa là ba tab đang vẽ ba trục thời gian khác nhau.
    td = {n: (b.get("_trend_days") or None) for n, b in (("aso", DATA), ("paid", paid), ("ov", ov))}
    got_td = {n: tuple(sorted(v.items())) for n, v in td.items() if v}
    if len(set(got_td.values())) > 1:
        raise SystemExit("[chuỗi tuần] ba file lát khai số ngày mỗi tuần khác nhau: "
                         + " · ".join(f"{n}={dict(v)}" for n, v in got_td.items())
                         + " — dựng lại kỳ này bằng scripts/ua_weekly/run.py")
    DATA["meta"]["trend_days"] = dict(next(iter(got_td.values()))) if got_td else {}
    DATA["meta"]["default"] = default_slice(DATA, DATA["paid"], DATA["ov"])
    return DATA


HTML = r"""<title>Báo cáo tuần UA</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#FBF9F4; --bg-2:#FFFFFF; --bg-3:#F4F1E9;
  --ink:#181611; --ink-2:#4E4A3B; --ink-3:#6F6A5B;
  --line:#E4DFD1; --line-2:#D2CBB8;
  --seal:#8A6B10; --on-seal:#FFFAF0; --seal-soft:rgba(138,107,16,.10);
  --up:#2F6B54; --down:#9E4033; --flat:#6F6A5B;
  --bg-blur:rgba(251,249,244,.94);
  color-scheme:light dark;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --bg:#0D0C0A; --bg-2:#141310; --bg-3:#1A1815;
  --ink:#EFEBE1; --ink-2:#A8A294; --ink-3:#7B7566;
  --line:#2A2721; --line-2:#39352C;
  --seal:#C9A227; --on-seal:#141208; --seal-soft:rgba(201,162,39,.12);
  --up:#6FB79A; --down:#C96A5B; --flat:#7B7566;
  --bg-blur:rgba(13,12,10,.94);
}}
:root[data-theme="dark"]{
  --bg:#0D0C0A; --bg-2:#141310; --bg-3:#1A1815;
  --ink:#EFEBE1; --ink-2:#A8A294; --ink-3:#7B7566;
  --line:#2A2721; --line-2:#39352C;
  --seal:#C9A227; --on-seal:#141208; --seal-soft:rgba(201,162,39,.12);
  --up:#6FB79A; --down:#C96A5B; --flat:#7B7566;
  --bg-blur:rgba(13,12,10,.94);
}
*{box-sizing:border-box}
:focus-visible{outline:2px solid var(--seal);outline-offset:2px}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  font-size:14.5px;line-height:1.52;-webkit-font-smoothing:antialiased;
  font-variant-numeric:tabular-nums;font-feature-settings:"tnum" 1}
h1,h2{font-family:Newsreader,Georgia,serif;font-weight:400;margin:0;letter-spacing:-.01em;text-wrap:balance}
.wrap{max-width:1060px;margin:0 auto;padding:0 clamp(16px,4vw,42px)}

/* đầu báo cáo */
header{padding:clamp(20px,3.4vw,32px) 0 18px}
h1{font-size:clamp(23px,3.2vw,33px)}
h1 span{color:var(--seal)}
.hd{margin-top:14px;display:grid;gap:1px;background:var(--line);border:1px solid var(--line);
  grid-template-columns:1fr}
.hd>div{background:var(--bg-2);padding:12px 14px}
.hd dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:12.5px}
.hd dt{color:var(--ink-3)}
.hd dd{margin:0;color:var(--ink)}
.hd h3{margin:0 0 6px;font:500 11px "IBM Plex Sans",sans-serif;letter-spacing:.13em;
  text-transform:uppercase;color:var(--ink-3)}
.hd ul{margin:0;padding-left:15px;font-size:12px;color:var(--ink-2)}
.hd li{margin-bottom:2px}

/* thanh chọn lát */
.bar{position:sticky;top:0;z-index:30;background:var(--bg-blur);backdrop-filter:blur(10px);
  border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.bar-in{display:flex;flex-wrap:wrap;gap:9px 18px;align-items:center;padding:9px 0}
.fld{display:flex;align-items:center;gap:7px}
.fld label{font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3)}
select{font:inherit;font-size:13px;color:var(--ink);background:var(--bg-2);
  border:1px solid var(--line-2);border-radius:3px;padding:4px 7px;max-width:210px}
.slice{margin-left:auto;font-size:12px;color:var(--ink-3)}

/* tab cấp trang — nằm trên hàng bộ lọc, có gạch chân chỉ tab đang mở */
.tabs{display:flex;gap:0;border-bottom:1px solid var(--line)}
.bar{border-top:0}
.tabs button{font:inherit;font-size:14.5px;color:var(--ink-3);background:none;border:0;
  border-bottom:2px solid transparent;padding:11px 20px 9px;cursor:pointer;letter-spacing:.01em}
.tabs button:hover{color:var(--ink)}
.tabs button[aria-pressed="true"]{color:var(--seal);border-bottom-color:var(--seal);font-weight:600}
.bar-in{padding-top:8px}
.slice b{color:var(--seal);font-weight:500}

/* ô chọn có tìm kiếm (Sản phẩm) + nút mở danh sách còn lại (Thị trường "Khác") */
.pickbtn{font:inherit;font-size:13px;color:var(--ink);background:var(--bg-2);
  border:1px solid var(--line-2);border-radius:3px;padding:5px 10px;cursor:pointer;
  display:inline-flex;align-items:center;gap:7px;min-width:140px;justify-content:space-between}
.pickbtn:after{content:'▾';font-size:9px;color:var(--ink-3)}
.panel{background:var(--bg-2);border:1px solid var(--line-2);border-radius:4px;
  min-width:220px;max-width:300px;max-height:300px;display:flex;flex-direction:column;
  box-shadow:0 10px 28px rgba(0,0,0,.35);overflow:hidden}
.panel input{font:inherit;font-size:13px;padding:8px 10px;border:0;
  border-bottom:1px solid var(--line);background:transparent;color:var(--ink);outline:none;flex:none}
.panel ul{list-style:none;margin:0;padding:4px 0;overflow:auto}
.panel li{padding:6px 10px;font-size:13px;cursor:pointer;color:var(--ink-2)}
.panel li:hover{background:var(--line-2)}
.panel li[aria-current="true"]{color:var(--seal);font-weight:600}
.panel li.empty{cursor:default;color:var(--ink-3)}

/* nền tảng: segment 2-3 nút, dùng chung .tabs nhưng cỡ nhỏ hơn */
.seg2{display:flex;border:1px solid var(--line-2);border-radius:3px;overflow:hidden}
.seg2 button{font:inherit;font-size:12.5px;color:var(--ink-2);background:var(--bg-2);
  border:0;padding:5px 11px;cursor:pointer}
.seg2 button+button{border-left:1px solid var(--line-2)}
.seg2 button:hover{color:var(--ink)}
.seg2 button[aria-pressed="true"]{color:var(--on-seal);background:var(--seal);font-weight:600}
.seg2 button[disabled]{opacity:.35;cursor:not-allowed;pointer-events:none}

/* thị trường: 5 nút lớn nhất của sản phẩm + Tổng + Khác… */
.mkrow{display:flex;flex-wrap:wrap;gap:7px;align-items:center;padding:0 0 11px}
.mkbtn{font:inherit;font-size:12.5px;color:var(--ink-2);background:var(--bg-2);
  border:1px solid var(--line-2);border-radius:3px;padding:5px 11px;cursor:pointer}
.mkbtn:hover{color:var(--ink)}
.mkbtn[aria-pressed="true"]{color:var(--seal);border-color:var(--seal);font-weight:600}
.mkbtn.tong{font-style:italic}

section{padding:clamp(20px,3vw,30px) 0;border-bottom:1px solid var(--line)}
section:last-child{border-bottom:0}
.h{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 12px;margin-bottom:12px}
.h .n{font-family:Newsreader,serif;font-size:11.5px;color:var(--seal);border:1px solid var(--line-2);
  padding:2px 7px}
.h h2{font-size:clamp(16px,2vw,20px)}
.h em{font-size:12px;color:var(--ink-3);font-style:normal}
.hide{display:none!important}

/* tóm tắt */
.sum{border:1px solid var(--line);background:var(--bg-2);padding:16px 18px;display:grid;gap:9px}
.sum p{margin:0;font-size:15px}
.sum p b{font-weight:600}
.sum .vd{display:inline-block;font-size:10.5px;letter-spacing:.09em;text-transform:uppercase;
  border:1px solid currentColor;padding:1px 6px;margin-right:8px;vertical-align:2px}
.vd.ok{color:var(--up)} .vd.warn{color:var(--seal)} .vd.bad{color:var(--down)}
.sum .cav{font-size:12.5px;color:var(--ink-3);border-top:1px solid var(--line);padding-top:9px}

/* card chi tiêu từng network */
.pcards{display:grid;gap:1px;background:var(--line);border:1px solid var(--line)}
@media(min-width:700px){.pcards{grid-template-columns:repeat(2,1fr)}}
@media(min-width:1000px){.pcards{grid-template-columns:repeat(3,1fr)}}
.pcard{background:var(--bg-2);padding:13px 15px}
.pcard .ch{display:flex;align-items:baseline;gap:7px;flex-wrap:wrap;margin-bottom:9px}
.pcard .ch b{font:600 13.5px "IBM Plex Sans",sans-serif}
.pcard .sp{font-family:Newsreader,serif;font-size:25px;line-height:1.05}
.pcard .sp em{font-style:normal;font-size:13px;color:var(--ink-3);margin-left:4px}
.pcard .kv{display:grid;grid-template-columns:1fr 1fr;gap:8px 12px;margin-top:11px;
  padding-top:10px;border-top:1px solid var(--line)}
.pcard .kv div{font-size:12px;color:var(--ink-3)}
.pcard .kv b{display:block;font:500 14px "IBM Plex Sans",sans-serif;color:var(--ink)}
.pcard .vd2{margin-top:10px;font-size:12.5px;color:var(--ink-2)}

/* chart tỷ trọng chi */
.mixbar{height:24px;display:flex;overflow:hidden;border:1px solid var(--line)}
.mixbar span{display:block;height:100%}
.mixleg{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;font-size:12px;color:var(--ink-2)}
.mixleg i{display:inline-block;width:9px;height:9px;margin-right:6px}
.mixgrp+.mixgrp{margin-top:14px;padding-top:14px;border-top:1px solid var(--line)}
.mixgrp h4{margin:0 0 8px;font:500 11px "IBM Plex Sans",sans-serif;letter-spacing:.1em;
  text-transform:uppercase;color:var(--ink-3)}
.chk{display:flex;flex-wrap:wrap;gap:4px 14px;margin-bottom:9px;font-size:12.5px}
.chk label{display:inline-flex;align-items:center;gap:6px;cursor:pointer;color:var(--ink-2)}
.chk input{accent-color:var(--seal);width:13px;height:13px;cursor:pointer}
.chk label.off{color:var(--ink-3);text-decoration:line-through}
.chk i{display:inline-block;width:9px;height:9px}
.tipwrap{position:relative}
.tip{position:absolute;pointer-events:none;z-index:5;background:var(--bg-3);
  border:1px solid var(--line-2);padding:8px 10px;font-size:12px;max-width:280px;
  box-shadow:0 4px 14px rgba(0,0,0,.18);display:none}
.tip b{display:block;color:var(--seal);font-weight:500;margin-bottom:4px;font-size:11px;
  letter-spacing:.08em;text-transform:uppercase}
.tip ul{margin:0;padding-left:14px;color:var(--ink-2)}
.tip li{margin-bottom:2px}
.tip .num{color:var(--ink)}

/* bảng */
.tw{overflow-x:auto;border:1px solid var(--line);background:var(--bg-2)}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{padding:7px 10px;text-align:right;white-space:nowrap;border-bottom:1px solid var(--line)}
th:first-child,td:first-child{text-align:left}
thead th{font:500 9.5px "IBM Plex Sans",sans-serif;letter-spacing:.09em;text-transform:uppercase;
  color:var(--ink-3);background:var(--bg-3)}
thead th.grp{border-left:1px solid var(--line-2);color:var(--seal)}
td.grp{border-left:1px solid var(--line-2)}
tbody tr:hover td{background:var(--bg-3)}
tr.tot td{font-weight:600;background:var(--bg-3);border-bottom:1px solid var(--line-2)}
thead tr:first-child th{text-align:center;color:var(--seal)}
thead tr:first-child th:first-child{text-align:left}
.anom{margin-top:10px;border:1px solid var(--line);border-left:2px solid var(--seal);
  background:var(--bg-2);padding:11px 13px}
.anom h4{margin:0 0 6px;font:500 11px "IBM Plex Sans",sans-serif;letter-spacing:.11em;
  text-transform:uppercase;color:var(--seal)}
tr.sep td{background:var(--bg-3);color:var(--ink-3);font-size:11.5px;text-align:left;
  border-top:1px solid var(--line-2);border-bottom:1px solid var(--line-2);white-space:normal}
.blk h3 .muted{font-size:11.5px}
.anom ul{margin:0;padding-left:16px;font-size:12.5px;color:var(--ink-2)}
.anom li{margin-bottom:4px}
.anom b{color:var(--ink);font-weight:500}
.d{font-weight:500}
.d.u{color:var(--up)} .d.dn{color:var(--down)} .d.f{color:var(--flat)}
.muted{color:var(--ink-3)}
.sub{font-size:12px;color:var(--ink-3);margin:8px 0 0}

/* action + giả thuyết */
.blk{margin-top:18px}
.blk h3{margin:0 0 9px;font:500 12px "IBM Plex Sans",sans-serif;letter-spacing:.11em;
  text-transform:uppercase;color:var(--ink-3)}
.hyp{display:grid;gap:1px;background:var(--line);border:1px solid var(--line)}
.hyp>div{background:var(--bg-2);padding:12px 14px}
.hyp .top{display:flex;flex-wrap:wrap;gap:8px;align-items:baseline;margin-bottom:5px}
.hyp .cf{font-size:10.5px;border:1px solid var(--line-2);padding:1px 6px;color:var(--seal);white-space:nowrap}
.hyp .cl{font-weight:500;font-size:14px}
.fct{display:grid;grid-template-columns:auto 1fr;gap:3px 12px;margin:9px 0 0;font-size:12.5px}
.fct dt{color:var(--ink-2)}
.fct dd{margin:0;color:var(--ink-3)}
.fct b{color:var(--ink);font-weight:500}
.drv-list{margin:9px 0 0;padding-left:16px;font-size:12.5px;color:var(--ink-2)}
.drv-list li{margin-bottom:3px}
.drv-list b{color:var(--ink);font-weight:500}
.hyp p{margin:3px 0 0;font-size:13px;color:var(--ink-2)}
.hyp p b{color:var(--ink);font-weight:500}
.note{border:1px dashed var(--line-2);padding:11px;font-size:13px;color:var(--ink-2)}
.note b{color:var(--seal);font-weight:500}

.chart{border:1px solid var(--line);background:var(--bg-2);padding:14px}
.lg{font-size:11.5px;color:var(--ink-3);margin-bottom:7px}
.lg i{display:inline-block;width:15px;height:2px;vertical-align:middle;margin-right:5px}
footer{padding:22px 0 46px;color:var(--ink-3);font-size:11.5px}
</style>

<div class="bar">
  <div class="wrap tabs" id="segTab"></div>
  <div class="wrap bar-in">
  <div class="fld"><label>Sản phẩm</label><div id="pkP"></div></div>
  <div class="fld"><label>Nền tảng</label><div class="seg2" id="pkS"></div></div>
  <div class="slice" id="sliceTag"></div>
  </div>
  <div class="wrap mkrow" id="mkRow"></div>
</div>

<header class="wrap">
  <h1><span id="hSubject">ASO</span> Weekly Report <span id="hRange"></span></h1>
  <div class="hd">
    <div><dl>
      <dt>Yêu cầu bởi</dt><dd id="hReq"></dd>
      <dt>Phân tích bởi</dt><dd id="hAn"></dd>
      <dt>Ngày báo cáo</dt><dd id="hDate"></dd>
    </dl></div>
  </div>
</header>

<main class="wrap">
<div id="view-ov">
__VIEW_OV__
</div>

<div id="view-aso" class="hide">
__VIEW_ASO__
</div>

<div id="view-paid" class="hide">
__VIEW_PAID__
</div>
</main>

<footer class="wrap" id="foot"></footer>

<script>
const D=__DATA__, M=D.meta, SL=D.slices;
const VN=new Intl.NumberFormat('vi-VN');
const n0=v=>v==null?'—':VN.format(Math.round(v));
const sg=v=>v==null?'—':(v>0?'+':'')+VN.format(Math.round(v));
const p1=v=>{
  if(v==null) return '—';
  if(Math.abs(v)>=300) return '×'+((100+v)/100).toFixed(1).replace('.',',');
  return (v>0?'+':'')+v.toFixed(1).replace('.',',')+'%';};
const pp=v=>v==null?'—':(v>0?'+':'')+v.toFixed(1).replace('.',',')+'pp';
// a==null nghĩa là kỳ này KHÔNG ĐO ĐƯỢC — phải trả null. Không chặn thì (null-b)/b
// ra đúng -100%, và một ô không đo được hiện thành "giảm hết", sai nghiêm trọng.
const dl=(a,b)=>(a==null||!b)?null:(a-b)/b*100;
const cl=v=>v==null?'f':(v>0.5?'u':(v<-0.5?'dn':'f'));
const STORE={iOS:'App Store',Android:'Google Play'};
const CT=M.market_names||{};
const SV={StoreSearch:'Search',Browse:'Browse',AppReferrer:'App Referral',WebReferrer:'Web Referral',
  Search:'Search',Explore:'Explore',AdsReferrals:'Quảng cáo & giới thiệu',OtherSrc:'Nguồn khác'};
const ctry=c=>CT[c]||c;
const S={...(M.default||{p:'?',s:'iOS',c:'?'}),tab:'ov',hide:{},   // hide: kênh paid bị bỏ tick
  hideS:{}, met:{inst:true,cr:true,ppv:false}};       // hideS: nguồn ASO bỏ tick · met: chỉ số hiện trên chart
const A_OPS=D.asoOps||{}, A_OBS=D.asoObs||{}, SEA=D.seasonal||{};
/* thao tác ASO khai theo product|platform|market, * = mọi. S.c/S.s='TONG' thì
   gộp ops của MỌI market/platform thật đang được Tổng hoá, cộng thêm wildcard '*'. */
function asoLook(map){
  const out=[];
  const stores=storesFor(S.s), markets=marketsFor(S.p,S.s,S.c);
  [S.p,'*'].forEach(a=>[...stores,'*'].forEach(b=>[...markets,'*'].forEach(c=>{
    (map[`${a}|${b}|${c}`]||[]).forEach(x=>{if(!out.includes(x))out.push(x);});
  })));
  return out;
}
const PAID=D.paid||{}, FX=D.fx||{cur:1,pop:1,yoy:1};
const P_OPS=D.paidOps||{}, P_OBS=D.paidObs||{}, P_GAPS=D.paidGaps||[];
const P_ACT=P_OPS;
const P_SHORT=D.paidShort||{}, FXW=D.fxWeeks||{};
/* Chi CHƯA CÓ MẪU SỐ TỰ NHIÊN — một dòng cố định ở đầu tab Paid, không phụ thuộc lát
   đang chọn. Từng lát vẫn in "Chưa đo được User tổng cho lát này", nhưng câu đó đọc như
   độ trễ của tuần này; chỉ con số GỘP mới cho thấy đây là lỗ hổng cấu trúc và cho biết
   nó lớn cỡ nào so với tiền đang duyệt. */
const UNPAID=D.unpairedSpend||null;
function unpaidLine(){
  if(!UNPAID||!UNPAID.spend||!UNPAID.pct) return '';
  const top=(UNPAID.top||[]).slice(0,3)
    .map(t=>`${t.slice.split('|').join(' · ')} ${fmt(t.spend)}`).join(' · ');
  return `<div class="note" style="margin-bottom:12px"><b>${UNPAID.pct.toString().replace('.',',')}% chi của kỳ này (${fmt(UNPAID.spend)} VND, ${UNPAID.n} lát) chưa có mẫu số tự nhiên.</b> Cửa hàng chưa phát hành số cho những lát đó nên chúng không có Paid Share, không có chi phí mỗi user và không vào khối cộng hưởng / lấn nhau — tiền đã chi nhưng chưa trả lời được là mua thêm user hay mua lại user vốn tự đến. Lớn nhất: ${top}.</div>`;
}
/* Lát Tổng: trả về giải thích của THỊ TRƯỜNG/NỀN TẢNG ĐẦU TIÊN có dữ liệu — câu
   "vì sao hụt/được ở đâu" vốn đặc thù một lát, không cộng được qua nhiều lát. */
const shortOf=ch=>{
  for(const m of marketsFor(S.p,S.s,S.c)) for(const st of storesFor(S.s)){
    const v=P_SHORT[`${S.p}|${m}|${st}|${ch}`]; if(v) return v;
  }
  return null;
};
/* tra theo lát: khoá mang MÃ SẢN PHẨM (một tài khoản quảng cáo chạy cho nhiều app),
   ưu tiên khớp chính xác rồi tới ký hiệu * (mọi thị trường / mọi store). S.c/S.s='TONG'
   thì gộp ops của mọi market/platform thật đang được Tổng hoá. */
function lookup(map, ch){
  const out=[];
  const markets=marketsFor(S.p,S.s,S.c), stores=storesFor(S.s);
  const combos=new Set();
  markets.forEach(m=>{ stores.forEach(st=>combos.add(m+'|'+st)); combos.add(m+'|*'); });
  stores.forEach(st=>combos.add('*|'+st));
  combos.add('*|*');
  [S.p,'*'].forEach(pd=>combos.forEach(mp=>{
    const [m,pl]=mp.split('|');
    (map[`${pd}|${m}|${pl}|${ch}`]||[]).forEach(x=>{ if(!out.includes(x)) out.push(x); });
  }));
  return out;
}
/* ── Cách gọi tên phép so CÙNG KỲ ─────────────────────────────────────────
   Hai chỗ trước đây viết cứng "cùng tuần ISO năm trước" và "đã khử mùa vụ".
   Cả hai đều có thể SAI cùng lúc:
   · Chế độ khoảng ngày (kỳ 01–07/08/2026) lùi đúng một năm DƯƠNG LỊCH
     (period.py `_minus_year`), không phải cùng tuần ISO — 2025-W31 là 28/07–03/08.
   · "Đã khử mùa vụ" chỉ đúng khi sổ ghi chú của kỳ có MỐC mùa vụ verify được ngày.
     Kỳ này khai `none_reason` (không có mốc nào rơi vào kỳ) nên câu đó là một
     khẳng định về phương pháp KHÔNG hề được chạy — mà nó in ra 66/96 lát.
   Vì vậy chữ sinh từ `M.mode` + `SEA`, không viết cứng. */
const YOY_BASIS = (M.mode==='range')
  ? 'cùng ngày dương lịch năm trước'
  : 'cùng tuần ISO năm trước';
const SEA_OK = !!(SEA && SEA.label && SEA.date);
function yoyBasisNote(){
  return SEA_OK
    ? `Bảng này so ${YOY_BASIS}, và hai kỳ cùng nằm sau mốc mùa vụ ${SEA.label} (${SEA.date||'—'} và ${SEA.prev_year_date||'—'}) nên nhịp mùa đã được khử.`
    : `Bảng này so ${YOY_BASIS} và <b>KHÔNG khử mùa vụ</b>: kỳ này không có mốc mùa vụ nào verify được ngày${SEA&&SEA.none_reason?' — '+SEA.none_reason:''} Chênh lệch cùng kỳ vì vậy đọc thẳng, chưa loại nhịp mùa.`;
}
/* ── Chú thích chuỗi 8 tuần ────────────────────────────────────────────────
   Cột cuối có thể là TUẦN CỤT: kỳ báo cáo không bắt buộc kết thúc vào Chủ nhật
   (kỳ 01–07/08/2026 dừng thứ Sáu ⇒ cột cuối chỉ 5/7 ngày). So thẳng cột cụt với
   cột đủ là tự tạo ra một "mức giảm" bằng đúng tỷ lệ ngày thiếu — đo trên chính
   kỳ đó: trung vị cột-cuối/cột-liền-trước = 0,697 ≈ 5/7, và trang khi ấy đóng dấu
   "bất thường" cho 87/94 lát ASO, gần như toàn bộ là báo động giả.
   Vì vậy mọi phép so ở đây chạy trên NHỊP/NGÀY, và trung vị là trung vị ĐÚNG
   ĐỊNH NGHĨA (n chẵn thì lấy trung bình hai phần tử giữa — lấy phần tử thứ n/2+1
   như trước làm mốc cao hơn thật trung bình 3,3%, đẩy thêm lát qua ngưỡng ±20%). */
const TDAYS=M.trend_days||{};
const tDay=w=>TDAYS[w]||7;
function medianOf(a){
  const v=a.slice().sort((x,y)=>x-y), n=v.length;
  if(!n) return 0;
  return n%2 ? v[(n-1)/2] : (v[n/2-1]+v[n/2])/2;
}
function trendNote(T,tot,unit){
  const days=T.map(t=>tDay(t.w));
  const pd=tot.map((v,i)=>days[i]?v/days[i]:0);
  const last=pd[pd.length-1], med=medianOf(pd);
  const dev=med?(last-med)/med*100:0;
  const partial=days[days.length-1]<7;
  return `Tuần này ${p1(dev)} so với trung vị 8 tuần (${n0(med*7)} ${unit}/tuần, quy về nhịp ngày).`
    + (Math.abs(dev)>=20?` <b>Lệch trên 20% — coi là bất thường, đọc kèm mục 3.</b>`:' Nằm trong dao động thường.')
    + (partial?` <span class="muted">Cột tuần cuối chỉ có ${days[days.length-1]}/7 ngày nằm trong kỳ, đã quy về nhịp ngày trước khi so — cột vẽ theo số thật nên trông thấp hơn.</span>`:'');
}
/* chuẩn hoá theo NGÀY CÓ CHI — tuần thiếu ngày thì so tổng là sai */
const perDay=(cell,d)=>{
  if(!cell||!d) return null;
  const o={}; ['spend','install','impr','click'].forEach(k=>{
    o[k]= cell[k]==null?null:cell[k]/d; });
  return o;
};
// card + chart gộp về VND để so được tỷ trọng; bảng số bên dưới giữ đơn vị gốc
const toVND=(r,per)=>{const v=(r[per]||{}).spend; if(v==null) return null;
  return r.currency==='USD' ? v*(FX[per]||0) : v;};
const pKey=()=>`${S.p}|${S.s}|${S.c}`;
function diffDays(range){ if(!range) return 7;
  return Math.round((new Date(range[1])-new Date(range[0]))/86400000)+1; }
/* Số ngày danh nghĩa của mỗi kỳ — lát Tổng gộp nhiều thị trường/nền tảng nên
   KHÔNG được cộng `days` của từng lát con lại (7 ngày × 5 thị trường ≠ 35 ngày);
   mọi kênh gộp dùng chung số ngày của CHÍNH KỲ ĐANG XEM. */
const PERIOD_DAYS={cur:diffDays(M.cur), pop:diffDays(M.pop), yoy:diffDays(M.yoy)};
/* Lát Paid "Tổng" (thị trường và/hoặc nền tảng) — cộng RAW spend/install/impr/click
   theo từng kênh (ASA quy đổi USD→VND bằng tỷ giá kỳ, đã duyệt dùng cách này
   07/10/2026), rồi mọi hàm render phía dưới tự suy CPI/CPM/CTR từ số đã cộng —
   không cộng tỉ lệ đã tính sẵn của từng lát con. */
function aggPaidCell(p,s,c){
  const cells=[];
  storesFor(s).forEach(st=>marketsFor(p,st,c).forEach(m=>{
    const v=PAID[`${p}|${st}|${m}`];
    if(v&&v.state==='ok') cells.push(v);
  }));
  if(!cells.length) return {state:'nodata'};
  const PERS=['cur','pop','yoy'];
  const chMap={};
  cells.forEach(cell=>(cell.channels||[]).forEach(ch=>{
    const key=ch.channel;
    if(!chMap[key]) chMap[key]={channel:ch.channel, currency:'VND',
      days:PERIOD_DAYS, edays:PERIOD_DAYS,
      cur:{spend:null,install:null,impr:null,click:null},
      pop:{spend:null,install:null,impr:null,click:null},
      yoy:{spend:null,install:null,impr:null,click:null},
      note:ch.note||''};
    const dst=chMap[key];
    PERS.forEach(per=>{
      const src=ch[per]||{};
      const rate=ch.currency==='USD'?(FX[per]||0):1;
      ['spend','install','impr','click'].forEach(f=>{
        let v=src[f];
        if(v==null) return;
        if(f==='spend') v=v*rate;
        dst[per][f]=(dst[per][f]==null?0:dst[per][f])+v;
      });
    });
  }));
  return {state:'ok', channels:Object.values(chMap),
    unknown:[].concat(...cells.map(c=>c.unknown||[])),
    notes:[...new Set(cells.flatMap(c=>c.notes||[]))], trend:[]};
}
const pCur=()=>(S.c==='TONG'||S.s==='TONG') ? aggPaidCell(S.p,S.s,S.c) : (PAID[pKey()]||{state:'nodata'});
const money=(v,cur)=>v==null?'—':n0(v)+(cur?' '+cur:'');
// tiền/CPI có thể rất nhỏ (USD) hoặc rất lớn (VND) → số lẻ theo độ lớn
const fmt=v=>{
  if(v==null) return '—';
  const a=Math.abs(v);
  if(a>=1000) return VN.format(Math.round(v));
  if(a>=10) return v.toFixed(1).replace('.',',');
  return v.toFixed(2).replace('.',',');
};

/* ── Ô CHỌN: hợp của CẢ BA tab, thứ tự CỐ ĐỊNH theo khai báo ───────────────────
   Bản cũ dựng ô chọn từ riêng khoá lát của tab ASO, nên lát CÓ SỐ ở tab Paid mà
   không có lát ASO thì không ai chọn tới được (đo trên tuần W28: lát iOS nhóm
   "Khác" có chi thật nhưng bị ẩn). Thứ tự thị trường cũng từng sắp theo lượt tải
   giảm dần → tuần nào đổi một lần. Nay: hợp ba tab, thứ tự lấy từ registry.
   Dùng `D.ov` chứ không dùng hằng `OV` (khai ở dưới, chưa khởi tạo ở dòng này). */
const keys=[...new Set([...Object.keys(SL),...Object.keys(PAID),...Object.keys(D.ov||{})])];
const ORD_P=M.product_order||[], ORD_S=['iOS','Android'], ORD_C=M.market_order||[];
const rk=(arr,v)=>{const i=arr.indexOf(v);return i<0?arr.length:i;};
const byOrd=arr=>(a,b)=>rk(arr,a)-rk(arr,b)||a.localeCompare(b);
const prodsOf=()=>[...new Set(keys.map(k=>k.split('|')[0]))].sort(byOrd(ORD_P));
const storesOf=p=>[...new Set(keys.filter(k=>k.split('|')[0]===p).map(k=>k.split('|')[1]))].sort(byOrd(ORD_S));
const ctrysOf=(p,s)=>[...new Set(keys.filter(k=>{const a=k.split('|');return a[0]===p&&a[1]===s})
  .map(k=>k.split('|')[2]))].sort(byOrd(ORD_C));
/* 'TONG' là lát GỘP, chỉ sống ở tầng JS (không phải khoá trong payload Python) —
   hai hàm này giải 'TONG' ra danh sách platform/market THẬT cần cộng. */
function storesFor(s){ return s==='TONG' ? ['iOS','Android'] : [s]; }
function marketsFor(p,s,c){
  if(c!=='TONG') return [c];
  const set=new Set();
  storesFor(s).forEach(st=>ctrysOf(p,st).forEach(m=>set.add(m)));
  return [...set];
}

function seg(id,items,cur,on){
  const h=document.getElementById(id); if(!h) return;
  h.innerHTML='';
  items.forEach(([v,l])=>{const b=document.createElement('button');
    b.textContent=l;b.setAttribute('aria-pressed',String(v===cur));
    if(l&&l.disabled){b.disabled=true;}
    b.onclick=()=>{on(v);go()};h.appendChild(b);});
}
/* ── Ô CHỌN có tìm kiếm + nút bấm nhanh (đổi 07/10/2026, Leader MKT chốt) ──────
   Trước đây 3 ô đều là <select> gõ tay market/platform/product. Nay: Sản phẩm +
   Nền tảng là 2 ô chọn (Nền tảng dùng lại `seg()` vì chỉ 2-3 lựa chọn, không cần
   tìm kiếm); Thị trường đổi thành 5 nút thị trường lớn nhất của SẢN PHẨM (cố định,
   không đổi theo Nền tảng đang xem) + nút "Tổng" (mọi thị trường) + nút "Xem thêm…"
   mở danh sách có tìm kiếm cho phần còn lại (đổi tên từ "Khác…" 07/10/2026 — mã
   thị trường `Other` đã có tên hiển thị sẵn là "Thị trường khác", trùng chữ với
   nút thì người xem tưởng hai thứ là một). "Tổng" ở Nền tảng (gộp iOS+Android)
   CHỈ bật cho tab Overview/Paid — tab ASO có hai phễu khác hình (iOS có Impression,
   Android không), gộp nền tảng ở đó là cộng hai thứ khác đơn vị. */
let OPEN_PICKER=null, OPEN_TRIGGER=null;
function closePicker(){
  if(OPEN_PICKER){ OPEN_PICKER.remove(); OPEN_PICKER=null; OPEN_TRIGGER=null; }
}
document.addEventListener('click', e=>{
  if(OPEN_PICKER && e.target!==OPEN_TRIGGER && !OPEN_TRIGGER.contains(e.target)
     && !OPEN_PICKER.contains(e.target)) closePicker();
});
document.addEventListener('keydown', e=>{ if(e.key==='Escape') closePicker(); });
function openPicker(anchorEl, items, curV, labelFn, onPick){
  if(OPEN_TRIGGER===anchorEl){ closePicker(); return; }
  closePicker();
  const r=anchorEl.getBoundingClientRect();
  const panel=document.createElement('div');
  panel.className='panel';
  panel.style.position='fixed';
  panel.style.left=Math.max(8,Math.round(r.left))+'px';
  panel.style.top=Math.round(r.bottom+4)+'px';
  panel.style.minWidth=Math.max(200,r.width)+'px';
  const inp=document.createElement('input'); inp.type='text'; inp.placeholder='Tìm…';
  const ul=document.createElement('ul');
  const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
  function draw(q){
    const qq=(q||'').toLowerCase();
    const filtered=items.filter(v=>labelFn(v).toLowerCase().includes(qq));
    ul.innerHTML = filtered.length
      ? filtered.map(v=>`<li data-v="${esc(v)}" aria-current="${v===curV}">${esc(labelFn(v))}</li>`).join('')
      : '<li class="empty">Không tìm thấy</li>';
  }
  ul.onclick=e=>{ const li=e.target.closest('li[data-v]'); if(!li) return;
    onPick(li.dataset.v); closePicker(); go(); };
  inp.oninput=()=>draw(inp.value);
  panel.appendChild(inp); panel.appendChild(ul);
  document.body.appendChild(panel);
  draw(''); inp.focus();
  OPEN_PICKER=panel; OPEN_TRIGGER=anchorEl;
}
function renderPickBtn(hostId, items, curV, labelFn, onPick){
  const host=document.getElementById(hostId); host.innerHTML='';
  const btn=document.createElement('button');
  btn.type='button'; btn.className='pickbtn'; btn.textContent=labelFn(curV);
  btn.onclick=e=>{ e.stopPropagation(); openPicker(btn, items, curV, labelFn, onPick); };
  host.appendChild(btn);
}
/* 5 thị trường lớn nhất của SẢN PHẨM — thang đo DOANH THU (`M.market_revenue`, cộng
   Re của đúng các ngày trong kỳ, từ file Business Metrics trên đĩa — xem
   `market_revenue_by_product()` phía Python), KHÔNG phải lượt cài/user (chốt
   07/10/2026). Chỉ dùng để XẾP HẠNG nút bấm nhanh, không phải một chỉ số hiển
   thị/phân tích. Sản phẩm/kỳ chưa có doanh thu đo được (Re rỗng, ví dụ AA ở kỳ
   này) thì mọi thị trường đều scale=0 → giữ nguyên THỨ TỰ CỐ ĐỊNH của registry
   (`allMktsOf`), không lặng lẽ lùi về lượt cài. */
const allMktsOf=p=>[...new Set(keys.filter(k=>k.split('|')[0]===p).map(k=>k.split('|')[2]))].sort(byOrd(ORD_C));
function scaleOf(p,m){ return ((M.market_revenue||{})[p]||{})[m] || 0; }
/* "Other"/"ZZ" là RỔ GỘP (phần đuôi dưới ngưỡng / không xác định vị trí — xem
   markets.json), không phải một thị trường có thể nhắm hành động (không bật được
   campaign/ASO riêng cho "Other"). Loại khỏi 5 nút lớn nhất dù doanh thu cao đến
   đâu; vẫn chọn được qua nút "Xem thêm" như mọi thị trường ngoài top-5. */
function top5Of(p){
  const all=allMktsOf(p).filter(m=>m!=='Other'&&m!=='ZZ');
  const hasRevenue = all.some(m=>scaleOf(p,m)>0);
  return hasRevenue ? all.slice().sort((a,b)=>scaleOf(p,b)-scaleOf(p,a)).slice(0,5) : all.slice(0,5);
}
function renderMarketRow(){
  const host=document.getElementById('mkRow'); host.innerHTML='';
  const top5=top5Of(S.p);
  const rest=allMktsOf(S.p).filter(v=>!top5.includes(v));
  if(S.c!=='TONG' && !top5.includes(S.c) && !rest.includes(S.c)) S.c=top5[0]||'TONG';
  const mkBtn=(v,label)=>{
    const b=document.createElement('button');
    b.type='button'; b.className='mkbtn'+(v==='TONG'?' tong':'');
    b.textContent=label!=null?label:ctry(v);
    b.setAttribute('aria-pressed', String(v===S.c));
    b.onclick=()=>{ S.c=v; go(); };
    return b;
  };
  // Thứ tự nút (chốt 07/10/2026): Tổng → Khác… → 5 thị trường chính (theo doanh thu)
  host.appendChild(mkBtn('TONG','Tổng'));
  const other=document.createElement('button');
  other.type='button'; other.className='mkbtn';
  const inRest=rest.includes(S.c);
  other.setAttribute('aria-pressed', String(inRest));
  // Nhãn "Xem thêm" (không dùng "Khác") — thị trường mã 'Other' tên hiển thị SẴN LÀ
  // "Thị trường khác" (rổ gộp phần đuôi dưới ngưỡng, xem markets.json), trùng chữ với
  // nút bấm thì người xem tưởng hai thứ là một.
  other.textContent = inRest ? `Xem thêm: ${ctry(S.c)}` : 'Xem thêm…';
  other.onclick=e=>{ e.stopPropagation(); openPicker(other, rest, S.c, ctry, v=>{S.c=v;}); };
  host.appendChild(other);
  top5.forEach(v=>host.appendChild(mkBtn(v)));
}
function bar(){
  seg('segTab',[['ov','Overview'],['aso','ASO'],['paid','Paid Ads']],S.tab,v=>S.tab=v);
  const ps=prodsOf(); if(!ps.includes(S.p)) S.p=ps[0];
  renderPickBtn('pkP', ps, S.p, v=>M.products[v]||v, v=>{S.p=v;});
  const ss=storesOf(S.p);
  if(!ss.includes(S.s) && S.s!=='TONG') S.s=ss[0];
  if(S.s==='TONG' && S.tab==='aso') S.s=ss[0];   // ASO: hai phễu khác hình, không gộp nền tảng
  const storeOpts=ss.map(v=>[v,STORE[v]||v]);
  if(S.tab!=='aso') storeOpts.push(['TONG','Tổng']);
  seg('pkS', storeOpts, S.s, v=>S.s=v);
  renderMarketRow();
  const sl=cur();
  /* Nhãn phạm vi "organic / mọi nguồn" là chuyện của tab ASO. In nó ở tab khác là
     nói sai về chính bảng đang xem (bảng Paid toàn số quảng cáo trả phí, bảng
     Overview là tổng của cả hai nửa). */
  const scopeTag = S.tab!=='aso' ? ''
    : (sl.scope==='alltraffic' ? ' · số gồm <b>mọi nguồn</b>'
       : (sl.scope ? ' · số <b>organic</b>' : ''));
  const cLabel = S.c==='TONG' ? 'Tổng thị trường' : ctry(S.c);
  const sLabel = S.s==='TONG' ? 'Tổng nền tảng' : (STORE[S.s]||S.s);
  document.getElementById('sliceTag').innerHTML=
    `Đang xem <b>${M.products[S.p]||S.p} · ${sLabel} · ${cLabel}</b>` + scopeTag
    + (S.c==='TONG'||S.s==='TONG'?' <span class="muted" style="font-size:11px">(gộp, quy đổi tỷ giá khi cần — xem Note)</span>':'');
}
/* `S.c`/`S.s` = 'TONG' là lát TỔNG HỢP, ghép ngay lúc xem từ các lát thật đã có
   trong payload (không có khoá 'TONG' nào trong dữ liệu Python) — xem 3 hàm
   aggAsoCell/aggOvCell/aggPaidCell ở từng tab. */
const cur=()=>(S.c==='TONG') ? aggAsoCell(S.p,S.s) : (SL[`${S.p}|${S.s}|${S.c}`]||{state:'nodata'});
function sumNullable(vals){
  const present=vals.filter(v=>v!=null);
  return present.length ? present.reduce((a,b)=>a+b,0) : null;
}
/* Lát ASO "Tổng thị trường" — CHỈ gộp theo thị trường, platform giữ nguyên (iOS
   hoặc Android cố định), vì funnel hai nền tảng khác hình (iOS có Impression,
   Android không) — gộp platform ở tab này là cộng hai thứ khác đơn vị. Mọi
   trường cộng được đều là SỐ ĐẾM thô (ppv/inst/impr), cộng xong mới suy ra %;
   không cộng %/tỉ lệ đã tính sẵn. */
function aggAsoCell(p,s){
  const mkts=allMktsOf(p);
  const cells=mkts.map(m=>SL[`${p}|${s}|${m}`]).filter(c=>c&&c.state==='ok');
  if(!cells.length) return {state:'nodata', note:'Chưa có lát ASO nào ở nền tảng này để gộp theo thị trường.'};
  const PERS=['cur','pop','yoy'];
  const funnel={};
  PERS.forEach(per=>{
    funnel[per]={
      ppv: sumNullable(cells.map(c=>(c.funnel[per]||{}).ppv)),
      inst: sumNullable(cells.map(c=>(c.funnel[per]||{}).inst)),
      impr: sumNullable(cells.map(c=>(c.funnel[per]||{}).impr)),
    };
  });
  const srcNames=[...new Set(cells.flatMap(c=>(c.sources||[]).map(x=>x.source)))];
  const sources = srcNames.length ? srcNames.map(name=>{
    const row={source:name};
    PERS.forEach(per=>{
      row[per]={
        ppv: sumNullable(cells.map(c=>{const x=(c.sources||[]).find(y=>y.source===name); return x?(x[per]||{}).ppv:null;})),
        inst: sumNullable(cells.map(c=>{const x=(c.sources||[]).find(y=>y.source===name); return x?(x[per]||{}).inst:null;})),
      };
    });
    return row;
  }) : null;
  const weeks=[...new Set(cells.flatMap(c=>(c.trend||[]).map(t=>t.w)))].sort();
  const trend=weeks.map(w=>({
    w,
    ppv: sumNullable(cells.map(c=>{const t=(c.trend||[]).find(x=>x.w===w); return t?t.ppv:null;})),
    inst: sumNullable(cells.map(c=>{const t=(c.trend||[]).find(x=>x.w===w); return t?t.inst:null;})),
  }));
  return {
    state:'ok', scope:cells[0].scope, has_impr:cells[0].has_impr,
    floor_note:cells[0].floor_note, quality: cells.some(c=>c.quality&&c.quality!=='ok')?'mixed':'ok',
    funnel, sources, sources_scope:cells[0].sources_scope,
    trend, seasonal:null, days:cells[0].days,
    note:`Gộp ${cells.length}/${mkts.length} thị trường ${s} có số.`,
  };
}

/* ── 1. Executive Summary sinh từ số ───────────────────────────── */
/* Thang phán quyết của tab ASO. HAI SỬA sau khi soi bản 01–07/08/2026:

   (1) SÀN QUY MÔ — trước đây tab này thuần phần trăm trong khi tab Overview đã có sàn
       `min_users`. Cùng một lát vì thế ra hai kết luận trái dấu: HC|iOS|JP 7 → 0 lượt là
       "ổn" ở Overview (sàn hạ xuống) nhưng là dấu đỏ "cần xử lý" ở ASO. Đo trên kỳ đó:
       6/16 hạng mục "cần xử lý" có nền dưới 100 lượt/tuần. Với Android còn có sàn 50 lượt
       xem/ngày của Play (floor_note ngay trong trang) nên −100% có thể chỉ là tụt dưới
       ngưỡng ghi nhận.
   (2) ĐỐI XỨNG HAI CHIỀU — mọi mức TĂNG đều trả 'ok', kể cả +88,9% trên nền 9 lượt, nên
       không có đường nào để một mức tăng ra cảnh báo và sàn quy mô (chỉ chạy khi khác
       'ok') không bao giờ chạm tới lát nhỏ đang tăng. Kho "win" giả kiểu đó đủ để ai đó
       nhân rộng ngân sách. Tăng mạnh trên nền nhỏ nay là 'warn' — cần xác minh, không
       phải "ổn". */
function verdict(x, base){
  if(x==null) return ['warn','chưa có kỳ so sánh'];
  const a=Math.abs(x), up=x>0;
  const floor=(D.ovTh||{}).min_users||100;
  const small=(base!=null)&&base<floor;
  if(a<5) return ['ok','chênh lệch không đáng kể, không có vấn đề đặc biệt'];
  if(small&&a>=5)
    return ['warn',`nền dưới ${VN.format(floor)} lượt/tuần — mức phần trăm không kết luận được, cần xác minh trước khi hành động`];
  if(a<15) return up?['ok','mức tăng vừa, theo dõi xem có giữ được không']
                    :['warn','mức giảm vừa, cần theo dõi'];
  return up?['warn','mức tăng lớn — xác minh nguồn tăng (đổi ngưỡng ghi nhận? tràn từ quảng cáo/giới thiệu?) rồi mới tính nhân rộng']
           :['bad','mức giảm lớn, cần xử lý'];
}
function topSrc(sl,per){
  if(!sl.sources) return null;
  const r=sl.sources.map(s=>({s:s.source,d:s.cur.inst-(s[per]?s[per].inst:0)}))
    .sort((a,b)=>Math.abs(b.d)-Math.abs(a.d));
  return r[0] && r[0].d ? r[0] : null;
}
const ASK={StoreSearch:'cần soi từ khoá và xếp hạng của tuần đó',
  Search:'cần soi từ khoá và xếp hạng của tuần đó',
  Browse:'cần rà thể loại, tags và suất đề xuất',
  Explore:'cần rà thể loại, tags và suất đề xuất',
  AppReferrer:'cần xác minh vấn đề nằm ở quảng cáo hay ở nguồn giới thiệu nào',
  WebReferrer:'cần xác minh luồng từ web đang đổi ở đâu',
  AdsReferrals:'nguồn này gồm cả quảng cáo trả phí — đọc kèm tab Paid Ads và tab Overview',
  OtherSrc:'Google không nói rõ nguồn — chỉ dùng làm mốc, không rút kết luận'};

function summary(){
  const sl=cur(), host=document.getElementById('sum');
  if(sl.state!=='ok'){
    host.innerHTML=`<div class="note"><b>Chưa có số cho lát này.</b> ${sl.note||''}</div>`;
    return;
  }
  const f=sl.funnel, dP=dl(f.cur.inst,f.pop.inst), dY=f.yoy.inst?dl(f.cur.inst,f.yoy.inst):null;
  // Nền = mức NHỎ HƠN của hai kỳ đang so — sàn phải chặn cả chiều tăng lẫn chiều giảm.
  const baseP=(f.pop.inst==null)?null:Math.min(f.cur.inst||0,f.pop.inst||0);
  const baseY=(f.yoy.inst==null||!f.yoy.inst)?null:Math.min(f.cur.inst||0,f.yoy.inst||0);
  const [vP,wP]=verdict(dP,baseP), [vY,wY]=verdict(dY,baseY);
  const dq=sl.days||{};
  const shortCur = dq.cur!=null && dq.cur<7;
  const badPoP = shortCur || (dq.pop!=null && dq.pop>0 && dq.pop<7);
  const badYoY = shortCur || (dq.yoy!=null && dq.yoy>0 && dq.yoy<7);
  const daysTxt = `${dq.cur}/7 ngày tuần này, ${dq.pop}/7 tuần trước, ${dq.yoy}/7 tuần cùng kỳ`;
  const tP=topSrc(sl,'pop'), tY=topSrc(sl,'yoy');
  /* Câu "biến động tập trung ở nguồn nào".
     Với Android, bảng nguồn là số TOÀN THỊ TRƯỜNG. Bản cũ vẫn in nó ngay sau con số của
     thị trường đang chọn kèm mệnh lệnh "cần soi tiếp nguồn này" — nên cùng một câu lặp
     nguyên văn ở mọi thị trường của một sản phẩm, và có lát nguồn được nêu đi NGƯỢC
     chiều với chính lát đó (MA|Android|JP +18,7% mà câu in "Nguồn khác −79 lượt").
     Nay: nói rõ tỷ trọng của lát trong rổ, và khi tỷ trọng nhỏ hoặc ngược chiều thì
     KHÔNG đưa ra hướng điều tra — nói thẳng là chưa có nguyên nhân theo nguồn. */
  const where=(t,d)=>{
    if(!t) return '';
    const nm=SV[t.s]||t.s;
    if(sl.sources_scope!=='global')
      return ` Tập trung ở <b>${nm}</b> (${sg(t.d)} lượt) — ${ASK[t.s]||'cần soi tiếp nguồn này'}.`;
    const sh=sl.src_pool_share;
    const opposite=(d!=null)&&(d*t.d<0);
    if(opposite||(sh!=null&&sh<20))
      return ` Play không cấp bảng chéo thị trường × nguồn nên <b>chưa có nguyên nhân theo nguồn cho thị trường này</b>`
        + (sh!=null?` (lát này chiếm ${sh.toFixed(1).replace('.',',')}% rổ toàn thị trường`:' (rổ dùng để tách nguồn là toàn thị trường')
        + (opposite?`, và phần dịch lớn nhất của rổ — ${nm} ${sg(t.d)} lượt — đi ngược chiều lát này`:'')
        + ').';
    return ` Play không tách nguồn theo từng thị trường; ở mức toàn thị trường phần dịch chuyển lớn nhất là <b>${nm}</b> (${sg(t.d)} lượt)`
      + (sh!=null?`, lát này chiếm ${sh.toFixed(1).replace('.',',')}% rổ đó`:'')
      + ` — ${ASK[t.s]||'cần soi tiếp nguồn này'}.`;
  };
  const crC=f.cur.ppv?f.cur.inst/f.cur.ppv*100:null, crP=f.pop.ppv?f.pop.inst/f.pop.ppv*100:null;
  const crLine=(crC!=null&&crP!=null&&Math.abs(crC-crP)>=2)
    ? `<p><span class="vd warn">tỷ lệ tải</span>Tải trên lượt xem trang ${crC.toFixed(1).replace('.',',')}% (${pp(crC-crP)} liền kỳ) — biến động không chỉ do lưu lượng.</p>` : '';
  const cav=[];
  if(sl.scope==='alltraffic') cav.push('Số theo thị trường của Google Play là <b>mọi nguồn</b>, gồm quảng cáo — không đọc như số organic.');
  if(sl.sources_scope==='global') cav.push('Play không cấp bảng chéo thị trường × nguồn theo ngày nên phần tách nguồn là <b>toàn thị trường</b>, không phải riêng thị trường đang chọn.');
  if(!sl.has_impr) cav.push('Google Play không có tầng lượt hiển thị — phễu bắt đầu ở lượt xem trang.');
  if(sl.note) cav.push(sl.note);
  if(sl.quality==='bucket') cav.push('Đây là <b>nhóm gộp</b>, không phải một thị trường: “Thị trường khác” là phần đuôi dưới ngưỡng (thành phần đổi theo tháng nên không so được giữa hai kỳ), “ZZ” là vùng không xác định được vị trí.');
  else if(sl.quality==='truncated') cav.push(`Thị trường nhỏ, bị <b>cắt ngưỡng</b>: Google chỉ ghi nhận ${dq.cur}/7 ngày ở tuần này, ${dq.pop}/7 ở tuần trước, ${dq.yoy}/7 ở tuần cùng kỳ. Đọc theo số tuyệt đối, đừng đọc %.`);
  host.innerHTML=`<div class="sum">
    <p><span class="vd ${badPoP?'warn':vP}">liền kỳ</span>${
      badPoP ? `Lượt tải <b>${n0(f.cur.inst)}</b> — <b>không so được liền kỳ</b>: Google chỉ ghi nhận thị trường này ${daysTxt} (ngày nào dưới 50 lượt xem trang bị dồn vào nhóm “Khác”), nên con số ${p1(dP)} là giả. Đọc theo số tuyệt đối.`
      : `Lượt tải <b>${n0(f.cur.inst)}</b>, ${p1(dP)} so với tuần trước — ${wP}.${Math.abs(dP||0)>=5?where(tP,dP):''}`}</p>
    <p><span class="vd ${badYoY?'warn':vY}">cùng kỳ</span>${
      badYoY ? `<b>Không so được cùng kỳ</b>: Google chỉ ghi nhận thị trường này ${daysTxt}, nên con số ${p1(dY)} là giả — thị trường tụt xuống dưới ngưỡng ghi nhận, không phải mất người dùng.`
      : (dY==null?'Chưa có số cùng tuần năm trước (app mới) — chỉ đọc được liền kỳ.'
        :`So ${YOY_BASIS} ${p1(dY)} — ${wY}.${Math.abs(dY)>=5?where(tY,dY):''}`)}</p>
    ${crLine}
    ${cav.length?`<div class="cav">${cav.join(' ')}</div>`:''}
  </div>`;
}

/* ── 2. Bảng số — 2 bảng: liền kỳ và cùng kỳ, mỗi bảng có nhận xét riêng ── */
function table(){
  const sl=cur(), host=document.getElementById('tbl');
  document.getElementById('tblCap').textContent =
    sl.state!=='ok' ? '' : 'đọc ngược từ Install về Impression — hụt ở tầng nào thấy ngay';
  if(sl.state!=='ok'){host.innerHTML='';return;}
  const f=sl.funnel, hi=sl.has_impr, gl=sl.sources && sl.sources_scope==='global';
  const mixedImpr = hi && (sl.sources||[]).some(x=>x.cur.ppv>0 && !x.cur.impr);

  // tổng của bảng nguồn toàn thị trường (Android) — mốc riêng, không dùng tổng thị trường
  let G=null;
  if(gl){
    G={cur:{impr:0,ppv:0,inst:0},pop:{impr:0,ppv:0,inst:0},yoy:{impr:0,ppv:0,inst:0}};
    sl.sources.forEach(x=>['impr','ppv','inst'].forEach(k=>{G.cur[k]+=x.cur[k];G.pop[k]+=x.pop[k];G.yoy[k]+=x.yoy[k]}));
  }

  const cr=x=>x.ppv?x.inst/x.ppv*100:null;
  const pr=x=>x.impr?x.ppv/x.impr*100:null;

  // mode: 'pop' | 'yoy'
  function row(label,c,b,mode,isTotal,dRef){
    const crC=cr(c),crB=cr(b),prC=isTotal&&mixedImpr?null:pr(c),prB=isTotal&&mixedImpr?null:pr(b);
    const noPR=isTotal&&mixedImpr;
    const share=(!isTotal&&dRef)?(c.inst-b.inst)/dRef*100:null;
    const num=(v,alt)=>v?n0(v):(alt||'<span class="muted">—</span>');
    return `<tr class="${isTotal?'tot':''}">
      <td>${label}</td>
      <td class="grp big">${n0(c.inst)}</td>
      <td class="d ${cl(dl(c.inst,b.inst))}">${b.inst?p1(dl(c.inst,b.inst)):'—'}${
        share==null?'':(share<0?' <span class="muted">ngược chiều</span>'
          :(share>=10?` <span class="muted">${Math.round(share)}%</span>`:''))}</td>
      <td class="grp">${crC!=null?(crC>100?`<span title="Tải nhiều hơn lượt xem trang — tải lại bỏ qua bước xem trang">${crC.toFixed(1).replace('.',',')}%*</span>`:crC.toFixed(1).replace('.',',')+'%'):'—'}</td>
      <td class="d ${cl(crC!=null&&crB!=null?crC-crB:null)}">${crC!=null&&crB!=null?pp(crC-crB):'—'}</td>
      <td class="grp">${n0(c.ppv)}</td>
      <td class="d ${cl(b.ppv?dl(c.ppv,b.ppv):null)}">${b.ppv?p1(dl(c.ppv,b.ppv)):'—'}</td>
      ${hi?`<td class="grp">${prC!=null?prC.toFixed(1).replace('.',',')+'%'
          :(noPR?'<span class="muted" title="Không tính được: có nguồn có lượt xem trang nhưng store không cấp số hiển thị">không tính được</span>':'<span class="muted">—</span>')}</td>
        <td class="d ${cl(prC!=null&&prB!=null?prC-prB:null)}">${prC!=null&&prB!=null?pp(prC-prB):'—'}</td>
        <td class="grp">${c.impr?n0(c.impr):'<span class="muted">store không cấp</span>'}</td>
        <td class="d ${cl(c.impr&&b.impr?dl(c.impr,b.impr):null)}">${c.impr&&b.impr?p1(dl(c.impr,b.impr)):'—'}</td>`:''}
    </tr>`;
  }

  function head(mode){
    const b = mode==='pop' ? 'Tuần trước' : 'Cùng kỳ';
    return `<thead>
      <tr>
        <th rowspan="2">Source</th>
        <th class="grp" colspan="2">Install</th>
        <th class="grp" colspan="2">CR Install</th>
        <th class="grp" colspan="2">Page view</th>
        ${hi?'<th class="grp" colspan="2">PPV Rate</th><th class="grp" colspan="2">Impression</th>':''}
      </tr>
      <tr>
        <th class="grp">Tuần này</th><th>Δ ${b.toLowerCase()}</th>
        <th class="grp">Tuần này</th><th>Δ pp</th>
        <th class="grp">Tuần này</th><th>Δ ${b.toLowerCase()}</th>
        ${hi?`<th class="grp">Tuần này</th><th>Δ pp</th><th class="grp">Tuần này</th><th>Δ ${b.toLowerCase()}</th>`:''}
      </tr></thead>`;
  }

  function body(mode){
    const B=x=>mode==='pop'?x.pop:x.yoy;
    const dTot=f.cur.inst-B(f).inst;
    let out='';
    if(gl){
      out+=row(`Tổng — mọi nguồn · ${ctry(S.c)}`,f.cur,B(f),mode,true,null);
      const cols=hi?11:7;
      out+=`<tr class="sep"><td colspan="${cols}">Tách nguồn — mức toàn thị trường, KHÔNG phải riêng ${ctry(S.c)}; hai phần trên KHÔNG nhân chéo với nhau</td></tr>`;
      const dG=G.cur.inst-B(G).inst;
      out+=row('Tổng mọi nguồn — toàn thị trường',G.cur,B(G),mode,true,null);
      out+=sl.sources.map(x=>row(SV[x.source]||x.source,x.cur,B(x),mode,false,dG)).join('');
    }else{
      out+=row(sl.sources?'Tổng':(sl.scope==='alltraffic'?'Tổng — mọi nguồn':'Tổng'),f.cur,B(f),mode,true,null);
      if(sl.sources) out+=sl.sources.map(x=>row(SV[x.source]||x.source,x.cur,B(x),mode,false,dTot)).join('');
    }
    return out;
  }

  // ── nhận xét riêng cho từng bảng ──────────────────────────────
  const dqT=sl.days||{};
  const daysLine=()=>`${dqT.cur}/7 ngày tuần này, ${dqT.pop}/7 tuần trước, ${dqT.yoy}/7 tuần cùng kỳ`;
  const shortSide=(other)=>(dqT.cur!=null&&dqT.cur<7)||(dqT[other]!=null&&dqT[other]>0&&dqT[other]<7);
  function notes(mode){
    const B=x=>mode==='pop'?x.pop:x.yoy;
    const N=[];
    if(mode==='pop'&&shortSide('pop'))
      N.push(`<b>Cẩn thận:</b> Google chỉ ghi nhận thị trường này ${daysLine()} — sàn 50 lượt xem/ngày, dưới ngưỡng bị dồn vào nhóm “Khác” ⇒ mọi cột Δ ở bảng này là giả, chỉ đọc số tuyệt đối.`);
    const base = gl?G:f, dBase = base.cur.inst-B(base).inst;
    const dAll = f.cur.inst-B(f).inst;
    // câu dẫn: hụt/được ở tầng nào
    const dI=dl(f.cur.inst,B(f).inst), dP=dl(f.cur.ppv,B(f).ppv);
    const crC=cr(f.cur), crB=cr(B(f)), dCR=(crC!=null&&crB!=null)?crC-crB:null;
    const mBase = B(f).ppv ? f.cur.ppv/B(f).ppv : null;
    if(dI!=null){
      let lead;
      if(mBase&&(mBase>=3||(mBase>=1.5&&dCR!=null&&Math.abs(dCR)>=20))){
        lead = `Lượt xem trang gấp ${mBase.toFixed(1).replace('.',',')} lần nên <b>KHÔNG đọc được tỷ lệ tải</b> ở bảng này (mẫu số đã đổi bản chất). Đọc theo cột Install và Impression: lượt tải ${p1(dI)}${f.cur.impr&&B(f).impr?`, lượt hiển thị ${p1(dl(f.cur.impr,B(f).impr))}`:''}.`;
      }else if(dCR!=null&&Math.abs(dCR)>=2){
        lead = `Lượt xem trang ${p1(dP)} nhưng tỷ lệ tải đổi ${pp(dCR)} ⇒ mức lệch nằm ở <b>tầng chuyển đổi</b>, không chỉ ở lưu lượng.`;
      }else{
        lead = `Lượt xem trang ${p1(dP)} đi cùng chiều lượt tải ${p1(dI)}, tỷ lệ tải gần như không đổi ⇒ đây là chuyện <b>lưu lượng</b>.`;
      }
      N.push(lead);
    }
    (sl.sources||[]).forEach(x=>{
      const nm=SV[x.source]||x.source, b=B(x);
      if(mode==='pop'){
        if(dBase&&Math.abs((x.cur.inst-b.inst)/dBase)>1.15)
          N.push(`<b>${nm}</b>: một mình gánh ${Math.round(Math.abs((x.cur.inst-b.inst)/dBase*100))}% mức dịch chuyển — các nguồn khác đang bù trừ lẫn nhau.`);
        const s1=f.cur.ppv?x.cur.ppv/f.cur.ppv*100:null, s0=B(f).ppv?b.ppv/B(f).ppv*100:null;
        if(s1!=null&&s0!=null&&Math.abs(s1-s0)>=15)
          N.push(`<b>${nm}</b>: tỷ trọng lượt xem trang đổi ${pp(s1-s0)} (${Math.round(s0)}% → ${Math.round(s1)}%) — cơ cấu nguồn dịch mạnh, tỷ lệ tải của dòng Tổng đổi một phần chỉ vì cái này.`);
        if(x.cur.ppv>200&&!x.cur.inst)
          N.push(`<b>${nm}</b>: ${n0(x.cur.ppv)} lượt xem trang nhưng store gán <b>0</b> lượt tải — không dùng dòng này để chấm hiệu quả nguồn.`);
        if(x.cur.ppv&&x.cur.inst/x.cur.ppv>1)
          N.push(`<b>${nm}</b>: tải nhiều hơn lượt xem trang (tải lại bỏ qua bước xem trang) — đọc theo cột Impression, đừng đọc CR Install.`);
      }else{
        const m=b.ppv?x.cur.ppv/b.ppv:null, mi=b.inst?x.cur.inst/b.inst:null;
        if(m&&m>=3) N.push(`<b>${nm}</b>: lượt xem trang gấp ${m.toFixed(1).replace('.',',')} lần cùng kỳ (${n0(b.ppv)} → ${n0(x.cur.ppv)})${mi&&mi<1.5?`, lượt tải chỉ gấp ${mi.toFixed(1).replace('.',',')} lần`:''} — luồng này bơm lưu lượng gần như không chuyển đổi, mọi tỷ lệ tính trên lượt xem trang mất nghĩa.`);
        const dy=b.inst?(x.cur.inst-b.inst)/b.inst*100:null;
        if(dy!=null&&dy<=-40) N.push(`<b>${nm}</b>: lượt tải giảm ${Math.abs(dy).toFixed(1).replace('.',',')}% so cùng kỳ (${n0(b.inst)} → ${n0(x.cur.inst)}) — hụt dài hạn, không phải chuyện của tuần này.`);
        if(dy!=null&&dy>=50) N.push(`<b>${nm}</b>: lượt tải gấp ${(1+dy/100).toFixed(1).replace('.',',')} lần cùng kỳ — kiểm xem là organic thật hay do quảng cáo/giới thiệu.`);
      }
    });
    if(mode==='pop'){
      N.push('Chỉ bảng này đo được tác động của thao tác đã triển khai — xem danh sách bên dưới.');
    }else{
      const sz=sl.seasonal, okz=sz&&sz.prev>=100&&sz.days_prev===7&&sz.days_same===7&&Math.abs(sz.pct)<=60;
      if(shortSide('yoy'))
        N.unshift(`<b>Cẩn thận:</b> Google chỉ ghi nhận thị trường này ${daysLine()} — sàn 50 lượt xem/ngày, dưới ngưỡng bị dồn vào nhóm “Khác” ⇒ mọi cột Δ ở bảng này là giả, chỉ đọc số tuyệt đối.`);
      N.push(yoyBasisNote()
        + (okz ? '' : ' Riêng lát này nền năm trước không đủ tin để so nhịp (xem phần giả thuyết).'));
    }
    return N;
  }

  const block=(mode,title,sub)=>`<div class="blk">
    <h3>${title} <span class="muted" style="text-transform:none;letter-spacing:0;font-weight:400">${sub}</span></h3>
    <div class="tw"><table>${head(mode)}<tbody>${body(mode)}</tbody></table></div>
    <div class="anom"><ul>${notes(mode).map(x=>`<li>${x}</li>`).join('')}</ul></div></div>`;

  const f2=x=>x.split('-').reverse().join('/');
  let out = block('pop','So liền kỳ',`tuần ${f2(M.pop[0]).slice(0,5)} – ${f2(M.pop[1]).slice(0,5)}`)
          + block('yoy','So cùng kỳ năm trước',`tuần ${f2(M.yoy[0]).slice(0,5)} – ${f2(M.yoy[1])}`);
  if(!sl.sources) out+=`<div class="note" style="margin-top:9px">${sl.note||'Lát này không tách được theo nguồn.'}</div>`;
  if(!hi) out+=`<p class="sub">Google Play không có tầng lượt hiển thị — phễu Android bắt đầu ở lượt xem trang.</p>`;
  host.innerHTML=out;
}

/* ── 3b. thao tác đã triển khai vs sự kiện ngoài ─────────────────── */
function acts(){
  const host=document.getElementById('acts');
  const byDate=(a,b)=>a.date<b.date?1:(a.date>b.date?-1:0);
  const ops=asoLook(A_OPS).slice().sort(byDate), obs=asoLook(A_OBS).slice().sort(byDate);
  const tbl=(rows,cols)=>`<div class="tw"><table>
    <thead><tr>${cols.map(c=>`<th>${c}</th>`).join('')}</tr></thead>
    <tbody>${rows.map(a=>`<tr><td>${a.date}</td>
      <td style="white-space:normal;max-width:40ch;text-align:left">${a.short}</td>
      <td style="white-space:normal;max-width:30ch;text-align:left" class="muted">${a.src||''}</td></tr>`).join('')}
    </tbody></table></div>`;
  host.innerHTML = ops.length
    ? tbl(ops.slice(0,8),['Ngày','Thao tác','Nguồn bản ghi'])
      + (ops.length>8?`<p class="sub">${ops.length} thao tác trong 8 tuần, hiện 8 cái gần nhất — xem đủ ở chart mục 2.</p>`
                     :'<p class="sub">Chỉ so liền kỳ mới đo được tác động của thao tác; cùng kỳ năm trước cách quá xa để gán nhân quả.</p>')
    : '<div class="note">Chưa có bản ghi cài đặt nào cho lát này trong 8 tuần. Đây là phát biểu về <b>nguồn nhật ký</b>, không phải về việc đã làm: hiện chỉ Google Ads (change history) và Apple Search Ads (bidAmount) có đường ghi tự động; thao tác trên Meta, TikTok và metadata gian hàng chỉ vào bảng khi được khai ở sổ ghi chú tuần.</div>';
  /* khối riêng, luôn hiện — tuần không có sự kiện nào thì nói ra, không bỏ khối */
  document.getElementById('asoObs').innerHTML =
    `<p class="sub">Không phải hành động của mình, nhưng giải thích được nhịp tăng giảm.</p>`
    + (obs.length
        ? tbl(obs.slice(0,6),['Ngày','Sự kiện / quan sát','Nguồn'])
          + (obs.length>6?`<p class="sub">${obs.length} sự kiện trong 8 tuần, hiện 6 cái gần nhất.</p>`:'')
        : '<div class="note">Không có sự kiện ngoài nào được ghi nhận cho lát này trong 8 tuần.</div>');
}

/* ── 2c. giả thuyết sinh từ số + cách kiểm định ─────────────────── */
function hypo(){
  const sl=cur(), host=document.getElementById('hypo');
  if(sl.state!=='ok'){host.innerHTML='';return;}
  const f=sl.funnel, H=[];
  const dP=dl(f.cur.inst,f.pop.inst), dY=f.yoy.inst?dl(f.cur.inst,f.yoy.inst):null;
  const dPPV=dl(f.cur.ppv,f.pop.ppv);
  const crC=f.cur.ppv?f.cur.inst/f.cur.ppv*100:null, crP=f.pop.ppv?f.pop.inst/f.pop.ppv*100:null;
  const dCR=(crC!=null&&crP!=null)?crC-crP:null;
  // (1) nhịp mùa vụ tính bằng CHÍNH lát này năm trước
  const sz=sl.seasonal;
  const szOK=sz&&sz.prev>=100&&sz.days_prev===7&&sz.days_same===7&&Math.abs(sz.pct)<=60;
  if(dP!=null&&szOK){
    const gap=dP-sz.pct, near=Math.abs(gap)<3;
    H.push([near?'🟢 Đã kiểm':'🟡 Có khả năng',
      near?'Nhịp sau '+(SEA.label||'mốc mùa vụ')+' '+(SEA.date||'')+' giải thích mức lệch liền kỳ'
          :(gap<0?'Mùa vụ chỉ giải thích một phần — còn phần dư cần tìm nguyên nhân'
                 :'Tuần này khá hơn nhịp mùa vụ của năm trước'),
      `Cùng nhịp tuần này năm trước của đúng lát này: ${n0(sz.prev)} → ${n0(sz.same)} lượt (${p1(sz.pct)}); năm nay ${p1(dP)} ⇒ ${
        near?'gần trùng, không có dấu hiệu xấu thêm'
        :(gap<0?'sâu hơn năm ngoái '+Math.abs(gap).toFixed(1).replace('.',',')+' điểm phần trăm — phần dư này KHÔNG phải mùa vụ'
               :'nhẹ hơn năm ngoái '+gap.toFixed(1).replace('.',',')+' điểm phần trăm')}.`,
      near?'Không cần kiểm thêm về mùa vụ. '+(SEA.note||'')
          :'Kiểm phần dư: soi nguồn dẫn dắt mức giảm ở bảng số, rồi đối chiếu sổ hành động và mốc phát hành trong kỳ. '+(SEA.note||'')]);
  }else if(dP!=null&&sz){
    const why = sz.days_prev!==7||sz.days_same!==7
      ? `chuỗi năm trước của lát này thiếu ngày (${sz.days_prev}/7 và ${sz.days_same}/7 ngày có số)`
      : (sz.prev<100 ? `nền năm trước quá nhỏ (${n0(sz.prev)} lượt/tuần)`
                    : `nhịp năm trước bất thường (${p1(sz.pct)}) nên không dùng làm mốc`);
    H.push(['⚠️ Không đủ nền','Không so được nhịp mùa vụ cho lát này',
      `Lý do: ${why}.`,
      'Đọc theo số tuyệt đối và theo chuỗi 8 tuần ở mục 2 thay cho so nhịp năm trước.']);
  }
  // (2) lưu lượng vs tỷ lệ
  if(dP!=null&&Math.abs(dP)>=5){
    if(dCR!=null&&Math.abs(dCR)>=2){
      H.push(['🟡 Có khả năng','Biến động đến từ trang cửa hàng, không chỉ từ lưu lượng',
        `Lượt xem trang ${p1(dPPV)} nhưng tỷ lệ tải đổi ${pp(dCR)} (${crP.toFixed(1).replace('.',',')}% → ${crC.toFixed(1).replace('.',',')}%).`,
        'Kiểm: đối chiếu danh sách thao tác bên dưới xem ảnh/mô tả có đổi trong kỳ; so tỷ lệ tải với mức trung bình ngành của Play; nếu không có thay đổi nào thì soi cơ cấu nguồn (nguồn tỷ lệ thấp phình ra cũng kéo tỷ lệ chung xuống).']);
    }else{
      H.push(['🟡 Có khả năng','Biến động là chuyện lưu lượng, không phải chuyện thuyết phục',
        `Lượt xem trang ${p1(dPPV)} đi cùng chiều với lượt tải ${p1(dP)}, tỷ lệ tải gần như không đổi (${dCR==null?'—':pp(dCR)}).`,
        'Kiểm: soi từ khoá và xếp hạng của tuần đó; đối chiếu chi quảng cáo cùng tuần nếu nguồn dẫn dắt là quảng cáo/giới thiệu.']);
    }
  }
  // (3) YoY nặng hơn PoP ⇒ vấn đề dài hạn
  if(dY!=null&&dY<-15&&(dP==null||dY<dP-5)){
    const t=topSrc(sl,'yoy');
    H.push(['🟡 Có khả năng','Vấn đề dài hạn, không phải chuyện của tuần này',
      `So cùng kỳ ${p1(dY)} nặng hơn liền kỳ ${p1(dP)}${t?`, tập trung ở ${SV[t.s]||t.s} (${sg(t.d)} lượt)`:''}.`,
      'Kiểm: kéo chuỗi 52 tuần của đúng nguồn đó để xác định thời điểm bắt đầu tụt, rồi đối chiếu với mốc đổi metadata/thể loại và động thái đối thủ quanh mốc đó.']);
  }
  // (4) mẫu số lượt xem trang lệch quá xa cùng kỳ — CẢ HAI CHIỀU.
  // Bản cũ chỉ bắt chiều PHỒNG (>3×). Chiều SỤP nguy hiểm hơn: mẫu số nhỏ lại làm tỷ lệ
  // tải ĐẸP LÊN, rồi được dùng để kết luận "biến động đến từ trang cửa hàng" — kỳ
  // 01–07/08/2026 có 5 lát dưới 1/3 cùng kỳ (thấp nhất 0,19×) và không nhánh nào bắt.
  if(f.yoy.ppv&&f.cur.ppv){
    const rp=f.cur.ppv/f.yoy.ppv;
    if(rp>3||rp<1/3){
      const up=rp>3;
      H.push(['⚠️ Cảnh báo đo lường',
        up?'Lượt xem trang đang bị một luồng bơm phồng — mọi tỷ lệ tính trên nó mất nghĩa'
          :'Lượt xem trang sụp so cùng kỳ — mẫu số nhỏ lại làm tỷ lệ tải đẹp lên một cách giả tạo',
        `Lượt xem trang ${up?'gấp '+rp.toFixed(1).replace('.',','):'chỉ còn '+rp.toFixed(2).replace('.',',')} lần cùng kỳ năm trước (${n0(f.yoy.ppv)} → ${n0(f.cur.ppv)}) trong khi lượt tải ${p1(dY)}.`,
        up?'Kiểm: tách riêng nguồn gây phồng khỏi bảng tỷ lệ; với App Store đọc theo tải/hiển thị thay cho tải/xem-trang.'
          :'Kiểm: xác định nguồn nào biến mất khỏi mẫu số (đổi ngưỡng ghi nhận của cửa hàng? một luồng giới thiệu tắt?) TRƯỚC khi đọc bất kỳ tỷ lệ nào của lát này — kết luận về trang cửa hàng ở đây chưa dùng được.']);
    }
  }
  // (5) tăng trưởng ⇒ nhân rộng
  if(dP!=null&&dP>=5){
    const t=topSrc(sl,'pop');
    H.push(['🟡 Có khả năng','Đà tăng đang đến từ một nguồn cụ thể — kiểm xem có nhân rộng được không',
      `Lượt tải ${p1(dP)} liền kỳ${t?`, dẫn dắt bởi ${SV[t.s]||t.s} (${sg(t.d)} lượt)`:''}.`,
      'Kiểm: xác nhận phần tăng là organic hay do quảng cáo (đối chiếu chi quảng cáo cùng tuần); nếu organic thì soi từ khoá nào lên để nhân sang thị trường tương tự.']);
  }
  if(!H.length) H.push(['🟢 Đã kiểm','Không có tín hiệu cần xử lý trong tuần',
    `Lượt tải ${p1(dP)} liền kỳ, ${dY==null?'chưa có kỳ so sánh năm trước':p1(dY)+' cùng kỳ'} — đều trong ngưỡng dao động thường.`,
    'Không cần kiểm định gì thêm tuần này.']);

  host.innerHTML=H.map(([cf,claim,ev,test])=>`<div>
    <div class="top"><span class="cf">${cf}</span><span class="cl">${claim}</span></div>
    <p>${ev}</p><p><b>Việc kiểm / giải pháp:</b> ${test}</p></div>`).join('');
}

/* ── 2. trend 8 tuần — chọn nguồn + chỉ số, gắn mốc thao tác ─────── */
const MET=[['inst','Install','nét liền · trục trái'],
           ['cr','CR Install','nét đứt · trục phải'],
           ['ppv','Page view','nét chấm · trục trái']];

function chart(){
  const sl=cur(), host=document.getElementById('chart');
  const note=document.getElementById('chartNote');
  if(sl.state!=='ok'||!sl.trend){host.innerHTML='<div class="note">Chưa có chuỗi tuần cho lát này.</div>';
    note.textContent='';return;}
  const cs=getComputedStyle(document.documentElement),v=n=>cs.getPropertyValue(n).trim();
  const COL=['--seal','--up','--down','--ink-3'].map(k=>v(k));
  const L=v('--line'),L2=v('--line-2'),MU=v('--ink-3'),SE=v('--seal');
  const T=sl.trend;

  // nguồn có số trong 8 tuần; lát nào Google không tách được nguồn thì chỉ có đường tổng
  const splitable=T.some(t=>t.s);
  const allSrc = splitable
    ? Object.keys(T[0].s||{}).filter(k=>T.some(t=>(t.s[k]||{}).inst||(t.s[k]||{}).ppv))
    : ['__all__'];
  const shown=allSrc.filter(k=>!S.hideS[k]);
  const nameOf=k=>k==='__all__'?'Tổng':(SV[k]||k);
  const cellOf=(t,k)=>k==='__all__'?t:(t.s[k]||{inst:0,ppv:0});

  const series=shown.map((k,si)=>({
    key:k, name:nameOf(k), col:COL[allSrc.indexOf(k)%4],
    inst:T.map(t=>cellOf(t,k).inst||0),
    ppv: T.map(t=>cellOf(t,k).ppv||0),
    cr:  T.map(t=>{const c=cellOf(t,k); const den=(c.impr||0)>0?c.impr:c.ppv;
                   return den?c.inst/den*100:null;}),
    base: T.some(t=>(cellOf(t,k).impr||0)>0)?'hiển thị':'xem trang',
  }));
  if(!series.length){host.innerHTML='<div class="note">Không còn nguồn nào được chọn.</div>';note.textContent='';return;}

  // thao tác / sự kiện theo tuần
  const byWeek=(map)=>{
    const o={};
    asoLook(map).forEach(a=>(a.weeks||[]).forEach(w=>{(o[w]=o[w]||[]).push(a.short);}));
    Object.keys(o).forEach(w=>{o[w]=[...new Set(o[w])].slice(0,4);});
    return o;
  };
  const opsW=byWeek(A_OPS), obsW=byWeek(A_OBS);

  const w=880,h=250,padL=58,padR=58,pt=22,pb=30;
  const useCount=S.met.inst||S.met.ppv, useCR=S.met.cr;
  let maxN=0,maxR=0;
  series.forEach(s2=>{
    if(S.met.inst) s2.inst.forEach(z=>maxN=Math.max(maxN,z));
    if(S.met.ppv)  s2.ppv.forEach(z=>maxN=Math.max(maxN,z));
    if(S.met.cr)   s2.cr.forEach(z=>{if(z!=null)maxR=Math.max(maxR,z)});
  });
  maxN=maxN?Math.ceil(maxN/100)*100:100; maxR=maxR||1;
  const X=i=>padL+i*(w-padL-padR)/(T.length-1);
  const YN=z=>pt+(1-z/maxN)*(h-pt-pb);
  const YR=z=>pt+(1-z/maxR)*(h-pt-pb);
  const pc=z=>z.toFixed(z<10?1:0).replace('.',',')+'%';

  let g='';
  for(let k=0;k<=4;k++){
    const y=YN(maxN*k/4);
    g+=`<line x1="${padL}" x2="${w-padR}" y1="${y}" y2="${y}" stroke="${L}"/>`;
    if(useCount) g+=`<text x="${padL-8}" y="${y+4}" fill="${MU}" font-size="10" text-anchor="end">${VN.format(Math.round(maxN*k/4))}</text>`;
    if(useCR)    g+=`<text x="${w-padR+8}" y="${y+4}" fill="${MU}" font-size="10">${pc(maxR*k/4)}</text>`;
  }
  T.forEach((t,i)=>{
    g+=`<text x="${X(i)}" y="${h-10}" fill="${i===T.length-1?SE:MU}" font-size="10" text-anchor="middle">${t.w.split('-')[1]}</text>`;
    if((opsW[t.w]||[]).length)
      g+=`<line x1="${X(i)}" x2="${X(i)}" y1="${pt}" y2="${h-pb}" stroke="${L2}" stroke-dasharray="2 3"/>
          <path d="M${X(i)-4} ${pt-6} L${X(i)+4} ${pt-6} L${X(i)} ${pt} Z" fill="${SE}"/>`;
  });
  series.forEach(s2=>{
    if(S.met.ppv)
      g+=`<path d="${s2.ppv.map((z,i)=>(i?'L':'M')+X(i)+' '+YN(z)).join(' ')}" fill="none"
            stroke="${s2.col}" stroke-width="1.1" stroke-dasharray="1 3" opacity=".8"/>`;
    if(S.met.cr){
      const pts=s2.cr.map((z,i)=>z==null?null:[i,z]).filter(Boolean);
      if(pts.length>1)
        g+=`<path d="${pts.map(([i,z],k)=>(k?'L':'M')+X(i)+' '+YR(z)).join(' ')}" fill="none"
              stroke="${s2.col}" stroke-width="1.2" stroke-dasharray="4 3" opacity=".85"/>`;
    }
    if(S.met.inst){
      g+=`<path d="${s2.inst.map((z,i)=>(i?'L':'M')+X(i)+' '+YN(z)).join(' ')}" fill="none" stroke="${s2.col}" stroke-width="1.7"/>`;
      s2.inst.forEach((z,i)=>{g+=`<circle cx="${X(i)}" cy="${YN(z)}" r="${i===T.length-1?3.2:1.8}" fill="${s2.col}"/>`;});
    }
  });
  T.forEach((t,i)=>{
    const x0=i?(X(i-1)+X(i))/2:padL-6, x1=i<T.length-1?(X(i)+X(i+1))/2:w-padR+6;
    g+=`<rect class="hz" data-w="${t.w}" data-i="${i}" x="${x0}" y="${pt-8}" width="${x1-x0}" height="${h-pb-pt+8}"
          fill="transparent" style="cursor:crosshair"/>`;
  });

  const srcBox=allSrc.map(k=>{
    const on=!S.hideS[k], col=COL[allSrc.indexOf(k)%4];
    return `<label class="${on?'':'off'}"><input type="checkbox" data-src="${k}"${on?' checked':''}>
      <i style="background:${on?col:'transparent'};border:1px solid ${col}"></i>${nameOf(k)}</label>`;
  }).join('');
  const metBox=MET.map(([k,lb,hint])=>{
    const on=!!S.met[k];
    return `<label class="${on?'':'off'}" title="${hint}"><input type="checkbox" data-met="${k}"${on?' checked':''}>
      <i style="border:1px solid ${MU};background:${on?MU:'transparent'}"></i>${lb}</label>`;
  }).join('');
  const leg=series.map(s2=>`<span style="margin-right:14px"><i style="background:${s2.col}"></i>${s2.name}</span>`).join('');
  const styleHint=[S.met.inst?'nét liền: lượt tải':'',S.met.cr?'nét đứt: tỷ lệ tải':'',S.met.ppv?'nét chấm: lượt xem trang':'']
    .filter(Boolean).join(' · ');

  host.innerHTML=`<div class="chk" id="aChk">
      <span class="muted" style="margin-right:2px">Nguồn:</span>${srcBox}
      <span class="muted" style="margin:0 2px 0 8px">Chỉ số:</span>${metBox}</div>
    <div class="lg">${leg}<span class="muted">— ${styleHint}${useCR?' (trục phải)':''} · ▼ tuần có thao tác</span></div>
    <div class="tipwrap"><svg viewBox="0 0 ${w} ${h}" style="width:100%;height:auto">${g}</svg><div class="tip" id="aTip"></div></div>`
    + (splitable?'':`<p class="sub">${sl.trend_src_note||'Lát này không tách được theo nguồn.'}</p>`)
    + (S.met.cr&&series.some(s2=>s2.base==='hiển thị')
        ? `<p class="sub">Tỷ lệ tải của nguồn có lượt hiển thị được tính trên lượt hiển thị — tải/lượt-xem-trang của App Store vượt 100% vì lượt tải lại bỏ qua bước xem trang.</p>`:'');

  host.querySelectorAll('#aChk input[data-src]').forEach(inp=>{
    inp.onchange=()=>{const k=inp.getAttribute('data-src');
      if(inp.checked) delete S.hideS[k]; else S.hideS[k]=true;
      if(!allSrc.filter(z=>!S.hideS[z]).length){delete S.hideS[k];inp.checked=true;return;}
      chart();};
  });
  host.querySelectorAll('#aChk input[data-met]').forEach(inp=>{
    inp.onchange=()=>{const k=inp.getAttribute('data-met');
      S.met[k]=inp.checked;
      if(!MET.some(([m])=>S.met[m])){S.met[k]=true;inp.checked=true;return;}
      chart();};
  });

  const svg=host.querySelector('svg'), tip=host.querySelector('#aTip');
  host.querySelectorAll('.hz').forEach(z=>{
    z.addEventListener('mouseenter',()=>{
      const wk=z.getAttribute('data-w'), idx=+z.getAttribute('data-i');
      const rows=series.map(s2=>{
        const bits=[];
        if(S.met.inst) bits.push(`<span class="num">${n0(s2.inst[idx])}</span> lượt tải`);
        if(S.met.cr)   bits.push(s2.cr[idx]==null?'—':`<span class="num">${pc(s2.cr[idx])}</span> tải/${s2.base}`);
        if(S.met.ppv)  bits.push(`<span class="num">${n0(s2.ppv[idx])}</span> xem trang`);
        return `<li><span style="color:${s2.col}">■</span> ${s2.name}: ${bits.join(' · ')}</li>`;
      }).join('');
      const o=opsW[wk]||[], ob=obsW[wk]||[];
      tip.innerHTML=`<b>Tuần ${wk.split('-W')[1]} · ${wk.split('-')[0]}</b><ul>${rows}</ul>`
        + (o.length?`<b style="margin-top:6px">Đã triển khai</b><ul>${o.map(t=>`<li>${t}</li>`).join('')}</ul>`:'')
        + (ob.length?`<b style="margin-top:6px;color:var(--ink-3)">Sự kiện / quan sát</b><ul>${ob.map(t=>`<li class="muted">${t}</li>`).join('')}</ul>`:'')
        + (!o.length&&!ob.length?`<div class="muted" style="margin-top:5px">Chưa có bản ghi cài đặt cho tuần này (thiếu nguồn nhật ký, không phải không có thao tác)</div>`:'');
      const r=svg.getBoundingClientRect(), bx=z.getBoundingClientRect();
      tip.style.display='block';
      const left=bx.left-r.left+bx.width/2;
      tip.style.left=Math.min(Math.max(left-130,0),r.width-270)+'px';
      tip.style.top='6px';
    });
    z.addEventListener('mouseleave',()=>{tip.style.display='none';});
  });

  // bất thường: lệch so với trung vị 8 tuần của chính các nguồn đang chọn
  const tot=T.map((t,i)=>series.reduce((a,s2)=>a+(s2.inst[i]||0),0));
  const nOps=Object.values(opsW).reduce((a,x)=>a+x.length,0);
  note.innerHTML=trendNote(T,tot,'lượt tải')
    + (nOps?` Có <b>${nOps}</b> thao tác trong 8 tuần — trỏ chuột vào cột tuần để xem.`:'');
}


/* ═══ TAB PAID ADS ═══════════════════════════════════════════════ */
const CH_ORDER=['Apple Search Ads','Google Ads','Meta','TikTok Ads'];
const chSort=(a,b)=>CH_ORDER.indexOf(a.channel)-CH_ORDER.indexOf(b.channel);

function pRows(){const x=pCur();return (x.channels||[]).slice().sort(chSort);}

/* 1. Executive Summary — card từng network + tỷ trọng chi, KHÔNG so chéo kênh */
const CH_COL=['--seal','--up','--down','--ink-3'];
function chColor(i){return getComputedStyle(document.documentElement).getPropertyValue(CH_COL[i%4]).trim();}

function pSummary(){
  const x=pCur(), host=document.getElementById('pSum');
  if(x.state!=='ok'||(!pRows().length&&!(x.unknown||[]).length)){
    host.innerHTML=`<div class="note"><b>Chưa có kênh nào chạy chiến dịch lượt cài ở lát này.</b> ${x.note||''}</div>`;
    return;
  }
  const rows=pRows().map(r=>({...r,_split:true}))
    .concat((x.unknown||[]).slice().sort(chSort).map(r=>({...r,_split:false})));

  // ── card từng network ──
  const cards=rows.map((r,idx)=>{
    const dq0=r.edays||r.days||{};
    const needPD=(dq0.cur||7)<7||(dq0.pop||7)<7;   // tuần thiếu ngày hiệu lực → so theo ngày
    // perDay trả null khi kỳ đó KHÔNG có ngày hiệu lực nào (kênh mới bật giữa tuần,
    // hoặc kỳ trước không chi) — phải rơi về ô rỗng, không được đọc thuộc tính của null.
    const c=(needPD?perDay(r.cur,dq0.cur):r.cur)||{};
    const p=(needPD?perDay(r.pop,dq0.pop):r.pop)||{};
    const sC=needPD?(toVND(r,'cur')||0)/(dq0.cur||1):toVND(r,'cur');
    const sP=needPD?(toVND(r,'pop')||0)/(dq0.pop||1):toVND(r,'pop');
    const dS=sP?dl(sC,sP):null;
    const dI=(p.install!=null&&p.install)?dl(c.install,p.install):null;
    const cpiC=c.install?sC/c.install:null, cpiP=p.install?sP/p.install:null;
    const dC=cpiC&&cpiP?dl(cpiC,cpiP):null;
    let v='ok', w='';
    if(dI==null){ v='warn'; w='kênh không cấp lượt cài'; }
    else if(Math.abs(dI)<5){ w='lượt cài gần như không đổi'; }
    else if(dI<0){
      if(dS!=null&&dS<=-5&&(dC==null||dC<=2)){ w='giảm theo mức chi, giá mỗi lượt cài không xấu đi — chủ động cắt chi'; }
      else if(dC!=null&&dC>=10){ v='bad'; w='lượt cài giảm mà giá mỗi lượt cài đắt thêm — cần xử lý'; }
      else { v='warn'; w='lượt cài giảm, cần theo dõi'; }
    } else {
      if(dC==null||dC<=2){ w='tăng lượt cài mà giá không đắt thêm — còn dư địa đẩy'; }
      else if(dC>=10){ v='warn'; w='tăng lượt cài nhưng giá đắt thêm — kiểm trước khi đẩy tiếp'; }
      else { w='tăng lượt cài'; }
    }
    const dq=r.edays||r.days||{};
    if(needPD) w += ` — so theo ngày có chi (${dq.cur}/7 tuần này, ${dq.pop}/7 tuần trước)`;
    return `<div class="pcard">
      <div class="ch"><i style="width:9px;height:9px;background:${chColor(idx)};display:inline-block"></i>
        <b>${r.channel}</b>${r._split?'':'<span class="flag">không tách được store</span>'}${
          r.plat_note?'<span class="flag w" title="'+r.plat_note+'">store suy từ tên campaign</span>':''}</div>
      <div class="sp">${fmt(sC)}<em>VND${needPD?' / ngày':''}</em></div>
      ${r.currency!=='VND'?`<div class="muted" style="font-size:11.5px;margin-top:2px">quy đổi từ ${fmt(c.spend)} ${r.currency}</div>`:''}
      <div class="d ${cl(dS)}" style="font-size:12.5px">${dS==null?'kỳ trước không chi':p1(dS)+' so tuần trước'}</div>
      <div class="kv">
        <div>Install<b>${c.install==null?'—':n0(c.install)}
          ${dI==null?'':`<span class="d ${cl(dI)}" style="font-size:12px;font-weight:500">${p1(dI)}</span>`}</b></div>
        <div>CPI (VND)<b>${cpiC==null?'—':fmt(cpiC)}
          ${dC==null?'':`<span class="d ${cl(-dC)}" style="font-size:12px;font-weight:500">${p1(dC)}</span>`}</b></div>
      </div>
      <div class="vd2"><span class="vd ${v}" style="margin-right:6px">${v==='ok'?'ổn':(v==='bad'?'cần xử lý':'theo dõi')}</span>${w}</div>
    </div>`;
  }).join('');

  // ── tỷ trọng chi: gộp tất cả kênh về VND, một chart duy nhất ──
  const spd=(r,per)=>{const d=(r.edays||r.days||{})[per]||7; return (toVND(r,per)||0)/d;};
  const tot=rows.reduce((a,r)=>a+spd(r,'cur'),0);
  const totP=rows.reduce((a,r)=>a+spd(r,'pop'),0);
  const segs=rows.map((r,i)=>{
    const sh=tot?spd(r,'cur')/tot*100:0;
    return `<span title="${r.channel} ${sh.toFixed(1)}%" style="width:${sh}%;background:${chColor(i)}"></span>`;
  }).join('');
  const leg=rows.map((r,i)=>{
    const sh=tot?spd(r,'cur')/tot*100:0;
    const shP=totP?spd(r,'pop')/totP*100:null;
    return `<span><i style="background:${chColor(i)}"></i>${r.channel} <b style="color:var(--ink)">${sh.toFixed(0)}%</b>${
      shP==null?'':` <span class="d ${cl(sh-shP)}">${pp(sh-shP)}</span>`}</span>`;
  }).join('');
  const mix = tot ? `<div class="mixgrp"><h4>Spend Share giữa các kênh
      <span class="muted" style="letter-spacing:0;text-transform:none;font-weight:400">— ${fmt(tot)} VND/ngày, quy đổi ${VN.format(Math.round(FX.cur))} VND/USD</span></h4>
      <div class="mixbar">${segs}</div><div class="mixleg">${leg}</div></div>` : '';

  const cav=[`Card và chart quy đổi về <b>VND</b> theo tỷ giá bình quân của từng tuần (tuần này ${VN.format(Math.round(FX.cur))} VND/USD) để so được tỷ trọng chi. <b>Bảng số bên dưới giữ đơn vị gốc của từng kênh.</b>`,
             'Việc tối ưu vẫn đọc <b>theo từng kênh</b>: cơ chế đấu giá và loại lưu lượng khác nhau, tỷ trọng chi chỉ để biết tiền đang dồn vào đâu.',
             'Chỉ tính chiến dịch <b>mục tiêu lượt cài</b>. Chiến dịch engagement / traffic / chuyển đổi web (branding) không nằm trong báo cáo này.'];
  // Phần chi BỊ LOẠI phải hiện ra bằng con số. Trước đây `D.excluded` được lắp vào payload
  // mà không chỗ nào in: người đọc thấy TikTok nằm trong danh sách nguồn nhưng 0 dòng ở mọi
  // lát, và hiểu thành "kênh này không chi" — trong khi kỳ 01–07/08/2026 TikTok chi 7,46
  // triệu VND cho cùng app, cùng thị trường, chỉ khác mục tiêu chiến dịch.
  (D.excluded||[]).forEach(e=>cav.push(`<b>Ngoài phạm vi:</b> ${e}`));
  (x.notes||[]).forEach(n=>cav.push(n));

  host.innerHTML=unpaidLine()+`<div class="pcards">${cards}</div>
    ${mix?`<div class="box" style="margin-top:14px">${mix}</div>`:''}
    <div class="sum" style="margin-top:14px;padding:13px 15px"><div class="cav" style="border-top:0;padding-top:0">${cav.join(' ')}</div></div>`;
}

/* 2. Bảng số — 2 bảng PoP / YoY, đọc ngược từ Install */
function pTable(){
  const x=pCur(), host=document.getElementById('pTbl');
  document.getElementById('pCap').textContent = x.state==='ok'
    ? 'mỗi dòng một kênh · đọc ngược Install → CPI → Chi phí → CR → Click → CTR → Impression' : '';
  if(x.state!=='ok'||(!pRows().length&&!(x.unknown||[]).length)){host.innerHTML='';return;}
  const rows=pRows();

  const line=(r,mode)=>{
    const c=r.cur||{}, b=(mode==='pop'?r.pop:r.yoy)||{};
    const cpi=z=>z.install?z.spend/z.install:null;
    const cvr=z=>(z.click==null||!z.click||z.install==null)?null:z.install/z.click*100;
    const ctr=z=>(z.click==null||!z.impr)?null:z.click/z.impr*100;
    const has=b.install!=null&&(b.install||b.spend||b.impr);
    const u=r.currency||'';
    return `<tr>
      <td>${r.channel}${r.note?' <span class="flag w">chú ý</span>':''}</td>
      <td class="grp big">${n0(c.install)}</td>
      <td class="d ${cl(has?dl(c.install,b.install):null)}">${has?p1(dl(c.install,b.install)):'—'}</td>
      <td class="grp">${cpi(c)!=null?fmt(cpi(c)):'—'}</td>
      <td class="d ${cl(cpi(c)&&cpi(b)?-dl(cpi(c),cpi(b)):null)}">${cpi(c)&&cpi(b)?p1(dl(cpi(c),cpi(b))):'—'}</td>
      <td class="grp">${c.spend!=null?fmt(c.spend):'—'}</td>
      <td class="d ${cl(c.spend&&b.spend?dl(c.spend,b.spend):null)}">${c.spend&&b.spend?p1(dl(c.spend,b.spend)):'—'}</td>
      <td class="grp">${cvr(c)!=null?cvr(c).toFixed(1).replace('.',',')+'%':'—'}</td>
      <td class="d ${cl(cvr(c)!=null&&cvr(b)!=null?cvr(c)-cvr(b):null)}">${cvr(c)!=null&&cvr(b)!=null?pp(cvr(c)-cvr(b)):'—'}</td>
      <td class="grp">${c.click==null?'<span class="muted">kênh không cấp</span>':n0(c.click)}</td>
      <td class="d ${cl(c.click&&b.click?dl(c.click,b.click):null)}">${c.click&&b.click?p1(dl(c.click,b.click)):'—'}</td>
      <td class="grp">${ctr(c)!=null?ctr(c).toFixed(2).replace('.',',')+'%':'—'}</td>
      <td class="d ${cl(ctr(c)!=null&&ctr(b)!=null?ctr(c)-ctr(b):null)}">${ctr(c)!=null&&ctr(b)!=null?pp(ctr(c)-ctr(b)):'—'}</td>
      <td class="grp">${n0(c.impr)}</td>
      <td class="d ${cl(c.impr&&b.impr?dl(c.impr,b.impr):null)}">${c.impr&&b.impr?p1(dl(c.impr,b.impr)):'—'}</td>
    </tr>`;
  };
  const head=mode=>{
    const bl = mode==='pop'?'Tuần trước':'Cùng kỳ';
    return `<thead>
      <tr>
        <th rowspan="2">Channel <span class="muted" style="font-weight:400;text-transform:none;letter-spacing:0">(đơn vị tiền riêng)</span></th>
        <th class="grp" colspan="2">Install</th>
        <th class="grp" colspan="2">CPI</th>
        <th class="grp" colspan="2">Spend</th>
        <th class="grp" colspan="2">CR (install/click)</th>
        <th class="grp" colspan="2">Click</th>
        <th class="grp" colspan="2">CTR</th>
        <th class="grp" colspan="2">Impression</th>
      </tr>
      <tr>
        <th class="grp">Tuần này</th><th>Δ ${bl.toLowerCase()}</th>
        <th class="grp">Tuần này</th><th>Δ ${bl.toLowerCase()}</th>
        <th class="grp">Tuần này</th><th>Δ ${bl.toLowerCase()}</th>
        <th class="grp">Tuần này</th><th>Δ pp</th>
        <th class="grp">Tuần này</th><th>Δ ${bl.toLowerCase()}</th>
        <th class="grp">Tuần này</th><th>Δ pp</th>
        <th class="grp">Tuần này</th><th>Δ ${bl.toLowerCase()}</th>
      </tr></thead>`;
  };
  const allCh=rows.concat(x.unknown||[]);
  const unitRow=`<tr class="sep"><td colspan="15">Đơn vị tiền theo kênh: ${
    allCh.map(r=>`${r.channel} = <b>${r.currency||'?'}</b>`).join(' · ')} — cột CPI và Chi phí KHÔNG so được giữa hai kênh khác đơn vị, và không có dòng tổng cho tiền.</td></tr>`;

  const notes=mode=>{
    const N=[];
    const B=r=>mode==='pop'?r.pop:r.yoy;
    rows.forEach(r=>{
      const c=r.cur||{}, b=B(r)||{};
      if(!b.install&&!b.spend) { N.push(`<b>${r.channel}</b>: không có số ở kỳ so sánh — chỉ đọc số tuần này, đừng đọc cột Δ.`); return; }
      const cpiC=c.install?c.spend/c.install:null, cpiB=b.install?b.spend/b.install:null;
      const dSp=b.spend?dl(c.spend,b.spend):null, dIn=b.install?dl(c.install,b.install):null;
      if(cpiC&&cpiB&&Math.abs(dl(cpiC,cpiB))>=12)
        N.push(`<b>${r.channel}</b>: giá mỗi lượt cài ${p1(dl(cpiC,cpiB))} (${fmt(cpiB)} → ${fmt(cpiC)} ${r.currency}) — ${
          dSp!=null&&dIn!=null&&dSp>0&&dIn<0?'chi nhiều hơn mà cài ít hơn, đây là mất hiệu quả thật, không phải đổi quy mô'
          :'kiểm xem do đổi giá thầu, đổi cơ cấu thị trường trong kênh, hay do chất lượng creative'}.`);
      if(dSp!=null&&dIn!=null&&Math.abs(dSp)>=15&&Math.abs(dIn)<5)
        N.push(`<b>${r.channel}</b>: chi phí ${p1(dSp)} nhưng lượt cài gần như không đổi (${p1(dIn)}) — tiền thêm/bớt không đổi thành kết quả.`);
      const ctrC=(c.click==null||!c.impr)?null:c.click/c.impr*100;
      const ctrB=(b.click==null||!b.impr)?null:b.click/b.impr*100;
      if(ctrC!=null&&ctrB!=null&&Math.abs(ctrC-ctrB)>=0.3)
        N.push(`<b>${r.channel}</b>: CTR đổi ${pp(ctrC-ctrB)} (${ctrB.toFixed(2).replace('.',',')}% → ${ctrC.toFixed(2).replace('.',',')}%) — tín hiệu creative/đối tượng, soi trước khi đụng giá thầu.`);
      const dq=r.edays||r.days||{};
      const short=(dq.cur!=null&&dq.cur<7)||(dq[mode]!=null&&dq[mode]>0&&dq[mode]<7);
      if(short) N.push(`<b>${r.channel}</b>: chỉ ${dq.cur}/7 ngày có chi ở tuần này và ${dq[mode]}/7 ở kỳ so sánh — cột Δ của bảng là số thô, đọc theo ngày ở card phía trên.`);
      if(r.note) N.push(`<b>${r.channel}</b>: ${r.note}`);
    });
    if(x.unknown?.length) N.push(`Có ${x.unknown.length} kênh không xuất được store cho thị trường này (bảng riêng phía trên) — số đó KHÔNG nằm trong các dòng của bảng chính.`);
    if(mode==='pop') N.push('Chỉ bảng này đo được tác động của việc đã làm trong kỳ (đổi giá thầu, đổi creative, mở/tắt campaign) — xem phần đối chiếu bên dưới.');
    else N.push(yoyBasisNote() + ' Nếu một kênh chưa chạy năm trước thì cột Δ để trống, không tính là giảm.');
    return N;
  };

  const unkBlock=(mode)=>{
    const u=x.unknown||[]; if(!u.length) return '';
    return `<div class="blk"><h3>Không tách được store <span class="muted" style="text-transform:none;letter-spacing:0;font-weight:400">thuộc ${ctry(S.c)} nhưng kênh không xuất iOS/Android — KHÔNG cộng với bảng trên</span></h3>
      <div class="tw"><table>${head(mode)}<tbody>${u.map(r=>line(r,mode)).join('')}</tbody></table></div></div>`;
  };
  const block=(mode,title,sub)=>`<div class="blk">
    <h3>${title} <span class="muted" style="text-transform:none;letter-spacing:0;font-weight:400">${sub}</span></h3>
    <div class="tw"><table>${head(mode)}<tbody>${unitRow}${rows.map(r=>line(r,mode)).join('')}</tbody></table></div>
    ${unkBlock(mode)}
    <div class="anom"><ul>${notes(mode).map(n=>`<li>${n}</li>`).join('')}</ul></div></div>`;

  const f2=z=>z.split('-').reverse().join('/');
  host.innerHTML = block('pop','So liền kỳ',`tuần ${f2(M.pop[0]).slice(0,5)} – ${f2(M.pop[1]).slice(0,5)}`)
                 + block('yoy','So cùng kỳ năm trước',`tuần ${f2(M.yoy[0]).slice(0,5)} – ${f2(M.yoy[1])}`);
}

/* 2c. Thao tác đã triển khai (có bản ghi cài đặt) vs quan sát từ chi tiêu */
function pActs(){
  const x=pCur(), host=document.getElementById('pActs');
  const chans=pRows().concat(x.unknown||[]).map(r=>r.channel);
  const grab=(map)=>{const out=[]; chans.forEach(ch=>lookup(map,ch).forEach(a=>out.push({...a,ch}))); return out;};
  const byDate=(a,b)=>a.date<b.date?1:(a.date>b.date?-1:0);
  const ops=grab(P_OPS).sort(byDate), obs=grab(P_OBS).sort(byDate);
  const tbl=(rows,cols)=>`<div class="tw"><table>
    <thead><tr>${cols.map(c=>`<th>${c}</th>`).join('')}</tr></thead>
    <tbody>${rows.map(a=>`<tr><td>${a.date}</td><td>${a.ch}</td>
      <td style="white-space:normal;max-width:34ch;text-align:left">${a.short}</td>
      <td style="white-space:normal;max-width:30ch;text-align:left" class="muted">${a.src||''}</td></tr>`).join('')}
    </tbody></table></div>`;
  let out = ops.length
    ? tbl(ops.slice(0,8),['Ngày','Kênh','Thao tác','Nguồn bản ghi'])
      + (ops.length>8?`<p class="sub">${ops.length} thao tác trong kỳ, hiện 8 cái gần nhất.</p>`:'')
    : '<div class="note">Chưa có bản ghi cài đặt nào cho lát này trong kỳ. Đây là phát biểu về <b>nguồn nhật ký</b>, không phải về việc đã làm.</div>';
  out += P_GAPS.length?`<div class="note" style="margin-top:9px"><b>Gián đoạn trong kỳ:</b> có ngày cả tài khoản không chi (gián đoạn thanh toán phía mình) — các mức đổi ở card đã tính theo ngày có chi.</div>`:'';
  host.innerHTML=out;
  /* khối riêng, luôn hiện — không có quan sát nào thì nói ra, không bỏ khối */
  document.getElementById('paidObs').innerHTML =
    `<p class="sub">KHÔNG phải hành động: chi tiêu đổi có thể do không tiêu hết ngân sách hoặc nền tảng ngừng phân phối.</p>`
    + (obs.length
        ? tbl(obs.slice(0,5),['Ngày','Kênh','Quan sát','Suy từ'])
          + (obs.length>5?`<p class="sub">${obs.length} quan sát trong kỳ, hiện 5 cái gần nhất.</p>`:'')
        : '<div class="note">Không có quan sát nào từ chi tiêu cho lát này trong kỳ.</div>');
}

/* 2c. Nguyên nhân — phân rã bằng số, không đưa checklist cho người đọc ── */

/* CPI = CPM / (1000 × CTR × CVR).  Dùng tỷ lệ log để các phần cộng đúng bằng tổng. */
function decompCPI(c, b){
  const g=(x,k)=>Number((x||{})[k]||0);
  const cpi=x=>g(x,'install')?g(x,'spend')/g(x,'install'):null;
  const cpi1=cpi(c), cpi0=cpi(b);
  if(!cpi1||!cpi0) return null;
  const total=(cpi1-cpi0)/cpi0*100;
  const parts=[];
  const cpm=x=>g(x,'impr')?g(x,'spend')/g(x,'impr')*1000:null;
  const ctr=x=>g(x,'impr')&&g(x,'click')?g(x,'click')/g(x,'impr'):null;
  const cvr=x=>g(x,'click')&&g(x,'install')?g(x,'install')/g(x,'click'):null;
  const L=Math.log(cpi1/cpi0);
  const add=(name,v0,v1,sign,fmtv)=>{
    if(!v0||!v1) return;
    const l=Math.log(v1/v0)*sign;
    parts.push({name, share:l, up:v1>v0, detail:`${fmtv(v0)} → ${fmtv(v1)}`});
  };
  const pc=v=>v.toFixed(2).replace('.',',')+'%';
  add('giá mỗi 1.000 hiển thị', cpm(b), cpm(c), +1, v=>fmt(v));
  add('tỷ lệ bấm', ctr(b), ctr(c), -1, v=>pc(v*100));
  add('tỷ lệ bấm → cài', cvr(b), cvr(c), -1, v=>pc(v*100));
  if(!parts.length) return null;
  const sum=parts.reduce((t,x)=>t+x.share,0);
  // quy phần log về "điểm phần trăm của tổng % thay đổi"
  const scale = Math.abs(sum)>1e-9 ? total/sum : 0;
  parts.forEach(x=>{ x.pp = x.share*scale; });
  const resid = total - parts.reduce((t,x)=>t+x.pp,0);
  return {total, parts, resid, unexplained: Math.abs(L-sum)>0.02};
}

/* Mix vs Rate giữa các đơn vị bên trong cùng một kênh (nếu payload có breakdown) */
function decompMix(units, key){
  if(!units||units.length<2) return null;
  const t1=units.reduce((t,u)=>t+(u.cur?.spend||0),0);
  const t0=units.reduce((t,u)=>t+(u.pop?.spend||0),0);
  if(!t1||!t0) return null;
  return units.map(u=>{
    const s1=(u.cur?.spend||0)/t1*100, s0=(u.pop?.spend||0)/t0*100;
    const c1=u.cur?.install?u.cur.spend/u.cur.install:null;
    const c0=u.pop?.install?u.pop.spend/u.pop.install:null;
    return {unit:u[key]||u.unit, dShare:s1-s0, cpi0:c0, cpi1:c1};
  }).filter(x=>Math.abs(x.dShare)>=3).sort((a,b)=>Math.abs(b.dShare)-Math.abs(a.dShare));
}

function pHypo(){
  const x=pCur(), host=document.getElementById('pHypo');
  if(x.state!=='ok'){host.innerHTML='';return;}
  const rows=pRows().concat(x.unknown||[]);
  if(!rows.length){host.innerHTML='';return;}
  const out=[];

  rows.forEach(r=>{
    const sh=shortOf(r.channel);
    const c=r.cur||{}, b=r.pop||{};
    const dI=b.install?dl(c.install,b.install):null;

    if(!sh||!sh.why){
      out.push({cl:r.channel,
        why: b.install||b.spend
          ? `Lượt cài ${p1(dI)}, chi ${p1(b.spend?dl(c.spend,b.spend):null)} — chưa tách được xuống campaign ở lát này.`
          : 'Kỳ so sánh kênh này không chạy nên chưa có mức đổi để tách.',
        where:''});
      return;
    }
    const w=sh.why;
    const why=`Giá mỗi lượt cài <b>${w.total>0?'+':''}${w.total.toString().replace('.',',')}%</b>`
      + (w.factor
          ? `, chủ yếu do <b>${w.factor} ${w.dir}</b> (${w.from} → ${w.to}).`
          : '. Không còn cấu phần nào đo được để quy nguyên nhân.')
      // Số đo bất khả (tỷ lệ bấm → cài > 100%) phải hiện ra, không được im lặng biến mất.
      + (w.measure_flag?` <span class="vd warn">số đo</span><span class="muted">${w.measure_flag}.</span>`:'');
    const where=(sh.where||[]).slice(0,3).map(z=>{
      const dd=z.i1-z.i0;
      return `<b>${z.unit}</b> ${n0(z.i0)} → ${n0(z.i1)}`
        + (z.stopped?' (dừng chi)':'')
        + (z.days!=null&&z.days<7?` <span class="muted">(${z.days}/7 ngày có chi)</span>`:'')
        + ` <span class="d ${cl(dd)}">${dd>0?'+':''}${n0(dd)}</span>`;
    }).join(' · ');
    const neg=(sh.where||[]).some(z=>z.i1<z.i0);
    // Một tầng duy nhất mỗi dòng (xem short_paid.py) ⇒ các mục CỘNG ĐƯỢC. In luôn phần
    // dư giữa tổng các mục và mức dịch của cả kênh, thay vì để người đọc tự cộng và lệch.
    const rest=(sh.where_net!=null&&sh.chan_net!=null)?(sh.chan_net-sh.where_net):null;
    out.push({cl:r.channel, why,
      where: where
        ? `Lượt cài ${neg?'hụt':'lệch'} tại ${sh.where_kind||'campaign'}: ${where}.`
          + (rest!=null?` <span class="muted">Cả kênh dịch ${sg(sh.chan_net)}; ${(sh.where||[]).length} mục trên gộp ${sg(sh.where_net)}, phần còn lại ${sg(rest)} rải ở các ${sh.where_kind||'campaign'} khác.</span>`:'')
        : ''});
  });

  host.innerHTML = out.map(o=>`<div>
      <div class="top"><span class="cl">${o.cl}</span></div>
      <p>${o.why}</p>${o.where?`<p>${o.where}</p>`:''}</div>`).join('');
}

/* 3. Trend 8 tuần — lượt cài + giá mỗi lượt cài, kèm mốc action (hover xem chi tiết) */
function pChart(){
  const x=pCur(), host=document.getElementById('pChart');
  const T=x.trend||[];
  if(!T.length){host.innerHTML='<div class="note">Chưa có chuỗi tuần cho lát này.</div>';
    document.getElementById('pChartNote').textContent='';return;}
  const cs=getComputedStyle(document.documentElement),v=n=>cs.getPropertyValue(n).trim();
  const COL=['--seal','--up','--down','--ink-3'].map(k=>v(k));
  const L=v('--line'),MU=v('--ink-3'),SE=v('--seal'),L2=v('--line-2');
  const allCh=pRows().concat(x.unknown||[]).map(r=>({ch:r.channel,cur:r.currency}));
  const chans=allCh.filter(c=>!S.hide[c.ch]);

  // chi phí quy về VND theo tỷ giá của chính tuần đó → CPI so được giữa các tuần
  const vnd=(ch,cur,w,val)=>cur==='USD'?val*(FXW[w]||FX.cur||0):val;
  const series=chans.map(c=>({
    ch:c.ch,
    inst:T.map(t=>(t.byChannel||{})[c.ch]?.install||0),
    cpi:T.map(t=>{const b=(t.byChannel||{})[c.ch]; if(!b||!b.install) return null;
      return vnd(c.ch,c.cur,t.w,b.spend)/b.install;}),
  })).filter(s=>s.inst.some(z=>z)||s.cpi.some(z=>z!=null));
  if(!series.length){
    const why = allCh.length && !chans.length
      ? 'Không còn kênh nào được chọn.'
      : 'Không kênh nào của lát này có lượt cài trong 8 tuần nên không vẽ được đường — lát chỉ có chi. Xem bảng số bên dưới.';
    host.innerHTML=`<div class="note">${why}</div>`;
    document.getElementById('pChartNote').textContent='';
    return;}

  // thao tác thật + quan sát, theo tuần
  const byWeek=(map)=>{
    const o={};
    chans.forEach(c=>lookup(map,c.ch).forEach(a=>(a.weeks||[]).forEach(w=>{
      (o[w]=o[w]||[]).push({ch:c.ch,short:a.short});
    })));
    Object.keys(o).forEach(w=>{
      const seen=new Set();
      o[w]=o[w].filter(a=>{const k=a.ch+a.short; if(seen.has(k))return false; seen.add(k); return true;}).slice(0,4);
    });
    return o;
  };
  const actByWeek=byWeek(P_OPS), obsByWeek=byWeek(P_OBS);

  const w=880,h=250,padL=54,padR=62,pt=22,pb=30;
  let maxI=0,maxC=0;
  series.forEach(s=>{s.inst.forEach(z=>maxI=Math.max(maxI,z)); s.cpi.forEach(z=>{if(z!=null)maxC=Math.max(maxC,z)});});
  maxI=Math.ceil(maxI/100)*100||100; maxC=maxC||1;
  const X=i=>padL+i*(w-padL-padR)/(T.length-1);
  const YI=z=>pt+(1-z/maxI)*(h-pt-pb);
  const YC=z=>pt+(1-z/maxC)*(h-pt-pb);
  let g='';
  for(let k=0;k<=4;k++){const val=maxI*k/4;
    g+=`<line x1="${padL}" x2="${w-padR}" y1="${YI(val)}" y2="${YI(val)}" stroke="${L}"/>
        <text x="${padL-8}" y="${YI(val)+4}" fill="${MU}" font-size="10" text-anchor="end">${VN.format(Math.round(val))}</text>
        <text x="${w-padR+8}" y="${YI(val)+4}" fill="${MU}" font-size="10">${fmt(maxC*k/4)}</text>`;}
  T.forEach((t,i)=>{
    const hasAct=(actByWeek[t.w]||[]).length;
    g+=`<text x="${X(i)}" y="${h-10}" fill="${i===T.length-1?SE:MU}" font-size="10" text-anchor="middle">${t.w.split('-')[1]}</text>`;
    if(hasAct) g+=`<line x1="${X(i)}" x2="${X(i)}" y1="${pt}" y2="${h-pb}" stroke="${L2}" stroke-dasharray="2 3"/>
        <path d="M${X(i)-4} ${pt-6} L${X(i)+4} ${pt-6} L${X(i)} ${pt} Z" fill="${SE}"/>`;
  });
  series.forEach((s,si)=>{
    g+=`<path d="${s.inst.map((z,i)=>(i?'L':'M')+X(i)+' '+YI(z)).join(' ')}" fill="none" stroke="${COL[si%4]}" stroke-width="1.7"/>`;
    s.inst.forEach((z,i)=>{g+=`<circle cx="${X(i)}" cy="${YI(z)}" r="${i===s.inst.length-1?3.2:1.8}" fill="${COL[si%4]}"/>`;});
    const pts=s.cpi.map((z,i)=>z==null?null:[i,z]).filter(Boolean);
    if(pts.length>1)
      g+=`<path d="${pts.map(([i,z],k)=>(k?'L':'M')+X(i)+' '+YC(z)).join(' ')}" fill="none"
            stroke="${COL[si%4]}" stroke-width="1.2" stroke-dasharray="4 3" opacity=".85"/>`;
  });
  // vùng hover theo cột tuần
  T.forEach((t,i)=>{
    const x0=i?(X(i-1)+X(i))/2:padL-6, x1=i<T.length-1?(X(i)+X(i+1))/2:w-padR+6;
    g+=`<rect class="hz" data-w="${t.w}" data-i="${i}" x="${x0}" y="${pt-8}" width="${x1-x0}" height="${h-pb-pt+8}"
          fill="transparent" style="cursor:crosshair"/>`;
  });
  const leg=series.map((s,i)=>`<span style="margin-right:14px"><i style="background:${COL[i%4]}"></i>${s.ch}</span>`).join('');
  const boxes=allCh.map((c,i)=>{
    const on=!S.hide[c.ch];
    const col=COL[chans.findIndex(z=>z.ch===c.ch)%4]||v('--ink-3');
    return `<label class="${on?'':'off'}"><input type="checkbox" data-ch="${c.ch}"${on?' checked':''}>
      <i style="background:${on?col:'transparent'};border:1px solid ${col}"></i>${c.ch}</label>`;
  }).join('');
  host.innerHTML=`<div class="chk" id="pChk">${boxes}</div>
    <div class="lg">${leg}
      <span class="muted">— nét liền: lượt cài (trục trái) · nét đứt: giá mỗi lượt cài, VND (trục phải) · ▼ tuần có thao tác</span></div>
    <div class="tipwrap"><svg viewBox="0 0 ${w} ${h}" style="width:100%;height:auto">${g}</svg><div class="tip" id="pTip"></div></div>`;
  host.querySelectorAll('#pChk input').forEach(inp=>{
    inp.onchange=()=>{const ch=inp.getAttribute('data-ch');
      if(inp.checked) delete S.hide[ch]; else S.hide[ch]=true;
      const left=allCh.filter(c=>!S.hide[c.ch]).length;
      if(!left){ delete S.hide[ch]; inp.checked=true; return; }   // luôn còn ít nhất 1 kênh
      pChart();};
  });

  const svg=host.querySelector('svg'), tip=host.querySelector('#pTip');
  host.querySelectorAll('.hz').forEach(z=>{
    z.addEventListener('mouseenter',ev=>{
      const wk=z.getAttribute('data-w'), idx=+z.getAttribute('data-i');
      const acts=actByWeek[wk]||[];
      const rows=series.map((s,si)=>`<li><span style="color:${COL[si%4]}">■</span> ${s.ch}: <span class="num">${n0(s.inst[idx])}</span> lượt cài${
        s.cpi[idx]!=null?` · <span class="num">${fmt(s.cpi[idx])}</span> VND/lượt`:''}</li>`).join('');
      const obsv=obsByWeek[wk]||[];
      tip.innerHTML=`<b>Tuần ${wk.split('-W')[1]} · ${wk.split('-')[0]}</b><ul>${rows}</ul>`
        + (acts.length?`<b style="margin-top:6px">Đã triển khai</b><ul>${acts.map(a=>`<li>${a.short} <span class="muted">(${a.ch.split(' ')[0]})</span></li>`).join('')}</ul>`:'')
        + (obsv.length?`<b style="margin-top:6px;color:var(--ink-3)">Quan sát chi tiêu</b><ul>${obsv.map(a=>`<li class="muted">${a.short} <span class="muted">(${a.ch.split(' ')[0]})</span></li>`).join('')}</ul>`:'')
        + (!acts.length&&!obsv.length?`<div class="muted" style="margin-top:5px">Chưa có bản ghi cài đặt cho tuần này (thiếu nguồn nhật ký, không phải không có thao tác)</div>`:'');
      const r=svg.getBoundingClientRect(), bx=z.getBoundingClientRect();
      tip.style.display='block';
      const left=bx.left-r.left+bx.width/2;
      tip.style.left=Math.min(Math.max(left-130,0),r.width-270)+'px';
      tip.style.top='6px';
    });
    z.addEventListener('mouseleave',()=>{tip.style.display='none';});
  });

  const totP=T.map((t,i)=>series.reduce((a,s)=>a+(s.inst[i]||0),0));
  const nAct=Object.values(actByWeek).reduce((a,v)=>a+v.length,0);
  document.getElementById('pChartNote').innerHTML=
    trendNote(T,totP,'lượt cài')
    + (nAct?` Có <b>${nAct}</b> thay đổi trong 8 tuần — trỏ chuột vào cột tuần để xem.`:'');
}

/* ═══ TAB OVERVIEW ═══════════════════════════════════════════════
   Ghép hai nửa của CÙNG một lát: tự nhiên (cửa hàng) + trả phí (kênh).
   Luật số ở đây khác hai tab kia và phải nói rõ trên trang:
     · User tổng: Android = lượt cài người dùng của Play (đã gồm quảng cáo);
       iOS = số cửa hàng (đã loại quảng cáo Apple) + lượt cài quảng cáo Apple.
     · User tự nhiên là số DƯ = tổng − lượt cài các kênh tự báo.
     · Tiền quy về một đơn vị để cộng được; tab Paid vẫn giữ đơn vị gốc. */
const OV=D.ov||{}, OVTH=D.ovTh||{}, OV_SRC=D.ovSources||[];
/* Lát Overview "Tổng" — total/ads/organic/spend của từng lát con ĐÃ được build_ov.py
   quy về đúng phương pháp của chính store đó (Android = số dư, iOS = đo trực tiếp;
   channels[].spend cũng ĐÃ quy đổi VND ở tầng Python) nên cộng thẳng raw rồi suy
   share/cpu/cpi SAU khi cộng là đúng — không cộng tỉ lệ đã tính sẵn. */
function aggOvCell(p,s,c){
  const cells=[];
  storesFor(s).forEach(st=>marketsFor(p,st,c).forEach(m=>{
    const v=OV[`${p}|${st}|${m}`];
    if(v&&v.state==='ok') cells.push(v);
  }));
  if(!cells.length) return {state:'nodata', note:'Chưa có lát Overview nào để gộp.'};
  const PERS=['cur','pop','yoy'];
  const total={}, ads={}, organic={}, spend={}, share={}, cpu={}, cpi={};
  PERS.forEach(per=>{
    total[per]=sumNullable(cells.map(x=>(x.total||{})[per]));
    ads[per]=sumNullable(cells.map(x=>(x.ads||{})[per]));
    organic[per]=sumNullable(cells.map(x=>(x.organic||{})[per]));
    spend[per]=sumNullable(cells.map(x=>(x.spend||{})[per]));
    share[per]=(ads[per]!=null&&total[per])?ads[per]/total[per]*100:null;
    cpu[per]=(spend[per]!=null&&total[per])?spend[per]/total[per]:null;
    cpi[per]=(spend[per]!=null&&ads[per])?spend[per]/ads[per]:null;
  });
  const chMap={};
  cells.forEach(cell=>(cell.channels||[]).forEach(c=>{
    const key=c.channel;
    if(!chMap[key]) chMap[key]={channel:c.channel, currency:'VND', days:PERIOD_DAYS,
      install:{cur:null,pop:null,yoy:null}, spend:{cur:null,pop:null,yoy:null}};
    const dst=chMap[key];
    PERS.forEach(per=>{
      const iv=(c.install||{})[per], sv=(c.spend||{})[per];
      if(iv!=null) dst.install[per]=(dst.install[per]==null?0:dst.install[per])+iv;
      if(sv!=null) dst.spend[per]=(dst.spend[per]==null?0:dst.spend[per])+sv;
    });
  }));
  const kinds=new Set(cells.map(x=>x.organic_kind));
  return {
    state:'ok', total, ads, organic, share, spend, cpu, cpi,
    organic_kind: kinds.size>1?'mixed':[...kinds][0],
    organic_unreadable: cells.some(x=>x.organic_unreadable),
    channels:Object.values(chMap), days:cells[0].days||{},
    flags:[], warn:[`Lát gộp (Tổng) của ${cells.length} thị trường/nền tảng — xem Note về cách cộng.`],
    gaps:[], ios_ref:null, quad:null, trend:[],
    basis: cells.length===1?cells[0].basis:'mixed',
  };
}
const ovCur=()=>(S.c==='TONG'||S.s==='TONG') ? aggOvCell(S.p,S.s,S.c) : (OV[`${S.p}|${S.s}|${S.c}`]||{state:'nodata'});
const BASIS={
  play_user_installs:'Play Console — lượt cài trên thiết bị (đã gồm quảng cáo) → phần tự nhiên tính bằng cách trừ lượt cài các kênh tự báo. Đếm theo thiết bị để cùng đơn vị với các kênh quảng cáo',
  store_listing_acq:'Play Console — lượt tải từ trang gian hàng (đã gồm quảng cáo) → phần tự nhiên tính bằng cách trừ ra',
  asc_organic_plus_ads:'App Store cho TỰ NHIÊN trực tiếp (bốn nguồn của cửa hàng, quảng cáo Apple nằm ngoài) → tổng tính bằng cách cộng lượt cài các kênh tự báo vào'
};
const KIND={measured:['đo trực tiếp','Apple báo trực tiếp phần tự nhiên (bốn nguồn của cửa hàng, quảng cáo Apple nằm ngoài) — không phải số dư'],
  residual:['số dư','Không phải số đo trực tiếp: bằng User tổng trừ lượt cài các kênh quảng cáo tự báo'],
  mixed:['đo + số dư trộn','Lát gộp (Tổng) cộng cả thị trường đo trực tiếp (iOS) lẫn thị trường tính số dư (Android) — tổng vẫn đúng, nhưng không còn một cách tính duy nhất']};
const MEASURED=x=>x&&x.organic_kind==='measured';
/* Số ngày hai kỳ lệch nhau (bản pull của một kênh ngắn hơn tuần) thì so TỔNG ra mức âm giả.
   So theo NGÀY khi lệch, và nói rõ trên trang. */
const dD=(vC,dC,vB,dB)=>{
  if(vC==null||vB==null||!vB) return null;
  if(dC&&dB&&dC!==dB) return dl(vC/dC, vB/dB);
  return dl(vC,vB);
};

/* 1. Executive Summary — thẻ số + một đoạn đọc số, không viết tay */
function ovSummary(){
  const x=ovCur(), host=document.getElementById('ovSum');
  if(x.state!=='ok'){
    host.innerHTML=`<div class="note"><b>Chưa đo được User tổng cho lát này.</b> ${x.note||''}</div>`;
    return;
  }
  const T=x.total,A=x.ads,O=x.organic,SH=x.share,SP=x.spend,CU=x.cpu;
  const DQ=x.days||{}, mixed=DQ.cur&&DQ.pop&&DQ.cur!==DQ.pop;
  const cmp=(o,per)=>dD(o.cur,DQ.cur,o[per],DQ[per]);
  const dT=cmp(T,'pop'), dTy=cmp(T,'yoy');
  const dO=cmp(O,'pop'), dA=cmp(A,'pop'), dC=dl(CU.cur,CU.pop);
  const dSH=(SH.cur!=null&&SH.pop!=null)?SH.cur-SH.pop:null;
  const card=(lab,big,unit,sub,extra)=>`<div class="pcard">
    <div class="ch"><b>${lab}</b>${extra||''}</div>
    <div class="sp">${big}${unit?`<em>${unit}</em>`:''}</div>
    <div class="d ${cl(sub&&sub.v)}" style="font-size:12.5px">${sub?sub.t:''}</div></div>`;
  const cards=[
    card('Total User',n0(T.cur),'user',
      {v:dT,t:dT==null?'không có kỳ liền trước để so':`${p1(dT)} so tuần trước`},
      dTy==null?'':`<span class="flag">${p1(dTy)} so cùng kỳ</span>`),
    card('Organic User',O.cur==null?'<span class="muted" style="font-size:17px">không đọc được</span>':n0(O.cur),
      O.cur==null?'':'user',
      {v:dO,t:O.cur==null?'kênh tự báo vượt số cửa hàng nên số dư không dùng được'
        :(dO==null?'không có kỳ liền trước để so':`${p1(dO)} so tuần trước`)},
      `<span class="flag" title="${(KIND[x.organic_kind]||KIND.residual)[1]}">${(KIND[x.organic_kind]||KIND.residual)[0]}</span>`),
    card('Paid User',A.cur==null?'—':n0(A.cur),'user',
      {v:dA,t:dA==null?'kỳ trước không có lượt cài từ kênh':`${p1(dA)} so tuần trước`}),
    card('Paid Share',SH.cur==null?'—':SH.cur.toFixed(1).replace('.',',')+'%','',
      {v:dSH,t:dSH==null?'không so được':`${pp(dSH)} so tuần trước`},
      (SH.cur!=null&&SH.cur>100)?'<span class="flag w" title="Kênh tự báo nhiều lượt cài hơn cả số cửa hàng ghi nhận — xem phần lưu ý ở trên">vượt 100%</span>':''),
    card('Cost per User',SP.cur?fmt(CU.cur):'<span class="muted" style="font-size:17px">—</span>',
      SP.cur?'VND':'',
      {v:dC==null?null:-dC,t:!SP.cur?'lát này không chạy quảng cáo trong kỳ'
        :(dC==null?'kỳ trước không có chi':`${p1(dC)} so tuần trước`)},
      '<span class="flag" title="Chi của mọi kênh chia cho TOÀN BỘ user tổng — khác giá mỗi lượt cài của riêng phần trả phí">gồm cả user tự nhiên</span>'),
    card('Spend',SP.cur?fmt(SP.cur):'<span class="muted" style="font-size:17px">—</span>',
      SP.cur?'VND':'',
      {v:cmp(SP,'pop')==null?null:-cmp(SP,'pop'),
       t:!SP.cur?'không có chi trong kỳ':(SP.pop?`${p1(cmp(SP,'pop'))} so tuần trước`:'kỳ trước không chi')})
  ].join('');

  let verdict='ok', line='';
  // Số ngày hai kỳ lệch thì mức chênh tuyệt đối cũng phải quy về NGÀY, không thì câu
  // "nửa nào kéo tổng đi" nói ngược với các % ở trên.
  const nd=(v,d)=>(v==null||!d)?null:v/d;
  const absD=(o)=>(o.cur==null||o.pop==null)?null
    :(mixed?nd(o.cur,DQ.cur)-nd(o.pop,DQ.pop):o.cur-o.pop);
  const unit=mixed?' user/ngày':' user';
  const dOa=absD(O), dAa=absD(A);
  if(dT==null){ verdict='warn'; line='Chưa có kỳ liền trước để so.'; }
  else{
    const dir=dT>0?'lên':'xuống', sgn=dT>0?1:-1;
    // nửa nào ĐI CÙNG CHIỀU với tổng và dịch mạnh hơn thì mới là nửa kéo tổng
    let who=null, same=[];
    if(dOa!=null&&dAa!=null){
      if(dOa*sgn>0) same.push(['tự nhiên',dOa]);
      if(dAa*sgn>0) same.push(['trả phí',dAa]);
      if(same.length) who=same.sort((a,b)=>Math.abs(b[1])-Math.abs(a[1]))[0][0];
    }
    if(Math.abs(dT)<5) verdict='ok';
    else if(dT<0) verdict=Math.abs(dT)>=(OVTH.total_move||20)?'bad':'warn';
    else verdict='ok';
    const split=(dOa==null||dAa==null)?''
      :` (tự nhiên ${sg(Math.round(dOa))}${unit}, trả phí ${sg(Math.round(dAa))}${unit})`;
    line=`User tổng ${p1(dT)} so tuần trước`
      + (dTy==null?'':`, ${p1(dTy)} so cùng kỳ năm trước`)
      + (who?`. Phần kéo tổng đi ${dir} là <b>${who}</b>${split}.`
            :(x.organic_unreadable
              ? '. KHÔNG tách được phần nào kéo tổng đi: số dư tự nhiên của lát này không dùng được.'
              : (dOa!=null&&dAa!=null?`. Hai nửa đi ngược chiều nhau${split} nên mức đổi của tổng là phần bù trừ.`:'.')));
  }
  // Sàn quy mô: dùng CÙNG ngưỡng với hệ gắn cờ, không thì lát 40 user tụt 26% cũng
  // thành "cần xử lý" trong khi hệ cờ đã cố tình bỏ qua vì quá nhỏ.
  const floor=OVTH.min_users||100;
  const small=(T.pop==null)||Math.min(T.cur,T.pop)<floor;
  if(small&&verdict!=='ok'){
    verdict='ok';
    line+=` <span class="muted">Quy mô dưới ${VN.format(floor)} user/tuần nên mức phần trăm không dùng để kết luận.</span>`;
  }
  // Cờ mức nặng thì kết luận không được là "ổn" — số đo hỏng vẫn là chuyện phải xử lý.
  if((x.flags||[]).some(f=>f.level==='bad')) verdict='bad';
  else if(verdict==='ok'&&(x.flags||[]).some(f=>f.level==='warn')) verdict='warn';
  const flags=(x.flags||[]).map(f=>`<span class="vd ${f.level}" title="${f.th}">${f.text}</span>`).join(' ');
  const cav=[`Cách tính của lát này: <b>${BASIS[x.basis]||x.basis}</b>.`,
    (MEASURED(x)
        ? 'Lưu ý giới hạn của số Apple: lượt cài do quảng cáo của kênh <b>khác Apple</b> (mạng xã hội, tìm kiếm ngoài) được Apple xếp vào nguồn “giới thiệu từ app/web”, tức vẫn nằm trong phần tự nhiên. Cộng lượt cài các kênh đó vào để ra tổng thì phần chồng lấn bị đếm hai lần — Apple không tách được, còn trừ ra thì thành trừ hai lần.'
        : 'Phần tự nhiên là <b>số dư</b> (tổng trừ lượt cài các kênh tự báo), không phải số đo trực tiếp — mỗi kênh đếm theo cửa sổ quy công riêng nên số dư có thể thấp hơn thực tế.'),
    'Tiền trong tab này đã quy về <b>một đơn vị</b> để cộng được giữa các kênh; bảng của tab Paid Ads giữ đơn vị gốc từng kênh.',
    `Nhãn chỉ số dùng thuật ngữ trong ngành, nghĩa tiếng Việt: ${M.metric_gloss||''}.`]
    .concat(mixed?[`Kỳ này có <b>${DQ.cur}</b> ngày số trong khi kỳ đối chiếu có <b>${DQ.pop}</b> — mọi mức chênh đã tính <b>theo ngày</b>, không so tổng (so tổng sẽ ra mức âm giả).`]:[])
    .concat(x.ios_ref?[`Đối chiếu thay cho phép trừ: các kênh <b>ngoài quảng cáo Apple</b> tự khai <b>${n0(x.ios_ref.non_apple)}</b> lượt cài ở lát này, còn hai nguồn “giới thiệu từ app / từ web” của Apple — chỗ Apple xếp lượt cài đến từ những kênh đó — cộng lại <b>${n0(x.ios_ref.ref)}</b>. Hai số gần nhau nghĩa là số của Apple đang phản ánh đúng phần đó; lệch xa thì cần soi lại quy công của kênh. Dù thế nào cũng KHÔNG trừ ra khỏi số của Apple.`]:[])
    .concat(x.warn||[]).concat(x.gaps||[]);
  host.innerHTML=`<div class="sum">
      <p><span class="vd ${verdict}">${verdict==='ok'?'ổn':(verdict==='bad'?'cần xử lý':'theo dõi')}</span>${line}</p>
      ${flags?`<p>${flags}</p>`:''}
      <div class="cav">${cav.map(c=>`<div>${c}</div>`).join('')}</div>
    </div>
    <div class="pcards" style="margin-top:12px">${cards}</div>`;
}

/* thao tác của CẢ HAI mặt, gộp — chỉ tab này đặt được cạnh nhau */
function ovFaceItems(isOps){
  const out=[];
  // Chỉ giữ mục nằm TRONG cửa sổ 8 tuần của báo cáo: mục ngoài cửa sổ (vd thao tác của
  // tuần sau) vẫn có trong sổ, in vào đây thì nhãn "trong cửa sổ 8 tuần" thành sai.
  const inWin=a=>!(a.weeks||[]).length || (a.weeks||[]).some(w=>(M.weeks||[]).includes(w));
  (isOps?asoLook(A_OPS):asoLook(A_OBS)).filter(inWin).forEach(a=>out.push({...a,face:'Gian hàng'}));
  const x=ovCur();
  ((x.channels)||[]).forEach(c=>lookup(isOps?P_OPS:P_OBS,c.channel).filter(inWin)
    .forEach(a=>{ if(!out.some(z=>z.date===a.date&&z.short===a.short)) out.push({...a,face:c.channel}); }));
  return out.sort((a,b)=>a.date<b.date?1:(a.date>b.date?-1:0));
}
function ovByWeek(isOps){
  const o={};
  ovFaceItems(isOps).forEach(a=>(a.weeks||[]).forEach(w=>{(o[w]=o[w]||[]).push(a)}));
  return o;
}

/* 2. Trend 8 tuần — cột chồng tự nhiên / trả phí + đường tỷ trọng trả phí */
function ovChart(){
  const x=ovCur(), host=document.getElementById('ovChart');
  const note=document.getElementById('ovChartNote');
  if(x.state!=='ok'||!(x.trend||[]).length){
    host.innerHTML='<div class="note">Chưa có chuỗi tuần cho lát này.</div>';
    note.textContent=''; return;
  }
  const T=x.trend;
  const cs=getComputedStyle(document.documentElement),v=n=>cs.getPropertyValue(n).trim();
  const UP=v('--up'),SE=v('--seal'),L=v('--line'),MU=v('--ink-3'),IK=v('--ink');
  const w=880,h=260,padL=56,padR=54,pt=26,pb=32;
  const maxT=Math.max(...T.map(t=>t.total==null?0:t.total),1);
  const top=Math.ceil(maxT/100)*100||100;
  const bw=Math.max(10,(w-padL-padR)/T.length*0.5);
  const X=i=>padL+(i+0.5)*(w-padL-padR)/T.length;
  const Y=z=>pt+(1-z/top)*(h-pt-pb);
  const YS=z=>pt+(1-z/100)*(h-pt-pb);
  let g='';
  for(let k=0;k<=4;k++){const val=top*k/4;
    g+=`<line x1="${padL}" x2="${w-padR}" y1="${Y(val)}" y2="${Y(val)}" stroke="${L}"/>
      <text x="${padL-8}" y="${Y(val)+4}" fill="${MU}" font-size="10" text-anchor="end">${VN.format(Math.round(val))}</text>
      <text x="${w-padR+8}" y="${YS(100*k/4)+4}" fill="${MU}" font-size="10">${Math.round(100*k/4)}%</text>`;}
  const opsW=ovByWeek(true), obsW=ovByWeek(false);
  T.forEach((t,i)=>{
    const lab=t.w.split('-')[1];
    g+=`<text x="${X(i)}" y="${h-10}" fill="${i===T.length-1?SE:MU}" font-size="10" text-anchor="middle">${lab}</text>`;
    if(t.total==null){
      g+=`<text x="${X(i)}" y="${Y(0)-6}" fill="${MU}" font-size="9.5" text-anchor="middle">chưa đo</text>`;
    }else{
      const org=t.organic||0, ads=Math.max((t.total||0)-org,0);
      g+=`<rect x="${X(i)-bw/2}" y="${Y(org)}" width="${bw}" height="${Math.max(Y(0)-Y(org),0)}" fill="${UP}" opacity=".82"/>`;
      g+=`<rect x="${X(i)-bw/2}" y="${Y(org+ads)}" width="${bw}" height="${Math.max(Y(org)-Y(org+ads),0)}" fill="${SE}" opacity=".82"/>`;
      g+=`<text x="${X(i)}" y="${Y(t.total)-5}" fill="${IK}" font-size="9.5" text-anchor="middle">${VN.format(Math.round(t.total))}</text>`;
      // tuần mà kênh tự báo vượt cửa hàng: cột vẽ hết là phần mua, đánh dấu để khỏi đọc
      // thành "tự nhiên bằng 0"
      if(t.clamp) g+=`<text x="${X(i)}" y="${Y(0)+11}" fill="${SE}" font-size="9" text-anchor="middle">tự nhiên ?</text>`;
    }
    if(((opsW[t.w]||[]).length+(obsW[t.w]||[]).length))
      g+=`<path d="M${X(i)-4} ${pt-9} L${X(i)+4} ${pt-9} L${X(i)} ${pt-3} Z" fill="${SE}"/>`;
  });
  const pts=T.map((t,i)=>t.total?[i,(t.total-(t.organic||0))/t.total*100]:null).filter(Boolean);
  if(pts.length>1)
    g+=`<path d="${pts.map(([i,z],k)=>(k?'L':'M')+X(i)+' '+YS(z)).join(' ')}" fill="none" stroke="${SE}" stroke-width="1.4" stroke-dasharray="4 3"/>`;
  const cells=T.map((t,i)=>{
    const items=(opsW[t.w]||[]).concat(obsW[t.w]||[]);
    if(!items.length) return '';
    const list=items.slice(0,5).map(a=>`<li><span class="num">${a.date}</span> ${a.face} — ${a.short}</li>`).join('');
    return `<div class="ovcell" data-i="${i}" style="position:absolute;top:0;bottom:0;width:${100/T.length}%;left:${i*100/T.length}%">
      <div class="tip" style="left:8px;top:6px"><b>tuần ${t.w.split('-')[1]}</b><ul>${list}</ul></div></div>`;
  }).join('');
  host.innerHTML=`<div class="lg"><i style="background:${UP}"></i>Organic User (số dư)
      <i style="background:${SE};margin-left:14px"></i>Paid User (kênh tự báo)
      <i style="height:0;border-top:1.4px dashed ${SE};margin-left:14px"></i>Paid Share (trục phải)</div>
    <div class="tipwrap">
      <svg viewBox="0 0 ${w} ${h}" style="width:100%;height:auto;overflow:visible">${g}</svg>${cells}</div>`;
  host.querySelectorAll('.ovcell').forEach(c=>{
    const tip=c.querySelector('.tip');
    c.onmouseenter=()=>{tip.style.display='block'};
    c.onmouseleave=()=>{tip.style.display='none'};
  });
  const nomeas=T.filter(t=>t.total==null).length, ncl=T.filter(t=>t.clamp).length;
  note.innerHTML='Cột = Total User, chia hai nửa. Đường gạch = Paid Share (trục phải).'
    + (nomeas?` <b>${nomeas} tuần chưa đo được phần tự nhiên</b> nên không có cột — KHÔNG phải bằng 0.`:'')
    + (ncl?` <b>${ncl} tuần</b> có kênh tự báo vượt số cửa hàng (đánh dấu “tự nhiên ?”): cột đó đọc như toàn bộ là phần mua, phần tự nhiên không tách được.`:'')
    + ' ▼ = tuần có thao tác hoặc quan sát, trỏ chuột vào cột để xem.';
}

/* 3. Bảng số — hai bảng (liền kỳ, cùng kỳ), mỗi chỉ số đúng hai cột */
function ovTable(){
  const x=ovCur(), host=document.getElementById('ovTbl');
  document.getElementById('ovCap').textContent =
    x.state!=='ok'?'':'Total User chia theo nguồn — mỗi chỉ số một cột số và một cột chênh';
  if(x.state!=='ok'){host.innerHTML='';return;}
  const head=b=>`<thead><tr>
      <th rowspan="2">Source</th>
      <th class="grp" colspan="2">User</th>
      <th class="grp" colspan="2">Share</th>
      <th class="grp" colspan="2">Spend (VND)</th>
      <th class="grp" colspan="2">Cost per User (VND)</th>
    </tr><tr>
      <th class="grp">Tuần này</th><th>Δ ${b}</th>
      <th class="grp">Tuần này</th><th>Δ pp</th>
      <th class="grp">Tuần này</th><th>Δ ${b}</th>
      <th class="grp">Tuần này</th><th>Δ ${b}</th>
    </tr></thead>`;
  const DQT=x.days||{};
  const line=(lab,uC,uB,shC,shB,spC,spB,isTot,tag,mode)=>{
    const cpC=(spC!=null&&uC)?spC/uC:null, cpB=(spB!=null&&uB)?spB/uB:null;
    const dU=dD(uC,DQT.cur,uB,DQT[mode]);
    return `<tr class="${isTot?'tot':''}">
      <td>${lab}${tag||''}</td>
      <td class="grp big">${uC==null?'—':n0(uC)}</td>
      <td class="d ${cl(dU)}">${uB?p1(dU):'—'}</td>
      <td class="grp">${shC==null?'—':shC.toFixed(1).replace('.',',')+'%'}</td>
      <td class="d ${cl(shC!=null&&shB!=null?shC-shB:null)}">${shC!=null&&shB!=null?pp(shC-shB):'—'}</td>
      <td class="grp">${spC?fmt(spC):'<span class="muted">—</span>'}</td>
      <td class="d ${cl(spB?-dD(spC,DQT.cur,spB,DQT[mode]):null)}">${spB?p1(dD(spC,DQT.cur,spB,DQT[mode])):'—'}</td>
      <td class="grp">${cpC==null?'<span class="muted">—</span>':fmt(cpC)}</td>
      <td class="d ${cl(cpB?-dl(cpC,cpB):null)}">${cpB?p1(dl(cpC,cpB)):'—'}</td>
    </tr>`;
  };
  function body(mode){
    const g=o=>o==null?null:o[mode];
    const T=x.total,O=x.organic,SP=x.spend;
    const shOf=(val,per)=>{const tt=T[per]; return (val==null||!tt)?null:val/tt*100;};
    let out=line(`Total User — ${M.products[S.p]} · ${STORE[S.s]} · ${ctry(S.c)}`,
      T.cur,g(T),T.cur?100:null,g(T)?100:null,SP.cur,g(SP),true,'',mode);
    const kd=KIND[x.organic_kind]||KIND.residual;
    out+=line('Organic User',O.cur,g(O),shOf(O.cur,'cur'),shOf(g(O),mode),null,null,false,
      ` <span class="flag" title="${kd[1]}">${kd[0]}</span>`
      + (x.organic_unreadable?' <span class="flag w" title="Kênh tự báo vượt số cửa hàng nên số dư ra âm — để trống, KHÔNG phải bằng 0">không đọc được</span>':''),mode);
    const dTot=(x.days||{}).cur;
    (x.channels||[]).forEach(c=>{
      const dCh=(c.days||{}).cur;
      // bản pull của kênh ngắn hơn tuần → phần mua thiếu, số dư tự nhiên phồng lên
      const short=(dCh!=null&&dTot&&dCh<dTot)
        ? ` <span class="flag w" title="Bản pull của kênh này ngắn hơn tuần báo cáo nên phần mua thiếu, và phần tự nhiên (số dư) cao hơn thực tế">${dCh}/${dTot} ngày</span>` : '';
      const conv=(c.currency&&c.currency!=='VND')
        ? ` <span class="flag" title="Đơn vị gốc ${c.currency}, đã quy đổi để cộng được với kênh khác">quy đổi từ ${c.currency}</span>` : '';
      out+=line(c.channel,c.install.cur,c.install[mode],
        shOf(c.install.cur,'cur'),shOf(c.install[mode],mode),
        c.spend.cur,c.spend[mode],false,conv+short,mode);
    });
    return out;
  }
  const f2=z=>z.split('-').reverse().join('/');
  const blk=(mode,title,sub)=>{
    const noBase=x.total[mode]==null;
    return `<div class="blk"><h3>${title} <span class="muted" style="text-transform:none;letter-spacing:0;font-weight:400">${sub}</span></h3>
      ${noBase?'<div class="note">Kỳ này không có số tự nhiên nên không có User tổng để so — ô chênh lệch để trống. KHÔNG lấy 0 làm số tự nhiên.</div>':''}
      <div class="tw"><table>${head(mode==='pop'?'tuần trước':'cùng kỳ')}<tbody>${body(mode)}</tbody></table></div></div>`;
  };
  host.innerHTML=blk('pop','So liền kỳ',`tuần ${f2(M.pop[0]).slice(0,5)} – ${f2(M.pop[1]).slice(0,5)}`)
    + blk('yoy','So cùng kỳ năm trước',`tuần ${f2(M.yoy[0]).slice(0,5)} – ${f2(M.yoy[1])}`);
}

/* 3b. Cộng hưởng hay lấn nhau — RA CỜ + phép thử, không phán nhân quả */
function ovCross(){
  const x=ovCur(), host=document.getElementById('ovCross');
  if(x.state!=='ok'){host.innerHTML='';return;}
  const TH=OVTH.split_move||10;
  const QUAD={
    cong_huong:['Cộng hưởng','Hai nửa cùng lên. Trong tuần này quảng cáo không lấy chỗ của phần tự nhiên.',
      'Giữ nguyên cấu hình và xem tuần sau có lặp lại; lặp được thì đây là chỗ đáng tăng chi.'],
    nghi_lan:['Nghi lấn nhau','Phần mua lên trong khi phần tự nhiên xuống — CÓ THỂ quảng cáo đang mua lại chính người vốn sẽ tự tìm đến.',
      'Tắt nhóm chiến dịch nhắm đúng tên thương hiệu 48 giờ, rồi đo phần tự nhiên của cùng lát trong 7 ngày sau và so với 7 ngày trước. Tự nhiên bù lại gần hết phần mua đã tắt = đúng là lấn.'],
    tu_nhien_bu:['Tự nhiên bù lại','Giảm phần mua mà tự nhiên lên — phần mua trước đó có thể trùng với nhu cầu tự có.',
      'Giữ mức chi thấp thêm một tuần để xem tự nhiên có giữ được, trước khi kết luận cắt được hẳn.'],
    cung_giam:['Cùng giảm','Hai nửa cùng xuống nên đây KHÔNG phải chuyện lấn nhau — nguyên nhân nằm ngoài cách chia ngân sách.',
      'Đi tìm nguyên nhân dùng chung: mùa vụ, thay đổi gian hàng, thay đổi sản phẩm, động thái đối thủ. Bắt đầu từ bảng thao tác ngay dưới.'],
    mot_nua:['Một nửa dịch','Đúng MỘT nửa vượt ngưỡng, nửa kia gần như đứng yên — chưa phải cộng hưởng cũng chưa phải lấn nhau, nhưng cũng không phải "không có gì".',
      `Xác định nửa nào dịch rồi kiểm đúng nửa đó: nửa mua dịch → soi thao tác trên kênh; nửa tự nhiên dịch → soi nguồn của cửa hàng và thao tác gian hàng. Ngưỡng đang dùng là ±${TH}%.`],
    khong_ro:['Chưa thành hình','Cả hai nửa đều dịch dưới ngưỡng.',
      `Chưa cần làm gì; ngưỡng để coi là một hướng là ±${TH}% cho ít nhất một nửa.`]
  };
  if(!x.quad){
    const why = x.organic_unreadable
      ? 'số dư tự nhiên của lát này không đọc được (kênh tự báo vượt số cửa hàng)'
      : (!(x.ads&&x.ads.cur) ? 'không chạy quảng cáo trong kỳ'
                             : 'chưa có kỳ liền trước đủ số ở cả hai nửa');
    host.innerHTML=`<div class="note">Không xét được cộng hưởng / lấn nhau: ${why}.</div>`;
    return;
  }
  const q=QUAD[x.quad.code]||QUAD.khong_ro;
  const sb=x.quad.small_base
    ? `<p class="sub">Nền của nửa tự nhiên rất nhỏ (${n0(x.quad.org_pop)} → ${n0(x.quad.org_cur)} user) nên mức phần trăm ở trên nhảy mạnh mà không nói được điều gì — cả hai số đều nằm trong sai số quy công của kênh. Đọc con số tuyệt đối, đừng đọc phần trăm; và mục này KHÔNG gắn cờ cho lát như vậy.</p>`
    : '';
  const dTotHere=(x.total&&x.total.pop)?dl(x.total.cur,x.total.pop):null;
  // Hướng đối trọng RẺ NHẤT và sát nhất cho ô "nghi lấn nhau": khi phần tự nhiên là SỐ DƯ
  // (tổng − mua), hai trục nghịch nhau theo định nghĩa, nên cửa sổ quy công của kênh nới ra
  // là đủ để tạo ra đúng hình ảnh "mua lên, tự nhiên xuống" mà không có hành vi nào đổi.
  const alt=(x.quad.code==='nghi_lan'&&x.organic_kind!=='measured')
    ? `<p class="sub"><b>Hướng đối trọng:</b> phần tự nhiên của lát này là <b>số dư</b> (tổng trừ phần mua), nên nếu kênh nới cửa sổ quy công thì phần mua tăng và số dư tụt một cách máy móc — không cần hành vi nào đổi. Phân biệt bằng Δ của <b>User tổng</b> (${dTotHere==null?'—':p1(dTotHere)}): tổng đứng yên trong khi hai nửa đổi chỗ nghiêng về quy công, tổng cùng đổi nghiêng về hành vi thật.</p>`
    : '';
  host.innerHTML=`<div class="top"><span class="cl">${q[0]}</span></div>
    <p>Phần trả phí <b>${p1(x.quad.d_ads)}</b>, phần tự nhiên <b>${p1(x.quad.d_org)}</b>, User tổng <b>${dTotHere==null?'—':p1(dTotHere)}</b> so tuần trước. ${q[1]}</p>
    ${sb}
    <p><b>Cách kiểm:</b> ${q[2]}</p>
    ${alt}
    <p class="sub">Một tuần chênh lệch là tương quan, không phải nhân quả — mục này ra cờ để đi kiểm, không kết luận.</p>`;
}

/* 3c. Thao tác của cả hai mặt trên một dòng thời gian */
function ovActs(){
  const host=document.getElementById('ovActs');
  const ops=ovFaceItems(true), obs=ovFaceItems(false);
  const tbl=(rows,cols)=>`<div class="tw"><table>
    <thead><tr>${cols.map(c=>`<th>${c}</th>`).join('')}</tr></thead>
    <tbody>${rows.map(a=>`<tr><td>${a.date}</td><td>${a.face}</td>
      <td style="white-space:normal;max-width:34ch;text-align:left">${a.short}</td>
      <td style="white-space:normal;max-width:30ch;text-align:left" class="muted">${a.src||''}</td></tr>`).join('')}
    </tbody></table></div>`;
  host.innerHTML = ops.length
    ? tbl(ops.slice(0,8),['Ngày','Mặt','Thao tác','Nguồn bản ghi'])
      + (ops.length>8?`<p class="sub">${ops.length} thao tác trong cửa sổ 8 tuần, hiện 8 cái gần nhất.</p>`:'')
    : '<div class="note">Chưa có bản ghi cài đặt nào cho lát này trong kỳ. Đây là phát biểu về <b>nguồn nhật ký</b>, không phải về việc đã làm.</div>';
  /* khối riêng, luôn hiện — hai mặt gộp lại mà vẫn không có quan sát nào thì nói ra */
  document.getElementById('ovObs').innerHTML =
    `<p class="sub">Suy từ chỉ số, KHÔNG phải hành động của mình.</p>`
    + (obs.length
        ? tbl(obs.slice(0,5),['Ngày','Mặt','Quan sát','Suy từ'])
          + (obs.length>5?`<p class="sub">${obs.length} quan sát trong cửa sổ 8 tuần, hiện 5 cái gần nhất.</p>`:'')
        : '<div class="note">Không có quan sát nào được ghi nhận cho lát này trong kỳ.</div>');
}

function goOv(){ovSummary();ovTable();ovCross();ovActs();ovChart();}

function goPaid(){pSummary();pTable();pActs();pHypo();pChart();}

const SUBJ={ov:'Tổng quan UA',aso:'ASO',paid:'Paid Ads'};
const ANAL={ov:'Claude · ua-leader',aso:'Claude · ua-aso-specialist',paid:'Claude · ua-paid-ads-specialist'};
function go(){
  bar();
  ['ov','aso','paid'].forEach(k=>
    document.getElementById('view-'+k).classList.toggle('hide',S.tab!==k));
  document.getElementById('hSubject').textContent = SUBJ[S.tab];
  document.getElementById('hAn').textContent = ANAL[S.tab];
  renderSources();
  if(S.tab==='ov') goOv();
  else if(S.tab==='aso'){summary();table();acts();hypo();chart();}
  else goPaid();
}
const SRC_PAID=M.sources_paid||[];
const RESTATED=M.restated||[];
/* Cửa hàng CHỐT LẠI số của những ngày đã qua trong bản xuất "ongoing", nên dựng lại
   một tuần cũ có thể ra số khác bản in trước. Nếu lần dựng này đọc phiên bản nguồn
   khác lần trước, nói ra ngay tại phần Nguồn dữ liệu — đừng để người đọc tự phát hiện. */
function restatedLine(){
  if(!RESTATED.length) return '';
  const list=RESTATED.slice(0,4).map(r=>{
    const a=r.den_ngay_truoc||'—', b=r.den_ngay_sau||'—';
    return `${r.file.split('/').pop()} (đến ngày ${a} → ${b})`;}).join(' · ');
  return `<li style="color:var(--down)"><b>Số đã được chốt lại:</b> ${RESTATED.length} bản xuất`
    + ` đổi nội dung so với lần dựng trước — ${list}`
    + (RESTATED.length>4?` · và ${RESTATED.length-4} bản khác`:'')
    + `. Bản in này dùng số mới nhất; bản in trước của cùng tuần có thể lệch.</li>`;
}
/* Hai loại dòng nguồn, KHÔNG được lẫn: dòng ĐO ĐƯỢC từ chính dữ liệu đã đọc (mốc
   ngày là số thật) và dòng GHI CHÚ do người viết (cách đọc nguồn). Trộn vào một danh
   sách phẳng thì hai mốc ngày khác nhau đứng cạnh nhau mà người đọc không biết tin
   dòng nào — đúng chuyện đã xảy ra: dòng người viết ghi mốc cũ hơn dữ liệu 15 ngày. */
function srcList(all, nAuto){
  const auto=all.slice(0,nAuto), man=all.slice(nAuto);
  return auto.map(x=>`<li>${x}</li>`).join('')
    + (man.length
        ? `<li class="muted" style="list-style:none;margin:6px 0 2px;font-size:11.5px;`
          + `text-transform:uppercase;letter-spacing:.06em">Ghi chú cách đọc nguồn (người viết)</li>`
          + man.map(x=>`<li class="muted">${x}</li>`).join('')
        : '');
}
/* DANH SÁCH THỊ TRƯỜNG là một PHÉP CẮT, phải nói ra mình cắt gì.
   `markets_meta` được lắp vào payload từ đầu mà không chỗ nào in: người đọc không biết
   danh sách 12 thị trường chỉ phủ 79,5% lượt cài, còn 180 nước gộp trong rổ "Khác"
   (20,5%), và không biết có nước NGOÀI danh sách dịch mạnh hơn nhiều nước ĐANG hiện
   (kỳ 01–07/08/2026: HK +203, KZ +155). Luật chọn là theo QUY MÔ, còn báo cáo tuần đọc
   THAY ĐỔI — hai chuyện khác nhau, nên phần bị cắt phải hiện thành chữ. */
function marketScopeLine(){
  const mm=M.markets_meta||{};
  if(!mm.named||!mm.named.length) return '';
  const mv=(mm.movers_outside||[]).slice(0,6)
    .map(z=>`${ctry(z[0])} ${sg(z[1])}`).join(' · ');
  return `<li style="color:var(--seal)"><b>Phạm vi thị trường:</b> ${mm.named.length} thị trường được liệt kê`
    + (mm.share_named_pct!=null?` phủ ${mm.share_named_pct.toFixed(1).replace('.',',')}% lượt cài`:'')
    + (mm.n_countries_other?`; ${mm.n_countries_other} nước còn lại gộp trong rổ “Khác” (${(mm.share_other_pct||0).toFixed(1).replace('.',',')}%)`:'')
    + `. Danh sách chọn theo QUY MÔ (${mm.rule||'—'}), không theo mức dịch chuyển`
    + (mv?`, nên có nước NGOÀI danh sách dịch đáng kể mà không xem được: ${mv}`:'')
    + '.</li>';
}
function renderSources(){
  const host=document.getElementById('hSrc');
  if(!host) return;   // khối "Nguồn dữ liệu" đã bỏ khỏi header theo yêu cầu Leader MKT
  const nA=(M.sources_auto||{});
  if(S.tab==='ov'){
    // Tab này ghép hai nửa nên nguồn là hợp của hai danh sách, cộng thêm cách tính
    // (người đọc phải thấy User tổng ở store này được dựng từ đâu).
    host.innerHTML=srcList(OV_SRC, nA.ov||0)
      +`<li style="color:var(--seal)">Hai store đi hai hướng ngược nhau: <b>Google Play</b> cho TỔNG (lượt cài trên thiết bị, đã gồm quảng cáo — cột đếm theo thiết bị mới so được với kênh quảng cáo, cột đếm theo tài khoản Google nhỏ hơn vì dồn nhiều máy của một người) nên phần tự nhiên = tổng − lượt cài các kênh tự báo (là SỐ DƯ); <b>App Store</b> cho TỰ NHIÊN trực tiếp (bốn nguồn của cửa hàng, quảng cáo Apple nằm ngoài) nên tổng = tự nhiên + lượt cài các kênh tự báo.</li>`
      +`<li style="color:var(--seal)">Không trừ gì khỏi số của Apple: bản pull qua API đã ở mức tự nhiên, trừ nữa là trừ hai lần (đã có tiền lệ ra số âm ở thị trường chi quảng cáo nhiều).</li>`
      +`<li style="color:var(--seal)">Tiền trong tab này đã quy về một đơn vị để cộng được giữa các kênh${FX.cur?` (tỷ giá kỳ này ${VN.format(Math.round(FX.cur))} VND cho 1 USD)`:''}; tab Paid Ads giữ đơn vị gốc từng kênh.</li>`
      +marketScopeLine()+restatedLine();
    return;
  }
  if(S.tab==='paid'){
    host.innerHTML=srcList(SRC_PAID, nA.paid||0)
      +`<li style="color:var(--seal)">Chỉ tính chiến dịch mục tiêu lượt cài; chiến dịch engagement / traffic / chuyển đổi web (branding) không nằm trong báo cáo này.</li>`
      +`<li style="color:var(--seal)">Mỗi kênh giữ đơn vị tiền gốc và đọc riêng — không quy đổi tỷ giá, không cộng gộp, không so kênh này với kênh khác.</li>`
      +marketScopeLine()+restatedLine();
  }else{
    host.innerHTML=srcList(M.sources, nA.aso||0)
      +(M.floor_note?`<li style="color:var(--seal)">${M.floor_note}</li>`:'')
      +marketScopeLine()+restatedLine();
  }
}
function head(){
  const f=s=>s.split('-').reverse().join('/');
  document.getElementById('hRange').textContent=`— Time Range: ${f(M.cur[0])} – ${f(M.cur[1])}`;
  document.getElementById('hReq').textContent=M.requested_by;
  document.getElementById('hAn').textContent=M.analyst;
  document.getElementById('hDate').textContent=M.report_date;
  renderSources();
  document.getElementById('foot').innerHTML=
    `So sánh: liền kỳ = ${f(M.pop[0])}–${f(M.pop[1])} · cùng kỳ = ${f(M.yoy[0])}–${f(M.yoy[1])} (${YOY_BASIS}${M.mode==='range'?', chưa căn theo thứ trong tuần':''}).
     Bản xuất của store trễ và không đồng bộ giữa các loại báo cáo, không mặc định “tới hôm nay”.`;
}
head(); go();
</script>
"""

def main(argv=None):
    ap = argparse.ArgumentParser(description="Dựng bản báo cáo tuần UA (một trang HTML)")
    ap.add_argument("--week", default=None, help="tuần ISO, vd 2026-W28")
    ap.add_argument("--dir", default=None, help="thư mục tuần (mặc định Portfolio/Reports/UA/weekly/<tuần>)")
    a = ap.parse_args(argv)
    P = Period.from_iso_week(a.week) if a.week else Period.latest_complete()
    week_dir = Path(a.dir) if a.dir else (REPORT_DIR / P.label)
    nt = load_notes(P.label)
    DATA = assemble(week_dir, nt, P)
    out = week_dir / "weekly-ua-report.html"
    page = (HTML.replace("__VIEW_OV__", view_html("ov"))
                .replace("__VIEW_ASO__", view_html("aso"))
                .replace("__VIEW_PAID__", view_html("paid"))
                .replace("__DATA__", json.dumps(DATA, ensure_ascii=False)))
    out.write_text(page, encoding="utf-8")
    ok = sum(1 for v in (DATA["slices"] or {}).values() if v.get("state") == "ok")
    okp = sum(1 for v in (DATA["paid"] or {}).values() if v.get("state") == "ok")
    print(f"Ghi {out} | {out.stat().st_size:,} bytes | {ok} lát ASO · {okp} lát Paid có số"
          .replace(",", "."))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
