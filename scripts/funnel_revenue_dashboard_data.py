#!/usr/bin/env python3
"""Dữ liệu cho dashboard "phễu first_open → thanh toán nối với User · Số đơn · Doanh thu · ARPPU".

Đọc kho đệm GA4 (`Raw Data/GA4/_cache/slim_*.csv.gz`, có cột `device_category`) và Business Metrics
theo nước × platform (`Raw Data/Business Metrics/By Country/*_busMetrics_byCountryPlatform_daily_*.csv`),
rồi ghi MỘT file JSON nhỏ để nhúng vào trang HTML. Không gọi mạng, không chạy truy vấn.

Hai cơ sở đo KHÔNG trộn:
  * PHỄU (GA4)  = cohort user MỚI có first_open trong kỳ; mỗi bước chỉ tính user đã đi qua đủ và
                  ĐÚNG THỨ TỰ các bước trước (dung sai 1 giây giữa hai event cùng lượt mở app).
                  Cắt được theo market × platform × device.
  * TIỀN (BM)   = mọi đơn trong kỳ: User tổng (= User Ads + User Organic, cộng theo ngày), Số đơn, Doanh thu, ARPPU.
                  Cắt được theo market × platform, KHÔNG tách device. ARPPU = (Re − Admob) / Số đơn
                  (`leader-mkt/references/business-metrics-analytic-v2.md`), tính lại từ TỔNG.

Dùng:
    python scripts/funnel_revenue_dashboard_data.py --product AA --start 2026-09-22 --end 2026-09-28 \\
        --markets SG=Singapore,GB,CA,US,AU --out "products/AA/Reports/Visual/_data/funnel_revenue.json"
"""
from __future__ import annotations

import argparse
import csv
import glob
import gzip
import json
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import raw_dir  # noqa: E402
from registry import market, normalize_market  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]

# Phễu chính + phễu phụ. Tên event lấy từ config/ga4_funnels.json (đã có trong kho đệm).
MAIN_STEPS = ["first_open", "obd_scr_view", "obd_complete_click",
              "paywall_scr_view", "paywall_upgrade_click", "paywall_payment_complete"]
SIDE_STEPS = ["first_open", "color_fm_scr_view", "gallery_scr_view"]
ALL_EVENTS = set(MAIN_STEPS) | set(SIDE_STEPS)
ORDER_TOLERANCE_US = 1_000_000          # 1 giây tính bằng micro-giây (event_timestamp của GA4)
OTHER = "OTHER"
PLATFORMS = {"ios": "ios", "android": "android"}
DEVICES = {"mobile": "phone", "tablet": "tablet"}


def parse_markets(spec: str) -> dict[str, str]:
    """'SG=Singapore,GB,US' → {mã: tên nước chữ thường như GA4}. Mã không có '=' thì tra registry."""
    out: dict[str, str] = {}
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "=" in part:
            code, name = part.split("=", 1)
            out[code.strip().upper()] = name.strip().lower()
        else:
            code = normalize_market(part) or part.upper()
            out[code] = str(market(code)["name_en"]).lower()
    return out


