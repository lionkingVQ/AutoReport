#!/usr/bin/env python3
"""Kéo báo cáo Sales & Subscription của App Store Connect (salesReports) theo NGÀY cho một sản phẩm.

Vì sao cần: số tiền App Store thực trả cho nhà phát triển (Developer Proceeds), lượt bắt đầu dùng
thử / chuyển từ dùng thử sang trả tiền, và giao dịch theo từng subscriber (mã ẩn danh) CHỈ có trong
bốn báo cáo này. Power BI và GA4 không có: GA4 không thấy lần store tự trừ tiền sau dùng thử, còn
Power BI ghi lần trả đầu tiên sau dùng thử thành "gia hạn". MCP `asc_get_sales_report` đọc nhầm file
gzip thành JSON nên không dùng được cho việc này.

Bốn loại (tham số `--types`, mặc định cả bốn):
  sales               SALES / SUMMARY / 1_0      — đơn vị, Developer Proceeds, giá khách trả theo SKU × nước × ngày
  subscription        SUBSCRIPTION / 1_4         — số thuê bao đang hoạt động theo gói × ưu đãi × nước
  subscription_event  SUBSCRIPTION_EVENT / 1_4   — sự kiện: bắt đầu ưu đãi, chuyển sang trả tiền, huỷ, hoàn tiền…
  subscriber          SUBSCRIBER / DETAILED / 1_3 — từng giao dịch theo Subscriber ID ẩn danh (cohort, LTV)

Chìa và nhà Apple: chọn theo `asc_account` của sản phẩm (config/projects.json) trong
config/asc-accounts.json; mã vendor lấy từ trường `vendorNumber` của đúng nhà đó (chỉ xem được trong
App Store Connect → Payments and Financial Reports). Thiếu → báo lỗi rõ, không đoán.
Chỉ giữ dòng của app sản phẩm (lọc theo App Apple ID / SKU của app) — một nhà Apple có thể có nhiều app.

Đầu ra: products/<MÃ>/Raw Data/Business Metrics/ASC Sales/<loại>/<MÃ>_asc_<loại>_<YYYY-MM>.csv — gộp theo
tháng, cột `report_date` là ngày báo cáo; chạy lại một ngày thì thay đúng các dòng của ngày đó.
Sổ độ phủ: .../ASC Sales/_pull_coverage.json (ngày có dữ liệu / ngày Apple trả 404 "chưa có" / lỗi).
Apple giữ báo cáo NGÀY khoảng 365 ngày; ngày chưa có báo cáo trả 404 — đó là "chưa có", không phải 0.

    python scripts/asc_sales_reports_pull.py --product <MÃ> --start 2026-01-01 --end 2026-09-24
    python scripts/asc_sales_reports_pull.py --product <MÃ> --types subscription_event,subscriber --start 2026-09-01 --end 2026-09-24
    python scripts/asc_sales_reports_pull.py --product <MÃ> --start 2026-09-20 --end 2026-09-24 --dry-run
    python scripts/asc_sales_reports_pull.py --selftest
"""
from __future__ import annotations

import argparse
import csv
import gzip
import io
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")

API = "https://api.appstoreconnect.apple.com/v1"
TYPES = {
    "sales": {"reportType": "SALES", "reportSubType": "SUMMARY", "version": "1_0"},
    "subscription": {"reportType": "SUBSCRIPTION", "reportSubType": "SUMMARY", "version": "1_4"},
    "subscription_event": {"reportType": "SUBSCRIPTION_EVENT", "reportSubType": "SUMMARY", "version": "1_4"},
    "subscriber": {"reportType": "SUBSCRIBER", "reportSubType": "DETAILED", "version": "1_3"},
}
# Cột dùng để nhận ra dòng của app sản phẩm trong từng loại báo cáo.
APP_ID_COLS = ("App Apple ID", "Apple Identifier", "Parent Identifier")


def parse_tsv(text: str) -> list[dict]:
    text = text.lstrip("﻿")
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines:
        return []
    reader = csv.DictReader(io.StringIO("\n".join(lines)), delimiter="\t")
    return [{(k or "").strip(): (v or "").strip() for k, v in row.items()} for row in reader]


def keep_app_rows(rows: list[dict], app_id: str, app_sku: str | None) -> list[dict]:
    """Giữ dòng thuộc app: App Apple ID / Apple Identifier = id app, hoặc Parent Identifier = SKU app (IAP)."""
    out = []
    for r in rows:
        if r.get("App Apple ID") == app_id or r.get("Apple Identifier") == app_id:
            out.append(r)
        elif app_sku and r.get("Parent Identifier") == app_sku:
            out.append(r)
    return out


def daterange(start: date, end: date):
    d = start
    while d <= end:
        yield d
        d += timedelta(days=1)


