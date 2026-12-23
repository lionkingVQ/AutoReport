#!/usr/bin/env python3
"""Sinh dashboard Google Ads MA dạng HTML self-contained."""
import argparse
import csv
import datetime as dt
import html
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import project_field_or_none  # noqa: E402
from product import file_prefix, focus, raw_dir, reports_dir  # noqa: E402

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
# Mã dự án lấy từ registry (trước đây gõ cứng ở đây → dashboard của sản phẩm khác lọc
# theo mã sai mà không crash).
PROJECT = focus()
DATA_DIR = raw_dir("UA", "Paid Ads", "Google Ads", code=PROJECT)
DEFAULT_OUT = reports_dir("Visual", code=PROJECT) / "google-ads-dashboard.html"
START_DATE = "2025-01-01"


class _LazyAccount:
    """Tài khoản Google Ads, phân giải LÚC DÙNG (không lúc import) — cùng thứ tự với
    `google_ads_pull.product_accounts`: `google_ads_customer_id`, rồi `google_ads_accounts`.

    Trước đây `project_field("google_ads_customer_id")` ở cấp module làm script chết ngay khi
    nạp với mọi sản phẩm chỉ khai `google_ads_accounts`. Dashboard dựng từ MỘT file của MỘT
    tài khoản, nên sản phẩm chạy nhiều tài khoản phải truyền --csv (báo lỗi rõ, không chọn bừa).
    """

    _value = None

    def __str__(self):
        if self._value is None:
            own = project_field_or_none("google_ads_customer_id", PROJECT)
            accts = [str(a).replace("-", "") for a in (project_field_or_none("google_ads_accounts", PROJECT) or [])]
            if own:
                self._value = str(own).replace("-", "")
            elif len(accts) == 1:
                self._value = accts[0]
            elif accts:
                raise SystemExit(
                    f"Sản phẩm {PROJECT} chạy trên {len(accts)} tài khoản Google Ads ({', '.join(accts)}); "
                    "dashboard hiện dựng từ một file của một tài khoản — truyền --csv <file> để chọn rõ."
                )
            else:
                raise SystemExit(
                    f"Sản phẩm {PROJECT} chưa khai `google_ads_customer_id` (hoặc `google_ads_accounts`) "
                    "trong config/projects.json — khai trước, hoặc truyền --csv <file>."
                )
        return self._value

    def __format__(self, spec):
        return format(str(self), spec)


ACCOUNT = _LazyAccount()


def resolve_path(value):
    p = Path(value)
    return p if p.is_absolute() else ROOT / p


PRESETS = ("adgroup_network_daily", "adgroup_daily")


def _window_of(name, preset):
    """Cửa sổ ngày đọc từ TÊN file, và chỉ nhận khi NGAY SAU mã sản phẩm là NGÀY.

    Ràng buộc "ngay sau mã sản phẩm là ngày" mới là thứ loại được lát cắt theo thị trường:
    tên dạng `<mã sản phẩm>_JP_<từ>_<đến>` vẫn khớp mẫu ghim mã sản phẩm, nhưng nó chỉ có
    số của một thị trường.
    """
    m = re.match(rf"^google_ads_{re.escape(preset)}_{re.escape(str(ACCOUNT))}_"
                 rf"{re.escape(PROJECT)}_(\d{{4}}-\d{{2}}-\d{{2}})_(\d{{4}}-\d{{2}}-\d{{2}})\.csv$",
                 name)
    return (m.group(1), m.group(2)) if m else None


def latest_csv():
    """Bản pull PHỦ ĐƯỢC cả sản phẩm, chọn TẤT ĐỊNH — không xếp theo giờ sửa file.

    VÌ SAO KHÔNG DÙNG GIỜ SỬA FILE. `git pull` / `git checkout` đặt lại giờ sửa theo thứ tự
    ghi ra đĩa, nên bản cũ (`sorted(..., key=st_mtime)`) chọn file nào là tuỳ máy và tuỳ lần
    checkout. Đo 26/08/2026 trên chính thư mục này: cùng một lượt checkout, họ
    `campaign_daily` cho thứ tự mtime tăng dần theo tên, và luật cũ chọn một lát 7 ngày của
    MỘT thị trường. Ở họ `adgroup_network_daily` hôm nay luật cũ chọn đúng bản rộng, nhưng
    chỉ nhờ thứ tự chữ cái; kéo lại một lát thị trường là dashboard tụt từ ~19 tháng toàn sản
    phẩm xuống 30 ngày một thị trường mà vẫn render bình thường (đã tái lập). Cùng bẫy đã ghi
    luật cấm ở `scripts/ua_weekly/common.py` (`name_window`) và cùng sự cố ở
    `scripts/clean_paid_ads.py` (chi tiêu tụt ~1,9 tỷ → 31,7 triệu, không báo lỗi).

    BỐN RÀNG BUỘC:
      1. ghim MÃ TÀI KHOẢN — thư mục đang trộn file của tài khoản quảng cáo khác, và file của
         tài khoản đó có lúc là file mới nhất thư mục;
      2. ghim MÃ SẢN PHẨM, và ngay sau mã sản phẩm phải là NGÀY — loại lát cắt theo thị
         trường lẫn nhóm `__other-apps_` (nhóm ngoài danh mục sản phẩm, ở cấp danh mục);
      3. chỉ nhận bản bắt đầu từ `START_DATE` trở về trước — giữ dashboard luôn là bản đầy
         đủ, không bao giờ dựng từ một cửa sổ ngắn dù cửa sổ đó mới hơn;
      4. xếp theo `(độ dài cửa sổ, ngày cuối, giờ sửa)` — giờ sửa CHỈ là khoá phá hoà cuối
         cùng khi hai bản trùng cả cửa sổ lẫn ngày cuối; bỏ hẳn nó thì thứ tự rơi về thứ tự
         hệ tệp, cũng không tất định.

    Không có bản nào phủ đủ thì BÁO LỖI kèm danh sách file đã loại — tuyệt đối không lùi về
    lát thị trường để "cho chạy", vì đó chính là cách con số sai lọt ra dưới đúng tiêu đề.
    """
    bo = []
    for preset in PRESETS:
        hop_le = []
        # Quét RỘNG rồi để `_window_of()` loại, vì nó ghim CẢ mã sản phẩm LẪN ràng buộc
        # "ngay sau mã là NGÀY"; ghim mã ngay ở glob thì file sai khuôn bị bỏ IM LẶNG
        # thay vì được kể tên trong danh sách loại ở dưới.
        for p in DATA_DIR.glob(f"google_ads_{preset}_*.csv"):  # agnostic-ok: mã ghim ở _window_of()
            win = _window_of(p.name, preset)
            if not win:
                bo.append(f"{p.name} — không phải bản đầy đủ của {PROJECT}·{ACCOUNT}")
                continue
            if win[0] > START_DATE:
                bo.append(f"{p.name} — chỉ bắt đầu từ {win[0]}, sau mốc {START_DATE}")
                continue
            span = (dt.date.fromisoformat(win[1]) - dt.date.fromisoformat(win[0])).days
            hop_le.append((span, win[1], p.stat().st_mtime, p))
        if hop_le:
            return max(hop_le, key=lambda x: x[:3])[3]
    hint = "\n  ".join(sorted(bo)[:12]) or "(thư mục không có file nào khớp họ tên này)"
    raise SystemExit(
        f"Không có bản pull Google Ads nào phủ đủ sản phẩm {PROJECT} trên tài khoản {ACCOUNT} "
        f"trong {DATA_DIR}.\nCần một file dạng "
        f"google_ads_{PRESETS[0]}_{ACCOUNT}_{PROJECT}_<từ>_<đến>.csv bắt đầu từ "
        f"{START_DATE} trở về trước.\nĐã loại {len(bo)} file:\n  {hint}"
    )