def read_slim(cache_dir: Path, first: date, last: date):
    """Gom event theo user trong [first, last]. Trả {user: {"attr": (market, platform, device), "ev": {event: [ts]}}}."""
    users: dict[str, dict] = {}
    for path in sorted(glob.glob(str(cache_dir / "slim_*.csv.gz"))):
        stem = Path(path).name[5:13]
        day = datetime.strptime(stem, "%Y%m%d").date()
        if day < first or day > last:
            continue
        with gzip.open(path, "rt", encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            if "device_category" not in (reader.fieldnames or []):
                raise SystemExit(f"Kho đệm {Path(path).name} chưa có cột device_category — chạy lại "
                                 f"scripts/ga4_extract_funnels.py để kéo lại ngày này.")
            for row in reader:
                event = row["event_name"]
                if event not in ALL_EVENTS:
                    continue
                uid = row["user_pseudo_id"]
                rec = users.get(uid)
                ts = int(row["event_timestamp"])
                if rec is None:
                    rec = users[uid] = {"attr": (row["market"], row["platform"], row["device_category"]),
                                        "attr_ts": ts, "ev": defaultdict(list), "first_day": {}}
                if ts < rec["attr_ts"]:              # thuộc tính lấy từ event sớm nhất của user
                    rec["attr"] = (row["market"], row["platform"], row["device_category"])
                    rec["attr_ts"] = ts
                rec["ev"][event].append(ts)
                if event == "first_open":
                    rec["first_day"].setdefault("d", row["event_date"])
    return users


def chain_counts(ev: dict[str, list[int]], steps: list[str]) -> list[int]:
    """1/0 cho từng bước theo phễu chặt có thứ tự (user rớt ở bước nào thì các bước sau đều 0)."""
    out: list[int] = []
    prev_ts = None
    for i, step in enumerate(steps):
        stamps = ev.get(step)
        if not stamps:
            out.extend([0] * (len(steps) - i))
            return out
        if prev_ts is None:
            cur = min(stamps)
        else:
            ok = [t for t in stamps if t >= prev_ts - ORDER_TOLERANCE_US]
            if not ok:
                out.extend([0] * (len(steps) - i))
                return out
            cur = min(ok)
        out.append(1)
        prev_ts = cur
    return out


def build_funnel(users: dict, first: date, last: date, code_by_name: dict[str, str]) -> dict:
    """Cell = market|platform|device → {new, active, main:[...], side:[...]}. Cohort = first_open trong kỳ."""
    lo, hi = first.strftime("%Y%m%d"), last.strftime("%Y%m%d")
    cells: dict[str, dict] = {}
    for rec in users.values():
        mkt_name, plat, dev = rec["attr"]
        code = code_by_name.get(mkt_name, OTHER)
        plat = PLATFORMS.get(plat)
        dev = DEVICES.get(dev)
        if plat is None or dev is None:
            continue                                   # desktop / smart tv / (not set): ngoài phạm vi phone-tablet
        key = f"{code}|{plat}|{dev}"
        cell = cells.setdefault(key, {"active": 0, "new": 0,
                                      "main": [0] * len(MAIN_STEPS), "side": [0] * len(SIDE_STEPS)})
        cell["active"] += 1
        fo = rec["first_day"].get("d")
        if fo and lo <= fo <= hi:
            cell["new"] += 1
            for i, v in enumerate(chain_counts(rec["ev"], MAIN_STEPS)):
                cell["main"][i] += v
            for i, v in enumerate(chain_counts(rec["ev"], SIDE_STEPS)):
                cell["side"][i] += v
    return cells


def build_money(bm_dir: Path, first: date, last: date, code_by_bm_name: dict[str, str]) -> dict:
    """Cell = market|platform → {users, orders, re, admob, iap}. Cộng từ file ngày × nước × platform."""
    cells: dict[str, dict] = {}
    days: set[str] = set()
    for path in sorted(glob.glob(str(bm_dir / "*_busMetrics_byCountryPlatform_daily_*.csv"))):
        with open(path, encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                d = date.fromisoformat(row["Date"])
                if d < first or d > last:
                    continue
                days.add(row["Date"])
                code = code_by_bm_name.get(row["Country"].strip().lower(), OTHER)
                plat = {"ios": "ios", "android": "android"}.get(row["Platform"].strip().lower())
                if plat is None:
                    continue
                cell = cells.setdefault(f"{code}|{plat}", {"users": 0.0, "orders": 0.0, "re": 0.0,
                                                          "admob": 0.0, "iap": 0.0})
                cell["users"] += float(row["Total User"] or 0)
                cell["orders"] += float(row["Number transaction"] or 0)
                cell["re"] += float(row["Total rev"] or 0)
                cell["admob"] += float(row["Admob"] or 0)
                cell["iap"] += float(row["IAP"] or 0)
    return {"cells": cells, "days": sorted(days)}


def _vi(v: float, digits: int = 0) -> str:
    text = f"{v:,.{digits}f}"
    return text.replace(",", "§").replace(".", ",").replace("§", ".")


def _pct(v, digits: int = 1) -> str:
    return "—" if v is None else _vi(v * 100, digits) + "%"


def _default_state(out: dict) -> dict:
    """Số của bộ lọc mặc định (mọi market × platform × device) để điền chữ tĩnh cho HTML."""
    main = [0] * len(MAIN_STEPS)
    side = [0] * len(SIDE_STEPS)
    for cell in out["funnel"].values():
        for i, v in enumerate(cell["main"]):
            main[i] += v
        for i, v in enumerate(cell["side"]):
            side[i] += v
    users = orders = re_ = admob = 0.0
    for cell in out["money"]["cells"].values():
        users += cell["users"]; orders += cell["orders"]; re_ += cell["re"]; admob += cell["admob"]
    iap = re_ - admob
    return {
        "new": main[0], "main": main, "side": side, "users": users, "orders": orders,
        "iap": iap, "admob": admob,
        "cr": orders / users if users else None,
        "arppu": iap / orders if orders else None,
    }


def render_html(template_path: Path, out: dict, html_out: Path, requested_by: str) -> None:
    st = _default_state(out)
    main, side = st["main"], st["side"]
    pay = main[5] / main[0] if main[0] else None
    up = main[4] / main[0] if main[0] else None
    col = side[1] / side[0] if side[0] else None
    gal = side[2] / side[0] if side[0] else None
    c0, c1 = date.fromisoformat(out["cohort"]["start"]), date.fromisoformat(out["cohort"]["end"])
    cohort = f"{c0:%d/%m}–{c1:%d/%m/%Y}"
    days = out["money"]["days"]
    money_range = f"{date.fromisoformat(days[0]):%d/%m}–{date.fromisoformat(days[-1]):%d/%m/%Y}" if days else "chưa có dữ liệu"
    money_end = f"{date.fromisoformat(days[-1]):%d/%m/%Y}" if days else "—"
    follow = f"{date.fromisoformat(out['cohort']['follow_until']):%d/%m/%Y}"
    money = _vi(st["iap"])
    rel = lambda target: Path(__import__("os").path.relpath(target, html_out.parent)).as_posix().replace(" ", "%20") + "/"
    repl = {
        "__HERO__": f'Mọi market: <span class="hl">{_pct(pay)}</span> user mới thanh toán trong {_vi(main[0])} user mở app lần đầu',
        "__HERO_LEAD__": f"Doanh thu IAP {money} VND từ {_vi(st['orders'])} đơn; ARPPU {_vi(st['arppu'] or 0)} VND; tỷ lệ ra đơn {_pct(st['cr'], 2)} trên User tổng (BM).",
        "__TAG__": "Mọi market · iOS + Android · Phone + Tablet",
        "__T_EQ__": f"Mọi market: {money} VND doanh thu IAP từ {_vi(st['orders'])} đơn, ARPPU {_vi(st['arppu'] or 0)} VND",
        "__T_FUNNEL__": f"Mọi market · iOS + Android · Phone + Tablet: {_pct(up)} user mới bấm nâng cấp, {_pct(pay)} thanh toán thành công (n={_vi(main[0])})",
        "__T_SIDE__": f"Mọi market · iOS + Android · Phone + Tablet: {_pct(col)} user mới vào màn tô màu, {_pct(gal)} mở thư viện tranh sau đó",
        "__COHORT__": cohort, "__MONEY_RANGE__": money_range, "__MONEY_END__": money_end, "__FOLLOW__": follow,
        "__GENERATED__": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "__SRC_GA4__": rel(raw_dir("GA4", "_cache", code=out["product"])),
        "__SRC_BM__": rel(raw_dir("Business Metrics", "By Country", code=out["product"])),
        "__REQUESTED_BY__": requested_by or "—",
    }
    html = template_path.read_text(encoding="utf-8")
    for key, value in repl.items():
        html = html.replace(key, value)
    data = json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html.replace("__DATA__", data)
    left = [t for t in ("__HERO__", "__T_EQ__", "__DATA__", "__COHORT__") if t in html]
    if left:
        raise SystemExit(f"Khuôn còn chỗ trống chưa điền: {left}")
    html_out.parent.mkdir(parents=True, exist_ok=True)
    html_out.write_text(html, encoding="utf-8")


def to_artifact(html: str) -> str:
    """Bản xuất bản lên claude.ai: khung trang do nền tảng bọc (bỏ doctype/html/head/body), trang hiện đủ
    ngay khi tải (bỏ IntersectionObserver ẩn-rồi-hiện) và không còn thẻ meta do khung đã có."""
    import re
    html = re.sub(r"(?is)<!doctype[^>]*>\s*", "", html)
    html = re.sub(r"(?is)<!--\s*visualizer:.*?-->\s*", "", html, count=1)
    for tag in (r"<html[^>]*>", r"</html>", r"<head>", r"</head>", r"<body>", r"</body>"):
        html = re.sub(tag, "", html, flags=re.I)
    html = re.sub(r'<meta charset[^>]*>\s*', "", html, flags=re.I)
    html = re.sub(r'<meta name="viewport"[^>]*>\s*', "", html, flags=re.I)
    html = re.sub(r'(?s)  if \("IntersectionObserver" in window\) \{.*?\n  \}\n  render\(\);', "  render();", html)
    return html.strip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True)
    ap.add_argument("--start", required=True, help="Ngày cài đầu của cohort (YYYY-MM-DD)")
    ap.add_argument("--end", required=True, help="Ngày cài cuối của cohort, tính cả ngày này (YYYY-MM-DD)")
    ap.add_argument("--follow-until", help="Ngày cuối kho đệm dùng để theo dõi sau cài (mặc định: end + 1 ngày)")
    ap.add_argument("--markets", required=True, help="vd SG=Singapore,GB,CA,US,AU")
    ap.add_argument("--out", required=True, help="File JSON đích (đường dẫn tương đối repo)")
    ap.add_argument("--html-out", help="Nếu có: dựng luôn trang HTML từ khuôn vào đường dẫn này (tương đối repo)")
    ap.add_argument("--artifact-out", help="Nếu có (cùng --html-out): ghi thêm bản không khung html/head/body để xuất bản Artifact")
    ap.add_argument("--template", default="scripts/funnel_revenue_dashboard_template.html")
    ap.add_argument("--requested-by", default="", help="Chuỗi 'Vị trí - Tên' ghi ở chân trang")
    args = ap.parse_args()

    first, last = date.fromisoformat(args.start), date.fromisoformat(args.end)
    follow = date.fromisoformat(args.follow_until) if args.follow_until else last + timedelta(days=1)
    mk = parse_markets(args.markets)
    code_by_ga = {name: code for code, name in mk.items()}
    code_by_bm = dict(code_by_ga)                     # BM ghi tên nước tiếng Anh như GA4 (khác hoa thường)

    cache_dir = raw_dir("GA4", "_cache", code=args.product)
    bm_dir = raw_dir("Business Metrics", "By Country", code=args.product)
    users = read_slim(cache_dir, first, follow)
    funnel = build_funnel(users, first, last, code_by_ga)
    money = build_money(bm_dir, first, last, code_by_bm)

    out = {
        "product": args.product,
        "cohort": {"start": args.start, "end": args.end, "follow_until": follow.isoformat()},
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "markets": [{"code": c, "name": n} for c, n in mk.items()],
        "main_steps": MAIN_STEPS,
        "side_steps": SIDE_STEPS,
        "funnel": funnel,
        "money": money,
    }
    dest = REPO / args.out
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    if args.html_out:
        render_html(REPO / args.template, out, REPO / args.html_out, args.requested_by)
        print(f"Đã dựng {args.html_out}")
        if args.artifact_out:
            dest_art = REPO / args.artifact_out
            dest_art.parent.mkdir(parents=True, exist_ok=True)
            dest_art.write_text(to_artifact((REPO / args.html_out).read_text(encoding="utf-8")), encoding="utf-8")
            print(f"Đã dựng bản Artifact {args.artifact_out}")
    print(f"Đã ghi {args.out}: {len(funnel)} ô phễu, {len(money['cells'])} ô tiền, "
          f"{len(money['days'])} ngày tiền ({money['days'][0] if money['days'] else '-'}→"
          f"{money['days'][-1] if money['days'] else '-'})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