def fetch_report(token: str, vendor: str, kind: str, day: date) -> tuple[int, str]:
    spec = TYPES[kind]
    params = {
        "filter[vendorNumber]": vendor,
        "filter[frequency]": "DAILY",
        "filter[reportDate]": day.isoformat(),
        "filter[reportType]": spec["reportType"],
        "filter[reportSubType]": spec["reportSubType"],
        "filter[version]": spec["version"],
    }
    url = f"{API}/salesReports?{urllib.parse.urlencode(params)}"
    last = (0, "")
    for attempt in range(4):
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}", "Accept": "application/a-gzip"})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                raw = r.read()
            try:
                return 200, gzip.decompress(raw).decode("utf-8")
            except OSError:
                return 200, raw.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            last = (e.code, body[:400])
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(2 * (attempt + 1))
                continue
            return last
        except urllib.error.URLError as e:
            last = (0, str(e))
            time.sleep(2 * (attempt + 1))
    return last


def month_file(out_root: Path, prefix: str, kind: str, day: date) -> Path:
    return out_root / kind / f"{prefix}asc_{kind}_{day:%Y-%m}.csv"


def upsert_month(path: Path, day: date, rows: list[dict]) -> int:
    """Thay các dòng của `day` trong file tháng bằng `rows`; trả tổng số dòng file sau khi ghi."""
    existing: list[dict] = []
    fields: list[str] = []
    if path.exists():
        with path.open(encoding="utf-8", newline="") as fh:
            rd = csv.DictReader(fh)
            fields = list(rd.fieldnames or [])
            existing = [r for r in rd if r.get("report_date") != day.isoformat()]
    new = [{"report_date": day.isoformat(), **r} for r in rows]
    for r in new:
        for k in r:
            if k not in fields:
                fields.append(k)
    if "report_date" in fields:
        fields.remove("report_date")
    fields = ["report_date"] + fields
    allrows = existing + new
    allrows.sort(key=lambda r: r.get("report_date", ""))
    path.parent.mkdir(parents=True, exist_ok=True)
    # Ghi ra file tạm rồi thay thế; thử lại khi Windows khoá file tạm thời (trình quét/đồng bộ
    # đang mở file) — lỗi này từng làm dừng cả lượt kéo 12 tháng ở OSError Errno 22.
    tmp = path.with_suffix(path.suffix + ".tmp")
    for attempt in range(6):
        try:
            with tmp.open("w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
                w.writeheader()
                w.writerows(allrows)
            tmp.replace(path)
            return len(allrows)
        except OSError:
            if attempt == 5:
                raise
            time.sleep(0.5 * (attempt + 1))
    return len(allrows)


def load_coverage(path: Path) -> dict:
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def resolve_vendor(accounts_path: Path, account_name: str | None) -> str:
    accounts = json.loads(accounts_path.read_text(encoding="utf-8"))
    for a in accounts:
        if account_name and a.get("name") == account_name:
            v = a.get("vendorNumber")
            if not v:
                raise SystemExit(
                    f"Nhà Apple '{account_name}' chưa khai `vendorNumber` trong {accounts_path.relative_to(ROOT)} — "
                    "lấy mã trong App Store Connect → Payments and Financial Reports rồi khai vào đúng nhà đó.")
            return str(v)
    raise SystemExit(f"Không tìm thấy nhà Apple '{account_name}' trong {accounts_path.relative_to(ROOT)}.")


def _selftest() -> int:
    tsv = ("Provider\tSKU\tApple Identifier\tParent Identifier\tUnits\tDeveloper Proceeds\n"
           "APPLE\tapp.sku\t111\t\t3\t0\n"
           "APPLE\tsub.weekly\t999\tapp.sku\t2\t4.19\n"
           "APPLE\tother\t222\tother.sku\t1\t1.00\n")
    rows = parse_tsv(tsv)
    kept = keep_app_rows(rows, "111", "app.sku")
    ev = parse_tsv("﻿Event Date\tEvent\tApp Apple ID\tQuantity\n2026-09-01\tStart Introductory Offer\t111\t4\n"
                   "2026-09-01\tRenew\t333\t1\n")
    ev_kept = keep_app_rows(ev, "111", None)
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "x.csv"
        n1 = upsert_month(p, date(2026, 9, 1), kept)
        n2 = upsert_month(p, date(2026, 9, 1), kept)          # chạy lại cùng ngày: không nhân bản
        n3 = upsert_month(p, date(2026, 9, 2), kept[:1])
    checks = [
        ("đọc TSV", len(rows) == 3),
        ("giữ dòng app + IAP con, bỏ app khác", len(kept) == 2),
        ("bỏ BOM + lọc App Apple ID", len(ev_kept) == 1 and ev_kept[0]["Event"] == "Start Introductory Offer"),
        ("upsert cùng ngày không nhân bản", n1 == 2 and n2 == 2),
        ("ngày mới cộng thêm", n3 == 3),
        ("đủ 4 loại báo cáo", set(TYPES) == {"sales", "subscription", "subscription_event", "subscriber"}),
    ]
    bad = False
    for name, ok in checks:
        print(("  OK   " if ok else "  FAIL ") + name)
        bad |= not ok
    print("asc_sales_reports_pull selftest: " + ("KHÔNG ĐẠT" if bad else f"{len(checks)}/{len(checks)} đạt"))
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--product")
    ap.add_argument("--types", default=",".join(TYPES), help="sales,subscription,subscription_event,subscriber")
    ap.add_argument("--start", help="YYYY-MM-DD")
    ap.add_argument("--end", help="YYYY-MM-DD (mặc định hôm qua theo giờ UTC)")
    ap.add_argument("--sleep", type=float, default=0.3)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return _selftest()
    kinds = [k.strip() for k in args.types.split(",") if k.strip()]
    bad = [k for k in kinds if k not in TYPES]
    if bad:
        ap.error(f"loại không hợp lệ: {bad}; hợp lệ: {list(TYPES)}")
    if not args.start:
        ap.error("--start là bắt buộc")
    start = datetime.strptime(args.start, "%Y-%m-%d").date()
    end = (datetime.strptime(args.end, "%Y-%m-%d").date() if args.end
           else (datetime.now(timezone.utc).date() - timedelta(days=1)))

    from asc_pull import load_asc_cfg, make_token  # noqa: E402 — chọn đúng nhà Apple + ký chìa team/individual
    from product import file_prefix, focus, raw_dir  # noqa: E402
    from registry import project_field, project_field_or_none  # noqa: E402

    code = args.product or focus()
    app_id = project_field("asc_app_id", code)
    account = project_field_or_none("asc_account", code)
    vendor = resolve_vendor(ROOT / "config" / "asc-accounts.json", account)
    out_root = raw_dir("Business Metrics", "ASC Sales", code=code)
    prefix = file_prefix(code)
    days = list(daterange(start, end))
    print(f"[{code}] app {app_id} · nhà Apple {account} · {len(kinds)} loại × {len(days)} ngày → {out_root.relative_to(ROOT)}")
    if args.dry_run:
        for k in kinds:
            print(f"  {k}: {TYPES[k]}  ({days[0]} → {days[-1]})")
        return 0

    key_id, p8, issuer = load_asc_cfg()
    token = make_token(key_id, p8, issuer)
    token_at = time.time()
    app_sku = None
    try:
        req = urllib.request.Request(f"{API}/apps/{app_id}", headers={"Authorization": f"Bearer {token}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            app_sku = (json.load(r).get("data") or {}).get("attributes", {}).get("sku")
    except urllib.error.HTTPError as e:
        print(f"  (không đọc được SKU app: HTTP {e.code} — chỉ lọc theo App Apple ID)", file=sys.stderr)

    cov_path = out_root / "_pull_coverage.json"
    cov = load_coverage(cov_path)
    cov.setdefault("_doc", "Sổ độ phủ báo cáo Sales/Subscription App Store Connect theo ngày. no_data = Apple trả 404 "
                           "(báo cáo chưa có hoặc đã quá hạn giữ ~365 ngày) — KHÔNG phải số 0.")
    had_error = False
    for kind in kinds:
        entry = cov.setdefault(kind, {"days": {}})
        got = nodata = err = 0
        pending: dict[Path, dict[date, list[dict]]] = {}

        def flush(path: Path) -> None:
            for dd, rr in sorted(pending.pop(path, {}).items()):
                upsert_month(path, dd, rr)

        for d in days:
            if time.time() - token_at > 900:          # token 18 phút — làm mới trước khi hết
                token = make_token(key_id, p8, issuer)
                token_at = time.time()
            st, body = fetch_report(token, vendor, kind, d)
            if st == 200:
                rows = keep_app_rows(parse_tsv(body), app_id, app_sku)
                mf = month_file(out_root, prefix, kind, d)
                for other in [p for p in pending if p != mf]:
                    flush(other)                      # sang tháng mới → ghi tháng cũ một lần
                pending.setdefault(mf, {})[d] = rows
                entry["days"][d.isoformat()] = {"status": "ok", "rows": len(rows)}
                got += 1
            elif st == 404:
                entry["days"][d.isoformat()] = {"status": "no_data"}
                nodata += 1
            else:
                entry["days"][d.isoformat()] = {"status": "error", "http": st, "body": body[:200]}
                err += 1
                had_error = True
            time.sleep(args.sleep)
        for mf in list(pending):
            flush(mf)
        entry["pulled_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        cov_path.parent.mkdir(parents=True, exist_ok=True)
        cov_path.write_text(json.dumps(cov, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  {kind:<19} ok {got} · chưa có {nodata} · lỗi {err}")
    cov_path.parent.mkdir(parents=True, exist_ok=True)
    cov_path.write_text(json.dumps(cov, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"→ sổ độ phủ {cov_path.relative_to(ROOT)}")
    return 1 if had_error else 0


if __name__ == "__main__":
    raise SystemExit(main())