def run_refresh():
    today = dt.date.today().isoformat()
    cmd = [
        sys.executable,
        str(ROOT / "scripts" / "google_ads_pull.py"),
        "--preset",
        "adgroup_network_daily",
        "--account",
        str(ACCOUNT),
        "--start",
        START_DATE,
        "--end",
        today,
        "--project",
        PROJECT,
    ]
    print("Refresh data:", " ".join(str(x) for x in cmd), flush=True)
    subprocess.run(cmd, cwd=ROOT, check=True)


def pick_col(fieldnames, *candidates):
    for name in candidates:
        if name in fieldnames:
            return name
    return ""


def to_float(value):
    if value is None:
        return 0.0
    s = str(value).strip().replace(",", "")
    if not s:
        return 0.0
    try:
        return float(s)
    except ValueError:
        return 0.0


def clean_dim(value, fallback):
    s = str(value or "").strip()
    return s if s else fallback


def sort_networks(values):
    order = {
        "SEARCH": 0,
        "SEARCH_PARTNERS": 1,
        "CONTENT": 2,
        "YOUTUBE": 3,
        "MIXED": 98,
        "UNKNOWN": 99,
    }
    return sorted(values, key=lambda x: (order.get(x, 50), x))


def load_fact(csv_path):
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        date_col = pick_col(fields, "segments.date")
        market_col = pick_col(fields, "camp_country")
        network_col = pick_col(fields, "segments.adNetworkType", "segments.ad_network_type")
        campaign_col = pick_col(fields, "campaign.name")
        adgroup_col = pick_col(fields, "adGroup.name", "ad_group.name")
        impr_col = pick_col(fields, "metrics.impressions")
        click_col = pick_col(fields, "metrics.clicks")
        cost_col = pick_col(fields, "metrics.costMicros", "metrics.cost_micros")
        conv_col = pick_col(fields, "metrics.conversions")

        required = {
            "segments.date": date_col,
            "campaign.name": campaign_col,
            "adGroup.name": adgroup_col,
            "metrics.impressions": impr_col,
            "metrics.clicks": click_col,
            "metrics.costMicros": cost_col,
            "metrics.conversions": conv_col,
        }
        missing = [label for label, col in required.items() if not col]
        if missing:
            raise SystemExit(f"CSV thiếu cột bắt buộc: {', '.join(missing)}")

        agg = defaultdict(lambda: [0, 0, 0.0, 0.0])
        raw_rows = 0
        skipped_rows = 0
        raw_cost_total = 0.0

        for row in reader:
            raw_rows += 1
            date = clean_dim(row.get(date_col), "")
            if not date:
                skipped_rows += 1
                continue
            market = clean_dim(row.get(market_col), "UNKNOWN") if market_col else "UNKNOWN"
            if network_col:
                network = clean_dim(row.get(network_col), "UNKNOWN")
            else:
                network = "MIXED"
            campaign = clean_dim(row.get(campaign_col), "(Không rõ campaign)")
            adgroup = clean_dim(row.get(adgroup_col), "(Không rõ ad group)")
            impressions = int(round(to_float(row.get(impr_col))))
            clicks = int(round(to_float(row.get(click_col))))
            cost = to_float(row.get(cost_col))
            conversions = to_float(row.get(conv_col))
            raw_cost_total += cost

            if cost == 0 and impressions == 0 and clicks == 0:
                skipped_rows += 1
                continue

            key = (date, market, network, campaign, adgroup)
            slot = agg[key]
            slot[0] += impressions
            slot[1] += clicks
            slot[2] += cost
            slot[3] += conversions

    if not agg:
        raise SystemExit("Không có fact row hợp lệ sau khi lọc dòng rác.")

    campaign_spend = defaultdict(float)
    adgroup_spend = defaultdict(float)
    for (_, _, _, campaign, adgroup), values in agg.items():
        campaign_spend[campaign] += values[2]
        adgroup_spend[adgroup] += values[2]

    dates = sorted({k[0] for k in agg})
    markets = sorted({k[1] for k in agg})
    networks = sort_networks({k[2] for k in agg})
    campaigns = sorted({k[3] for k in agg}, key=lambda x: (-campaign_spend[x], x.lower()))
    adgroups = sorted({k[4] for k in agg}, key=lambda x: (-adgroup_spend[x], x.lower()))

    date_i = {v: i for i, v in enumerate(dates)}
    market_i = {v: i for i, v in enumerate(markets)}
    network_i = {v: i for i, v in enumerate(networks)}
    campaign_i = {v: i for i, v in enumerate(campaigns)}
    adgroup_i = {v: i for i, v in enumerate(adgroups)}

    rows = []
    total_cost = 0.0
    total_conv = 0.0
    total_impr = 0
    total_clicks = 0
    for key, values in sorted(agg.items()):
        date, market, network, campaign, adgroup = key
        impressions, clicks, cost, conversions = values
        total_cost += cost
        total_conv += conversions
        total_impr += impressions
        total_clicks += clicks
        rows.append(
            [
                date_i[date],
                market_i[market],
                network_i[network],
                campaign_i[campaign],
                adgroup_i[adgroup],
                impressions,
                clicks,
                round(cost, 2),
                round(conversions, 4),
            ]
        )

    return {
        "d": dates,
        "m": markets,
        "n": networks,
        "c": campaigns,
        "a": adgroups,
        "r": rows,
        "meta": {
            "source": str(csv_path.relative_to(ROOT)).replace("\\", "/"),
            "dataStart": dates[0],
            "dataEnd": dates[-1],
            "rawRows": raw_rows,
            "factRows": len(rows),
            "skippedRows": skipped_rows,
            "totalCost": round(total_cost, 2),
            "rawCostTotal": round(raw_cost_total, 2),
            "totalConversions": round(total_conv, 4),
            "totalClicks": total_clicks,
            "totalImpressions": total_impr,
            "buildTime": dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "networkMode": "adgroup_network_daily" if any(x != "MIXED" for x in networks) else "adgroup_daily",
        },
    }


def json_for_script(payload):
    raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return raw.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")


def build_html(payload):
    meta = payload["meta"]
    source = meta["source"]
    source_href = quote(source, safe="/")
    source_text = html.escape(source)
    build_time = html.escape(meta["buildTime"])
    period = html.escape(f"{meta['dataStart']} → {meta['dataEnd']}")
    data_json = json_for_script(payload)

    template = r"""<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mazii Google Ads Dashboard</title>
  <style>
    :root {
      --bg: #ffffff;
      --panel: #f6f8fb;
      --ink: #1B1B1A;
      --muted: #667085;
      --hairline: #d9e2ef;
      --primary: #1371E2;
      --primary-soft: #e7f1fc;
      --red: #D9362A;
      --yellow: #FFB700;
      --green: #31CC66;
      --blue-dark: #0b54c0;
      --shadow: 0 18px 48px rgba(19, 113, 226, .10);
      --radius: 8px;
      --font: Montserrat, "Segoe UI", Arial, sans-serif;
      --mono: "Cascadia Mono", "SFMono-Regular", Consolas, monospace;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: var(--font);
      line-height: 1.45;
    }
    button, input { font: inherit; }
    .shell {
      width: min(1440px, calc(100% - 48px));
      margin: 0 auto;
    }
    .hero {
      padding: 34px 0 22px;
      border-bottom: 1px solid var(--hairline);
    }
    .brand-row {
      display: flex;
      align-items: center;
      gap: 12px;
      color: var(--primary);
      font-weight: 800;
      letter-spacing: .08em;
      font-size: 13px;
    }
    .brand-mark {
      width: 34px;
      height: 34px;
      border-radius: 8px;
      display: inline-grid;
      place-items: center;
      color: #ffffff;
      background: var(--primary);
      font-weight: 800;
      letter-spacing: 0;
      box-shadow: 0 12px 30px rgba(19, 113, 226, .24);
    }
    h1 {
      margin: 24px 0 10px;
      font-size: clamp(42px, 5vw, 76px);
      line-height: 1;
      letter-spacing: 0;
      max-width: 980px;
    }
    .lead {
      color: var(--muted);
      font-size: 18px;
      max-width: 760px;
      margin: 0 0 18px;
    }
    .meta-line {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      align-items: center;
      color: var(--muted);
      font-size: 12px;
    }
    .meta-line a { color: var(--primary); text-decoration: none; }
    .meta-line a:hover { text-decoration: underline; }
    .dot { color: #a8b3c4; }
    .filters {
      margin: 20px 0 18px;
      padding: 16px;
      background: var(--panel);
      border: 1px solid var(--hairline);
      border-radius: var(--radius);
      display: grid;
      grid-template-columns: 150px 150px minmax(150px, 1fr) minmax(150px, 1fr) minmax(210px, 1.4fr) auto;
      gap: 12px;
      align-items: end;
    }
    .field label, .field-title {
      display: block;
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
      margin: 0 0 6px;
    }
    input[type="date"], input[type="search"] {
      width: 100%;
      height: 40px;
      border: 1px solid var(--hairline);
      border-radius: 6px;
      background: #ffffff;
      color: var(--ink);
      padding: 0 10px;
    }
    details.multi {
      position: relative;
    }
    details.multi summary {
      height: 40px;
      border: 1px solid var(--hairline);
      border-radius: 6px;
      background: #ffffff;
      list-style: none;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 10px;
      color: var(--ink);
      font-size: 13px;
      gap: 8px;
    }
    details.multi summary::-webkit-details-marker { display: none; }
    .count {
      color: var(--primary);
      font-family: var(--mono);
      font-size: 12px;
      white-space: nowrap;
    }
    .menu {
      position: absolute;
      z-index: 20;
      top: calc(100% + 6px);
      left: 0;
      min-width: 100%;
      width: max-content;
      max-width: min(520px, calc(100vw - 64px));
      max-height: 330px;
      overflow: auto;
      padding: 10px;
      border: 1px solid var(--hairline);
      border-radius: 8px;
      background: #ffffff;
      box-shadow: var(--shadow);
    }
    .menu-search { margin-bottom: 8px; }
    .check-grid {
      display: grid;
      gap: 6px;
    }
    .check-grid.compact {
      grid-template-columns: repeat(2, minmax(150px, 1fr));
    }
    .check {
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 6px 8px;
      border-radius: 6px;
      color: var(--ink);
      font-size: 13px;
      white-space: nowrap;
    }
    .check:hover { background: var(--primary-soft); }
    .check input { accent-color: var(--primary); }
    .reset {
      height: 40px;
      border: 1px solid var(--primary);
      border-radius: 6px;
      color: #ffffff;
      background: var(--primary);
      padding: 0 14px;
      cursor: pointer;
      font-weight: 700;
      white-space: nowrap;
    }
    .reset:hover { background: var(--blue-dark); }
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
      margin: 18px 0;
    }
    .kpi-card {
      border: 1px solid var(--hairline);
      border-radius: var(--radius);
      padding: 18px;
      background: #ffffff;
      min-height: 128px;
    }
    .kpi-label {
      color: var(--muted);
      font-size: 12px;
      font-weight: 800;
      letter-spacing: .04em;
      margin-bottom: 10px;
    }
    .kpi-value {
      font-family: var(--mono);
      font-size: clamp(28px, 3vw, 42px);
      line-height: 1;
      font-weight: 700;
      font-variant-numeric: tabular-nums;
    }
    .kpi-sub {
      margin-top: 12px;
      color: var(--muted);
      font-size: 13px;
      font-variant-numeric: tabular-nums;
    }
    .grid-two {
      display: grid;
      grid-template-columns: minmax(0, 1.2fr) minmax(360px, .8fr);
      gap: 16px;
      align-items: start;
    }
    .grid-two > * { min-width: 0; }
    .panel {
      border: 1px solid var(--hairline);
      border-radius: var(--radius);
      background: #ffffff;
      padding: 18px;
      margin-bottom: 16px;
      min-width: 0;
    }
    .panel-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      margin-bottom: 12px;
    }
    .panel-title {
      margin: 0;
      font-size: 19px;
      line-height: 1.25;
    }
    .panel-note {
      margin: 4px 0 0;
      color: var(--muted);
      font-size: 13px;
    }
    .toggle {
      display: inline-flex;
      border: 1px solid var(--hairline);
      border-radius: 7px;
      overflow: hidden;
      background: #ffffff;
      flex: 0 0 auto;
    }
    .toggle button {
      border: 0;
      border-right: 1px solid var(--hairline);
      background: transparent;
      color: var(--muted);
      height: 34px;
      padding: 0 12px;
      cursor: pointer;
      font-weight: 700;
      font-size: 13px;
    }
    .toggle button:last-child { border-right: 0; }
    .toggle button.active {
      color: #ffffff;
      background: var(--primary);
    }
    .chart-wrap {
      position: relative;
      height: 390px;
    }
    canvas {
      width: 100%;
      height: 100%;
      display: block;
    }
    .stack-scroll {
      overflow-x: auto;
      overflow-y: hidden;
      padding-bottom: 4px;
    }
    #stackCanvas {
      min-width: 100%;
      height: 430px;
    }
    .tooltip {
      position: fixed;
      z-index: 50;
      pointer-events: none;
      display: none;
      max-width: 280px;
      padding: 10px 12px;
      background: #1B1B1A;
      color: #ffffff;
      border-radius: 6px;
      font-size: 12px;
      box-shadow: 0 18px 44px rgba(0, 0, 0, .22);
    }
    .tooltip strong {
      display: block;
      margin-bottom: 4px;
      font-size: 13px;
    }
    .table-tools {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 14px;
      margin-bottom: 10px;
    }
    .table-tools input { max-width: 420px; }
    .row-count {
      color: var(--muted);
      font-family: var(--mono);
      font-size: 12px;
      white-space: nowrap;
    }
    .table-box {
      overflow: auto;
      border: 1px solid var(--hairline);
      border-radius: 8px;
      max-height: 620px;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      min-width: 980px;
      background: #ffffff;
    }
    th, td {
      padding: 11px 12px;
      border-bottom: 1px solid var(--hairline);
      text-align: right;
      font-size: 13px;
      vertical-align: top;
    }
    th {
      position: sticky;
      top: 0;
      z-index: 5;
      background: #ffffff;
      color: var(--muted);
      font-size: 12px;
      cursor: pointer;
      user-select: none;
      white-space: nowrap;
    }
    th:first-child, th:nth-child(2), td:first-child, td:nth-child(2) {
      text-align: left;
    }
    td {
      font-variant-numeric: tabular-nums;
    }
    td.name {
      max-width: 320px;
      color: var(--ink);
      font-weight: 650;
    }
    td.campaign {
      max-width: 280px;
      color: var(--muted);
    }
    .empty {
      padding: 30px;
      color: var(--muted);
      text-align: center;
    }
    .footer {
      color: var(--muted);
      font-size: 12px;
      padding: 20px 0 36px;
      border-top: 1px solid var(--hairline);
      margin-top: 18px;
    }
    .reveal {
      opacity: 0;
      transform: translateY(10px);
      transition: opacity .42s ease, transform .42s ease, border-color .2s ease;
    }
    .reveal.in {
      opacity: 1;
      transform: translateY(0);
    }
    @media (max-width: 1180px) {
      .filters {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
      .grid-two {
        grid-template-columns: 1fr;
      }
    }
    @media (max-width: 760px) {
      .shell { width: min(100% - 28px, 1440px); }
      .filters, .kpi-grid { grid-template-columns: 1fr; }
      .panel-head, .table-tools { flex-direction: column; align-items: stretch; }
      .chart-wrap { height: 340px; }
      h1 { font-size: 40px; }
    }
  </style>
</head>
<body>
  <header class="hero shell">
    <div class="brand-row"><div class="brand-mark">あ</div><span>MAZII · GOOGLE ADS</span></div>
    <h1>Google Ads MA Dashboard</h1>
    <p class="lead">Theo dõi spend, CPI, CTR, CVR và cấu trúc ad group theo market, network, campaign trong account Mazii.</p>
    <div class="meta-line">
      <span>Nguồn: <a href="__SOURCE_HREF__">__SOURCE_TEXT__</a></span>
      <span class="dot">•</span><span>Khoảng ngày data: __PERIOD__</span>
      <span class="dot">•</span><span>Build: __BUILD_TIME__</span>
      <span class="dot">•</span><span>CPI = Cost/Conversions (theo conversion Google Ads tracking, có thể gồm first_open/in-app tuỳ campaign)</span>
    </div>
  </header>

  <main class="shell">
    <section class="filters reveal" aria-label="Bộ lọc">
      <div class="field">
        <label for="fromDate">Từ ngày</label>
        <input id="fromDate" type="date">
      </div>
      <div class="field">
        <label for="toDate">Đến ngày</label>
        <input id="toDate" type="date">
      </div>
      <div class="field">
        <span class="field-title">Market</span>
        <details class="multi" id="marketDetails">
          <summary>Market <span class="count" id="marketCount"></span></summary>
          <div class="menu"><div class="check-grid compact" id="marketOptions"></div></div>
        </details>
      </div>
      <div class="field">
        <span class="field-title">Network</span>
        <details class="multi" id="networkDetails">
          <summary>Network <span class="count" id="networkCount"></span></summary>
          <div class="menu"><div class="check-grid" id="networkOptions"></div></div>
        </details>
      </div>
      <div class="field">
        <span class="field-title">Campaign</span>
        <details class="multi" id="campaignDetails">
          <summary>Campaign <span class="count" id="campaignCount"></span></summary>
          <div class="menu">
            <input class="menu-search" id="campaignMenuSearch" type="search" placeholder="Tìm campaign...">
            <div class="check-grid" id="campaignOptions"></div>
          </div>
        </details>
      </div>
      <button class="reset" id="resetFilters" type="button">Reset filter</button>
    </section>

    <section class="kpi-grid reveal" aria-label="KPI">
      <article class="kpi-card"><div class="kpi-label">Total Spend</div><div class="kpi-value" id="kpiSpend">0</div><div class="kpi-sub" id="kpiSpendSub">Conversions: 0</div></article>
      <article class="kpi-card"><div class="kpi-label">CPI</div><div class="kpi-value" id="kpiCpi">0</div><div class="kpi-sub" id="kpiCpiSub">Conversions: 0</div></article>
      <article class="kpi-card"><div class="kpi-label">CTR</div><div class="kpi-value" id="kpiCtr">0%</div><div class="kpi-sub" id="kpiCtrSub">Clicks / Impressions</div></article>
      <article class="kpi-card"><div class="kpi-label">CVR</div><div class="kpi-value" id="kpiCvr">0%</div><div class="kpi-sub" id="kpiCvrSub">Conversions / Clicks</div></article>
    </section>

    <section class="grid-two">
      <article class="panel reveal">
        <div class="panel-head">
          <div>
            <h2 class="panel-title">Daily spend và hiệu quả</h2>
            <p class="panel-note">Spend là cột; đường overlay đổi giữa CPI, CTR, CVR.</p>
          </div>
          <div class="toggle" id="metricToggle" aria-label="Chọn chỉ số overlay">
            <button type="button" data-metric="CPI" class="active">CPI</button>
            <button type="button" data-metric="CTR">CTR</button>
            <button type="button" data-metric="CVR">CVR</button>
          </div>
        </div>
        <div class="chart-wrap"><canvas id="dailyCanvas"></canvas></div>
      </article>

      <article class="panel reveal">
        <div class="panel-head">
          <div>
            <h2 class="panel-title">Spend mix ad group</h2>
            <p class="panel-note">Mỗi campaign chuẩn hoá 100%; ad group dưới 3% được gộp thành “Khác”.</p>
          </div>
        </div>
        <div class="stack-scroll"><canvas id="stackCanvas"></canvas></div>
      </article>
    </section>

    <section class="panel reveal">
      <div class="panel-head">
        <div>
          <h2 class="panel-title">Bảng Ad Group</h2>
          <p class="panel-note">Gộp theo ad group và campaign cha trên tập đang lọc. Click header để sort.</p>
        </div>
      </div>
      <div class="table-tools">
        <input id="tableSearch" type="search" placeholder="Tìm ad group hoặc campaign...">
        <span class="row-count" id="tableCount"></span>
      </div>
      <div class="table-box">
        <table>
          <thead>
            <tr>
              <th data-sort="adgroup">Ad Group</th>
              <th data-sort="campaign">Campaign</th>
              <th data-sort="spend">Spend</th>
              <th data-sort="impr">Impr</th>
              <th data-sort="clicks">Clicks</th>
              <th data-sort="conv">Conv</th>
              <th data-sort="cpi">CPI</th>
              <th data-sort="ctr">CTR</th>
              <th data-sort="cvr">CVR</th>
            </tr>
          </thead>
          <tbody id="adgroupBody"></tbody>
        </table>
      </div>
    </section>
  </main>

  <footer class="footer shell">
    <div>Generated offline by <code>scripts/build_google_ads_dashboard.py</code>. Data rows: <span id="footerRows"></span>.</div>
  </footer>

  <div class="tooltip" id="tooltip"></div>

  <script>
    const DASH_DATA = __DATA_JSON__;
    const palette = ['#1371E2','#3b89e7','#76adee','#FFB700','#31CC66','#D9362A','#A252D5','#FF9BCB','#0b54c0','#54d580','#98261d','#b38000'];
    const state = {
      from: '',
      to: '',
      markets: new Set(),
      networks: new Set(),
      campaigns: new Set(),
      overlay: 'CPI',
      sortKey: 'spend',
      sortDir: 'desc',
      tableQuery: '',
      campaignQuery: ''
    };
    const els = {};

    function $(id) { return document.getElementById(id); }
    function fmtVnd(x) { return Math.round(x || 0).toLocaleString('vi-VN') + ' VND'; }
    function fmtNum(x, digits = 0) { return (x || 0).toLocaleString('vi-VN', { maximumFractionDigits: digits }); }
    function fmtPct(x) { return isFinite(x) ? (x * 100).toLocaleString('vi-VN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + '%' : '—'; }
    function fmtMetric(metric, value) {
      if (!isFinite(value)) return '—';
      return metric === 'CPI' ? fmtVnd(value) : fmtPct(value);
    }
    function shortMoney(x) {
      if (!isFinite(x)) return '0';
      const abs = Math.abs(x);
      if (abs >= 1e9) return (x / 1e9).toLocaleString('vi-VN', { maximumFractionDigits: 1 }) + 'B';
      if (abs >= 1e6) return (x / 1e6).toLocaleString('vi-VN', { maximumFractionDigits: 1 }) + 'M';
      if (abs >= 1e3) return (x / 1e3).toLocaleString('vi-VN', { maximumFractionDigits: 0 }) + 'K';
      return Math.round(x).toLocaleString('vi-VN');
    }
    function escapeHtml(s) {
      return String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    }
    function dateMinusDays(iso, days) {
      const parts = iso.split('-').map(Number);
      const d = new Date(Date.UTC(parts[0], parts[1] - 1, parts[2]));
      d.setUTCDate(d.getUTCDate() - days);
      return d.toISOString().slice(0, 10);
    }
    function resetState() {
      state.to = DASH_DATA.d[DASH_DATA.d.length - 1];
      state.from = dateMinusDays(state.to, 29);
      if (state.from < DASH_DATA.d[0]) state.from = DASH_DATA.d[0];
      state.markets = new Set(DASH_DATA.m.map((_, i) => i));
      state.networks = new Set(DASH_DATA.n.map((_, i) => i));
      state.campaigns = new Set(DASH_DATA.c.map((_, i) => i));
      state.tableQuery = '';
      state.campaignQuery = '';
      state.sortKey = 'spend';
      state.sortDir = 'desc';
      $('fromDate').value = state.from;
      $('toDate').value = state.to;
      $('tableSearch').value = '';
      $('campaignMenuSearch').value = '';
    }
    function checkboxList(container, items, selected, key, query = '') {
      const q = query.trim().toLowerCase();
      container.innerHTML = '';
      items.forEach((name, i) => {
        if (q && !name.toLowerCase().includes(q)) return;
        const label = document.createElement('label');
        label.className = 'check';
        label.innerHTML = `<input type="checkbox" value="${i}" ${selected.has(i) ? 'checked' : ''}> <span>${escapeHtml(name)}</span>`;
        label.querySelector('input').addEventListener('change', (ev) => {
          const value = Number(ev.target.value);
          state[key][ev.target.checked ? 'add' : 'delete'](value);
          updateCounts();
          update();
        });
        container.appendChild(label);
      });
      if (!container.children.length) container.innerHTML = '<div class="empty">Không có kết quả</div>';
    }
    function renderFilters() {
      checkboxList($('marketOptions'), DASH_DATA.m, state.markets, 'markets');
      checkboxList($('networkOptions'), DASH_DATA.n, state.networks, 'networks');
      checkboxList($('campaignOptions'), DASH_DATA.c, state.campaigns, 'campaigns', state.campaignQuery);
      updateCounts();
    }
    function updateCounts() {
      $('marketCount').textContent = `${state.markets.size}/${DASH_DATA.m.length}`;
      $('networkCount').textContent = `${state.networks.size}/${DASH_DATA.n.length}`;
      $('campaignCount').textContent = `${state.campaigns.size}/${DASH_DATA.c.length}`;
    }
    function filteredRows() {
      const from = state.from || DASH_DATA.d[0];
      const to = state.to || DASH_DATA.d[DASH_DATA.d.length - 1];
      return DASH_DATA.r.filter(row => {
        const date = DASH_DATA.d[row[0]];
        return date >= from && date <= to &&
          state.markets.has(row[1]) &&
          state.networks.has(row[2]) &&
          state.campaigns.has(row[3]);
      });
    }
    function aggregate(rows) {
      const total = { spend: 0, impr: 0, clicks: 0, conv: 0 };
      for (const r of rows) {
        total.impr += r[5];
        total.clicks += r[6];
        total.spend += r[7];
        total.conv += r[8];
      }
      total.cpi = total.conv ? total.spend / total.conv : NaN;
      total.ctr = total.impr ? total.clicks / total.impr : NaN;
      total.cvr = total.clicks ? total.conv / total.clicks : NaN;
      return total;
    }
    function renderKpis(total) {
      $('kpiSpend').textContent = fmtVnd(total.spend);
      $('kpiSpendSub').textContent = `Conversions: ${fmtNum(total.conv, 2)}`;
      $('kpiCpi').textContent = fmtMetric('CPI', total.cpi);
      $('kpiCpiSub').textContent = `Conversions: ${fmtNum(total.conv, 2)}`;
      $('kpiCtr').textContent = fmtMetric('CTR', total.ctr);
      $('kpiCtrSub').textContent = `${fmtNum(total.clicks)} clicks / ${fmtNum(total.impr)} impr`;
      $('kpiCvr').textContent = fmtMetric('CVR', total.cvr);
      $('kpiCvrSub').textContent = `${fmtNum(total.conv, 2)} conv / ${fmtNum(total.clicks)} clicks`;
    }
    function prepareDaily(rows) {
      const map = new Map();
      for (const r of rows) {
        const date = DASH_DATA.d[r[0]];
        if (!map.has(date)) map.set(date, { date, spend: 0, impr: 0, clicks: 0, conv: 0 });
        const x = map.get(date);
        x.impr += r[5];
        x.clicks += r[6];
        x.spend += r[7];
        x.conv += r[8];
      }
      return Array.from(map.values()).sort((a, b) => a.date.localeCompare(b.date)).map(x => {
        x.CPI = x.conv ? x.spend / x.conv : NaN;
        x.CTR = x.impr ? x.clicks / x.impr : NaN;
        x.CVR = x.clicks ? x.conv / x.clicks : NaN;
        return x;
      });
    }
    function fitCanvas(canvas, minWidth = 0) {
      const parent = canvas.parentElement;
      canvas.style.width = minWidth ? 'auto' : '100%';
      const parentW = parent.getBoundingClientRect().width || parent.clientWidth || 600;
      const cssW = Math.max(minWidth, parentW);
      const cssH = parent.clientHeight || Number(canvas.getAttribute('height')) || 360;
      const dpr = window.devicePixelRatio || 1;
      canvas.style.width = minWidth ? cssW + 'px' : '100%';
      canvas.style.height = cssH + 'px';
      canvas.width = Math.round(cssW * dpr);
      canvas.height = Math.round(cssH * dpr);
      const ctx = canvas.getContext('2d');
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      return { ctx, w: cssW, h: cssH };
    }
    function drawAxes(ctx, area, yLabels, y2Labels) {
      ctx.strokeStyle = '#d9e2ef';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(area.l, area.t);
      ctx.lineTo(area.l, area.b);
      ctx.lineTo(area.r, area.b);
      ctx.stroke();
      ctx.fillStyle = '#667085';
      ctx.font = '11px "Cascadia Mono", Consolas, monospace';
      ctx.textBaseline = 'middle';
      yLabels.forEach(item => {
        const y = area.b - item.p * (area.b - area.t);
        ctx.fillText(item.text, 4, y);
      });
      ctx.textAlign = 'right';
      y2Labels.forEach(item => {
        const y = area.b - item.p * (area.b - area.t);
        ctx.fillText(item.text, area.r + 54, y);
      });
      ctx.textAlign = 'left';
    }
    function renderDailyChart(rows) {
      const canvas = $('dailyCanvas');
      const { ctx, w, h } = fitCanvas(canvas);
      ctx.clearRect(0, 0, w, h);
      const daily = prepareDaily(rows);
      const area = { l: 54, r: w - 64, t: 22, b: h - 58 };
      if (!daily.length) {
        ctx.fillStyle = '#667085';
        ctx.fillText('Không có data cho bộ lọc hiện tại', 24, 48);
        canvas._points = [];
        return;
      }
      const maxSpend = Math.max(...daily.map(d => d.spend), 1);
      const metric = state.overlay;
      const vals = daily.map(d => d[metric]).filter(Number.isFinite);
      const maxMetric = Math.max(...vals, metric === 'CPI' ? 1 : .01);
      const yLabels = [0, .5, 1].map(p => ({ p, text: shortMoney(maxSpend * p) }));
      const y2Labels = [0, .5, 1].map(p => ({ p, text: fmtMetric(metric, maxMetric * p).replace(' VND', '') }));
      drawAxes(ctx, area, yLabels, y2Labels);

      const span = Math.max(daily.length, 1);
      const step = (area.r - area.l) / span;
      const barW = Math.max(2, Math.min(18, step * .62));
      const points = [];
      daily.forEach((d, i) => {
        const x = area.l + i * step + step / 2;
        const bh = (d.spend / maxSpend) * (area.b - area.t);
        ctx.fillStyle = 'rgba(19, 113, 226, .68)';
        ctx.fillRect(x - barW / 2, area.b - bh, barW, bh);
        const v = d[metric];
        const y = Number.isFinite(v) ? area.b - (v / maxMetric) * (area.b - area.t) : NaN;
        points.push({ x, y, d });
      });

      ctx.strokeStyle = metric === 'CPI' ? '#D9362A' : (metric === 'CTR' ? '#31CC66' : '#FFB700');
      ctx.lineWidth = 2.5;
      ctx.lineJoin = 'round';
      ctx.lineCap = 'round';
      ctx.beginPath();
      let started = false;
      points.forEach(p => {
        if (!Number.isFinite(p.y)) return;
        if (!started) { ctx.moveTo(p.x, p.y); started = true; }
        else ctx.lineTo(p.x, p.y);
      });
      ctx.stroke();

      const every = Math.max(1, Math.ceil(daily.length / 8));
      ctx.fillStyle = '#667085';
      ctx.font = '11px "Cascadia Mono", Consolas, monospace';
      ctx.textAlign = 'center';
      daily.forEach((d, i) => {
        if (i % every && i !== daily.length - 1) return;
        const x = area.l + i * step + step / 2;
        ctx.fillText(d.date.slice(5), x, area.b + 24);
      });
      ctx.textAlign = 'left';
      canvas._points = points;
      canvas.onmousemove = (ev) => {
        const rect = canvas.getBoundingClientRect();
        const x = ev.clientX - rect.left;
        let best = null, dist = Infinity;
        for (const p of points) {
          const d = Math.abs(p.x - x);
          if (d < dist) { best = p; dist = d; }
        }
        if (!best || dist > Math.max(16, step / 2)) return hideTip();
        showTip(ev.clientX, ev.clientY, `<strong>${best.d.date}</strong>Spend: ${fmtVnd(best.d.spend)}<br>${metric}: ${fmtMetric(metric, best.d[metric])}<br>Conv: ${fmtNum(best.d.conv, 2)} · Clicks: ${fmtNum(best.d.clicks)}`);
      };
      canvas.onmouseleave = hideTip;
    }
    function hashColor(name) {
      let h = 0;
      for (let i = 0; i < name.length; i++) h = (h * 31 + name.charCodeAt(i)) | 0;
      return palette[Math.abs(h) % palette.length];
    }
    function stackData(rows) {
      const cmap = new Map();
      for (const r of rows) {
        const ci = r[3], ai = r[4], spend = r[7];
        if (spend <= 0) continue;
        if (!cmap.has(ci)) cmap.set(ci, { ci, spend: 0, ads: new Map() });
        const c = cmap.get(ci);
        c.spend += spend;
        c.ads.set(ai, (c.ads.get(ai) || 0) + spend);
      }
      return Array.from(cmap.values()).filter(c => c.spend > 0).sort((a, b) => b.spend - a.spend).map(c => {
        const big = [];
        let other = 0;
        Array.from(c.ads.entries()).sort((a, b) => b[1] - a[1]).forEach(([ai, spend]) => {
          const share = spend / c.spend;
          if (share < .03) other += spend;
          else big.push({ ai, name: DASH_DATA.a[ai], spend, share });
        });
        if (other > 0) big.push({ ai: -1, name: 'Khác', spend: other, share: other / c.spend });
        return { ci: c.ci, name: DASH_DATA.c[c.ci], spend: c.spend, items: big };
      });
    }
    function renderStackChart(rows) {
      const cols = stackData(rows);
      const minW = Math.max(360, cols.length * 72 + 110);
      const canvas = $('stackCanvas');
      const { ctx, w, h } = fitCanvas(canvas, minW);
      ctx.clearRect(0, 0, w, h);
      const area = { l: 42, r: w - 18, t: 18, b: h - 92 };
      ctx.strokeStyle = '#d9e2ef';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(area.l, area.t);
      ctx.lineTo(area.l, area.b);
      ctx.lineTo(area.r, area.b);
      ctx.stroke();
      ctx.fillStyle = '#667085';
      ctx.font = '11px "Cascadia Mono", Consolas, monospace';
      ctx.fillText('100%', 4, area.t + 4);
      ctx.fillText('50%', 10, area.t + (area.b - area.t) / 2);
      ctx.fillText('0%', 16, area.b);
      if (!cols.length) {
        ctx.fillText('Không có campaign spend > 0', area.l + 20, area.t + 30);
        canvas._segments = [];
        return;
      }
      const gap = 24;
      const barW = 38;
      const step = 72;
      const segments = [];
      cols.forEach((col, idx) => {
        const x = area.l + idx * step + gap;
        let y = area.b;
        col.items.forEach(item => {
          const segH = item.share * (area.b - area.t);
          const color = item.name === 'Khác' ? '#a8b3c4' : hashColor(item.name);
          ctx.fillStyle = color;
          ctx.fillRect(x, y - segH, barW, segH);
          segments.push({ x, y: y - segH, w: barW, h: segH, item, col });
          y -= segH;
        });
        ctx.fillStyle = '#667085';
        ctx.save();
        ctx.translate(x + barW / 2, area.b + 12);
        ctx.rotate(-Math.PI / 4);
        const label = col.name.length > 24 ? col.name.slice(0, 22) + '…' : col.name;
        ctx.fillText(label, 0, 0);
        ctx.restore();
      });
      canvas._segments = segments;
      canvas.onmousemove = (ev) => {
        const rect = canvas.getBoundingClientRect();
        const x = ev.clientX - rect.left;
        const y = ev.clientY - rect.top;
        const seg = segments.find(s => x >= s.x && x <= s.x + s.w && y >= s.y && y <= s.y + s.h);
        if (!seg) return hideTip();
        showTip(ev.clientX, ev.clientY, `<strong>${escapeHtml(seg.col.name)}</strong>${escapeHtml(seg.item.name)}<br>${fmtPct(seg.item.share)} · ${fmtVnd(seg.item.spend)}`);
      };
      canvas.onmouseleave = hideTip;
    }
    function prepareTable(rows) {
      const map = new Map();
      for (const r of rows) {
        const key = r[3] + '|' + r[4];
        if (!map.has(key)) map.set(key, { campaign: DASH_DATA.c[r[3]], adgroup: DASH_DATA.a[r[4]], spend: 0, impr: 0, clicks: 0, conv: 0 });
        const x = map.get(key);
        x.impr += r[5];
        x.clicks += r[6];
        x.spend += r[7];
        x.conv += r[8];
      }
      let arr = Array.from(map.values()).map(x => {
        x.cpi = x.conv ? x.spend / x.conv : Infinity;
        x.ctr = x.impr ? x.clicks / x.impr : 0;
        x.cvr = x.clicks ? x.conv / x.clicks : 0;
        return x;
      });
      const q = state.tableQuery.trim().toLowerCase();
      if (q) arr = arr.filter(x => x.adgroup.toLowerCase().includes(q) || x.campaign.toLowerCase().includes(q));
      const dir = state.sortDir === 'asc' ? 1 : -1;
      arr.sort((a, b) => {
        const k = state.sortKey;
        let av = a[k], bv = b[k];
        if (typeof av === 'string') return av.localeCompare(bv, 'vi') * dir;
        if (!isFinite(av)) av = Number.MAX_SAFE_INTEGER;
        if (!isFinite(bv)) bv = Number.MAX_SAFE_INTEGER;
        return (av - bv) * dir;
      });
      return arr;
    }
    function renderTable(rows) {
      const arr = prepareTable(rows);
      $('tableCount').textContent = `${fmtNum(arr.length)} ad group`;
      const body = $('adgroupBody');
      if (!arr.length) {
        body.innerHTML = '<tr><td class="empty" colspan="9">Không có data cho bộ lọc hiện tại</td></tr>';
        return;
      }
      body.innerHTML = arr.map(x => `
        <tr>
          <td class="name">${escapeHtml(x.adgroup)}</td>
          <td class="campaign">${escapeHtml(x.campaign)}</td>
          <td>${fmtVnd(x.spend)}</td>
          <td>${fmtNum(x.impr)}</td>
          <td>${fmtNum(x.clicks)}</td>
          <td>${fmtNum(x.conv, 2)}</td>
          <td>${isFinite(x.cpi) ? fmtVnd(x.cpi) : '—'}</td>
          <td>${fmtPct(x.ctr)}</td>
          <td>${fmtPct(x.cvr)}</td>
        </tr>
      `).join('');
    }
    function showTip(x, y, html) {
      const tip = $('tooltip');
      tip.innerHTML = html;
      tip.style.display = 'block';
      const pad = 14;
      const left = Math.min(window.innerWidth - tip.offsetWidth - pad, x + pad);
      const top = Math.min(window.innerHeight - tip.offsetHeight - pad, y + pad);
      tip.style.left = left + 'px';
      tip.style.top = top + 'px';
    }
    function hideTip() { $('tooltip').style.display = 'none'; }
    function update() {
      const rows = filteredRows();
      const total = aggregate(rows);
      renderKpis(total);
      renderDailyChart(rows);
      renderStackChart(rows);
      renderTable(rows);
    }
    function wire() {
      $('fromDate').addEventListener('change', ev => { state.from = ev.target.value || DASH_DATA.d[0]; update(); });
      $('toDate').addEventListener('change', ev => { state.to = ev.target.value || DASH_DATA.d[DASH_DATA.d.length - 1]; update(); });
      $('resetFilters').addEventListener('click', () => { resetState(); renderFilters(); update(); });
      $('campaignMenuSearch').addEventListener('input', ev => {
        state.campaignQuery = ev.target.value;
        checkboxList($('campaignOptions'), DASH_DATA.c, state.campaigns, 'campaigns', state.campaignQuery);
      });
      $('tableSearch').addEventListener('input', ev => { state.tableQuery = ev.target.value; update(); });
      document.querySelectorAll('#metricToggle button').forEach(btn => {
        btn.addEventListener('click', () => {
          state.overlay = btn.dataset.metric;
          document.querySelectorAll('#metricToggle button').forEach(b => b.classList.toggle('active', b === btn));
          update();
        });
      });
      document.querySelectorAll('th[data-sort]').forEach(th => {
        th.addEventListener('click', () => {
          const key = th.dataset.sort;
          if (state.sortKey === key) state.sortDir = state.sortDir === 'asc' ? 'desc' : 'asc';
          else { state.sortKey = key; state.sortDir = key === 'adgroup' || key === 'campaign' ? 'asc' : 'desc'; }
          update();
        });
      });
      window.addEventListener('resize', () => update());
      document.addEventListener('click', ev => {
        document.querySelectorAll('details.multi[open]').forEach(d => {
          if (!d.contains(ev.target)) d.removeAttribute('open');
        });
      });
    }
    function initReveal() {
      const io = new IntersectionObserver(entries => {
        entries.forEach(entry => {
          if (entry.isIntersecting) entry.target.classList.add('in');
        });
      }, { threshold: .12 });
      document.querySelectorAll('.reveal').forEach((el, i) => {
        el.style.transitionDelay = `${Math.min(i * 60, 240)}ms`;
        io.observe(el);
      });
    }
    function init() {
      $('footerRows').textContent = `${fmtNum(DASH_DATA.meta.factRows)} fact rows từ ${fmtNum(DASH_DATA.meta.rawRows)} CSV rows`;
      resetState();
      renderFilters();
      wire();
      update();
      initReveal();
    }
    init();
  </script>
</body>
</html>
"""
    return (
        template.replace("__SOURCE_HREF__", source_href)
        .replace("__SOURCE_TEXT__", source_text)
        .replace("__PERIOD__", period)
        .replace("__BUILD_TIME__", build_time)
        .replace("__DATA_JSON__", data_json)
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--csv", help="Path CSV Google Ads adgroup_network_daily/adgroup_daily.")
    ap.add_argument("--out", help="Path HTML output.")
    ap.add_argument("--refresh", action="store_true", help="Pull lại data adgroup_network_daily trước khi build.")
    args = ap.parse_args()

    if args.refresh:
        run_refresh()

    csv_path = resolve_path(args.csv) if args.csv else latest_csv()
    out_path = resolve_path(args.out) if args.out else DEFAULT_OUT
    payload = load_fact(csv_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    html_text = build_html(payload)
    out_path.write_text(html_text, encoding="utf-8")
    size = out_path.stat().st_size
    meta = payload["meta"]

    print(f"OK build dashboard: {out_path.relative_to(ROOT)}")
    print(f"Nguồn CSV: {csv_path.relative_to(ROOT)}")
    print(f"HTML size: {size:,} bytes")
    print(f"Fact rows: {meta['factRows']:,} (raw CSV rows: {meta['rawRows']:,}, skipped: {meta['skippedRows']:,})")
    print(f"Data range: {meta['dataStart']} -> {meta['dataEnd']}")
    print(f"Tổng Spend từ fact rows: {meta['totalCost']:,.0f} VND")
    print(f"Tổng Conversions từ fact rows: {meta['totalConversions']:,.2f}")
    print(f"Tổng cost trực tiếp từ CSV thô: {meta['rawCostTotal']:,.0f} VND")
    print(f"Cost fact/raw khớp: {'YES' if round(meta['totalCost'], 2) == round(meta['rawCostTotal'], 2) else 'NO'}")
    print(f"Markets: {', '.join(payload['m'])}")
    print(f"Networks: {', '.join(payload['n'])}")


if __name__ == "__main__":
    main()
