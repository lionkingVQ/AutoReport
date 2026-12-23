#!/usr/bin/env python3
"""Kéo báo cáo đo lường (MMP) từ Singular theo NGÀY cho MỘT sản phẩm.

Nguồn: Singular Reporting API v2.0 (`create_async_report` → `get_report_status` → tải file), đọc
chìa trong `config/singular-credentials.json` (gắn vào header `Authorization`, không đưa lên URL).
Chỉ đọc — không đổi được gì trên Singular.

Singular là nơi CÀI ĐẶT được quy cho nguồn nào (attribution): theo ngày × nguồn × nước × hệ điều
hành × campaign, kèm doanh thu của nhóm người cài (cohort). Đọc kỹ các bẫy dưới trước khi sửa:

  1. MỘT chìa phủ MỌI app của tài khoản Singular (cả các sản phẩm khác). Sản phẩm nào là app nào
     khai ở `singular_apps` trong `config/projects.json`; script lọc theo tên app ở phía Singular
     và loại thêm một lớp ở phía mình. Thiếu khai báo thì DỪNG kèm danh sách tên app đang có —
     không mượn app khác.
  2. Chi phí AppLovin KHÔNG nằm trong Singular (tài khoản không có kết nối chi phí cho nguồn này):
     dòng AppLovin có `custom_clicks`/`custom_installs`/doanh thu nhưng `adn_cost` TRỐNG. Chi phí lấy
     ở `scripts/applovin_pull.py`; nối hai bên bằng MÃ campaign (`unified_campaign_id` bên này =
     `campaign_id_external` bên AppLovin), KHÔNG nối bằng tên — tên campaign đổi được và một mã
     có thể xuất hiện với hai tên.
  3. File tải về bị NÉN GZIP dù là CSV (không có đuôi, không có Content-Encoding) — script tự nhận
     diện. URL tải là S3 ký sẵn: KHÔNG gửi header Authorization vào đó.
  4. Ô doanh thu theo cohort về hai dạng: chuỗi từ điển `{'7d': 1.2, 'actual': 3.4}` hoặc đã tách cột
     sẵn (`total_revenue_7d`). Script gỡ cả hai về cột `<tên>_<kỳ>`.
  5. Tên chỉ số trong tài liệu ≠ API: `adn_original_currency` bị báo "invalid metric". Chiều `creative_type`
     bị chặn quyền ("unauthorized dimension") và `adn_creative_*` trả `N/A` cho AppLovin — cấp
     creative của AppLovin lấy ở `applovin_pull.py --level creative`.
  6. Hạn mức: 1 truy vấn tối đa 30 ngày / 100.000 bản ghi (đã thử: 120 ngày với breakdown tháng vẫn
     chạy, nhưng breakdown ngày thì chia nhỏ cho chắc) · 100 báo cáo song song · không hỏi trạng thái
     một báo cáo quá 1 lần / 10 giây. Script chia cửa sổ 14 ngày, tự chẻ đôi khi chạm 100.000 bản ghi.

Ra: Raw Data/UA/Attribution/Singular/singular_campaign_daily_<MÃ>.csv — mỗi lượt GHI ĐÈ đúng các ngày
vừa kéo thành công (Singular restate cài đặt đến vài ngày sau + doanh thu cohort chín dần ⇒ kéo lại
~14 ngày gần nhất mỗi lượt), giữ nguyên ngày cũ hơn. `pulled_at` = lúc kéo dòng đó. Đơn vị tiền
`adn_cost` = tiền tệ báo cáo của tài khoản Singular (đo: dòng Apple Search Ads có adn_cost ==
adn_original_cost, nguồn gốc USD).

Cổng đối chiếu (cùng tinh thần `scripts/paid_coverage.py`): sau khi ghi, hỏi lại Singular tổng cài đặt
+ click từng ngày bằng một báo cáo THÔ HƠN (chỉ app × nguồn) rồi so với tổng đã ghi; kết quả vào
`_pull_coverage.json` cùng thư mục. Mỗi lượt cũng in trạng thái các kết nối nguồn của Singular
(vd kết nối lỗi đăng nhập thì chi phí nguồn đó không về).

Lệnh:
  python scripts/singular_pull.py --product <MÃ> --discover        # app/nguồn/chỉ số/kết nối — KHÔNG ghi
  python scripts/singular_pull.py --product <MÃ>                   # 14 ngày gần nhất (tới hôm qua)
  python scripts/singular_pull.py --product <MÃ> --start 2026-09-23 --end 2026-10-16
  python scripts/singular_pull.py --product <MÃ> --dry-run         # kéo + in tổng, KHÔNG ghi
"""
from __future__ import annotations

import argparse
import ast
import csv
import datetime as dt
import gzip
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path
from typing import Any

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry  # noqa: E402
from paid_coverage import to_decimal, write_ledger  # noqa: E402
from product import focus, raw_dir  # noqa: E402

DEFAULT_CONFIG = ROOT / "config" / "singular-credentials.json"
DEFAULT_BASE_URL = "https://api.singular.net/api/v2.0"
CHUNK_DAYS = 14
POLL_SECONDS = 10
POLL_TIMEOUT = 30 * 60
MAX_WORKERS = 3

PRESETS: dict[str, dict[str, Any]] = {
    "campaign_daily": {
        "dimensions": ["app", "source", "os", "country_field", "unified_campaign_id", "unified_campaign_name"],
        "metrics": ["adn_cost", "adn_original_cost", "custom_impressions", "custom_clicks",
                    "custom_installs", "tracker_conversions"],
        "cohort_metrics": ["revenue", "total_revenue"],
        "cohort_periods": ["1d", "7d", "actual"],
        "time_breakdown": "day",
    },
}
SUM_COLUMNS = ("custom_clicks", "custom_installs")  # hai cột cộng được, dùng cho cổng đối chiếu


class SingularError(RuntimeError):
    pass


def log(message: str) -> None:
    print(message, flush=True)


def parse_date(value: str, flag: str) -> dt.date:
    try:
        return dt.datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise SystemExit(f"{flag} phải theo dạng YYYY-MM-DD") from exc


def load_credentials(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"Không thấy file khoá Singular: {path}")
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not raw.get("api_key"):
        raise SystemExit(f"{path.name} thiếu `api_key`")
    return raw


class Client:
    def __init__(self, creds: dict[str, Any]) -> None:
        self.key = str(creds["api_key"])
        self.base = str(creds.get("base_url") or DEFAULT_BASE_URL).rstrip("/")
        self.root = self.base.rsplit("/v2.0", 1)[0]  # nơi đặt cohort_metrics / conversion_metrics

    def redact(self, text: str) -> str:
        return text.replace(self.key, "***")

    def request(self, method: str, url: str, data: dict[str, str] | None = None, *,
                auth: bool = True, timeout: int = 120, retries: int = 3) -> bytes:
        headers: dict[str, str] = {"Authorization": self.key} if auth else {}
        body = None
        if data is not None:
            body = urllib.parse.urlencode(data).encode()
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        last = ""
        for attempt in range(1, retries + 1):
            req = urllib.request.Request(url, data=body, headers=headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    return resp.read()
            except urllib.error.HTTPError as exc:
                text = self.redact(exc.read().decode("utf-8", "replace"))[:400]
                last = f"HTTP {exc.code}: {text}"
                if exc.code not in (429, 500, 502, 503, 504):
                    raise SingularError(last) from None
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last = f"{type(exc).__name__}: {self.redact(str(exc))[:200]}"
            time.sleep(5 * attempt)
        raise SingularError(f"hết {retries} lần thử — lỗi cuối: {last}")

    def call(self, method: str, url: str, data: dict[str, str] | None = None) -> Any:
        raw = self.request(method, url, data).decode("utf-8", "replace")
        try:
            doc = json.loads(raw)
        except json.JSONDecodeError:
            raise SingularError(f"phản hồi không phải JSON: {self.redact(raw)[:300]}") from None
        if isinstance(doc, dict) and doc.get("status") not in (0, None):
            raise SingularError(f"Singular trả lỗi: {self.redact(raw)[:300]}")
        return doc.get("value", doc) if isinstance(doc, dict) else doc


def run_report(client: Client, payload: dict[str, str]) -> list[dict[str, str]]:
    report_id = client.call("POST", client.base + "/create_async_report", payload)["report_id"]
    waited = 0
    while True:
        time.sleep(POLL_SECONDS)
        waited += POLL_SECONDS
        status = client.call("GET", client.base + "/get_report_status?"
                             + urllib.parse.urlencode({"report_id": report_id}))
        state = status.get("status")
        if state == "DONE":
            break
        if state == "FAILED":
            raise SingularError("báo cáo FAILED — " + client.redact(str(status.get("error_message", "")))[:300])
        if waited >= POLL_TIMEOUT:
            raise SingularError(f"báo cáo kẹt quá {POLL_TIMEOUT // 60} phút ở trạng thái {state}")
    blob = client.request("GET", status["download_url"], auth=False)
    if blob[:2] == b"\x1f\x8b":
        blob = gzip.decompress(blob)
    return list(csv.DictReader(io.StringIO(blob.decode("utf-8-sig", "replace"), newline="")))


def pull_window(client: Client, build, start: dt.date, end: dt.date) -> list[dict[str, str]]:
    """Một cửa sổ → một báo cáo; chạm trần 100.000 bản ghi thì chẻ đôi cửa sổ rồi thử lại."""
    try:
        return run_report(client, build(start, end))
    except SingularError as exc:
        if start < end and re.search(r"100[, .]?000|too many (records|rows)", str(exc), re.I):
            mid = start + (end - start) // 2
            log(f"  cửa sổ {start}..{end} quá 100.000 bản ghi — chẻ đôi tại {mid}")
            return (pull_window(client, build, start, mid)
                    + pull_window(client, build, mid + dt.timedelta(days=1), end))
        raise


def date_chunks(start: dt.date, end: dt.date, days: int = CHUNK_DAYS) -> list[tuple[dt.date, dt.date]]:
    out, cur = [], start
    while cur <= end:
        nxt = min(cur + dt.timedelta(days=days - 1), end)
        out.append((cur, nxt))
        cur = nxt + dt.timedelta(days=1)
    return out


def run_chunks(client: Client, build, chunks: list[tuple[dt.date, dt.date]]):
    """Chạy các cửa sổ song song; trả [(đầu, cuối, dòng | None, lỗi | '')] theo thứ tự cửa sổ."""
    def one(chunk):
        try:
            return chunk[0], chunk[1], pull_window(client, build, *chunk), ""
        except SingularError as exc:
            return chunk[0], chunk[1], None, str(exc)
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        return list(pool.map(one, chunks))


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.strip().lower()).strip("_")


def resolve_cohort(client: Client, requested: list[str]) -> list[tuple[str, str]]:
    """[(nhãn trong file ra, tên API)] — nhận tên API hoặc tên hiển thị (vd 'Ad Revenue')."""
    metrics = client.call("GET", client.root + "/cohort_metrics").get("metrics", [])
    by_name = {m["name"]: m for m in metrics}
    by_display: dict[str, list[str]] = {}
    for m in metrics:
        by_display.setdefault(m["display_name"].strip().lower(), []).append(m["name"])
    out: list[tuple[str, str]] = []
    for token in requested:
        if token in by_name:
            out.append((slug(token), token))
            continue
        names = by_display.get(token.strip().lower(), [])
        if len(names) == 1:
            out.append((slug(token), names[0]))
            continue
        hint = "trùng tên hiển thị — dùng tên API: " + ", ".join(names) if names else "không có"
        raise SystemExit(f"Chỉ số cohort '{token}' {hint}. Chạy --discover để xem danh sách.")
    return out


def cohort_cell(raw: str | None) -> dict[str, str] | None:
    s = (raw or "").strip()
    if not (s.startswith("{") and s.endswith("}")):
        return None
    try:
        doc = ast.literal_eval(s)
    except (ValueError, SyntaxError):
        return None
    if not isinstance(doc, dict):
        return None
    return {str(k): ("" if v is None else str(v)) for k, v in doc.items()}


def app_names(client: Client) -> list[str]:
    filters = client.call("GET", client.base + "/reporting/filters").get("dimensions", [])
    for dim in filters:
        if dim.get("name") == "app":
            return [str(v.get("display_name") or v.get("name")) for v in dim.get("values", [])]
    return []


def declared_apps(client: Client, code: str) -> list[str]:
    proj = registry.project(code)
    apps = [str(a).strip() for a in (proj.get("singular_apps") or []) if str(a).strip()]
    known = app_names(client)
    if not apps:
        raise SystemExit(
            f"Sản phẩm {code} chưa khai `singular_apps` trong config/projects.json. "
            f"Tên app Singular đang có: {', '.join(known) or '(không đọc được)'}. "
            "Khai đúng tên hiển thị của app thuộc sản phẩm rồi chạy lại — script không đoán app."
        )
    lower = {k.lower() for k in known}
    missing = [a for a in apps if a.lower() not in lower]
    if missing:
        raise SystemExit(f"App khai cho {code} không có trong Singular: {', '.join(missing)}. "
                         f"Tên đang có: {', '.join(known)}.")
    return apps


def availability(client: Client, day: dt.date) -> list[dict[str, Any]]:
    value = client.call("GET", client.base + "/data_availability_status?" + urllib.parse.urlencode(
        {"data_date": day.isoformat(), "expanded": "true", "format": "json"}))
    return list(value.get("data_connectors", []))


def warn_connectors(client: Client, day: dt.date) -> None:
    try:
        bad = [c for c in availability(client, day) if str(c.get("status", "")).lower() != "data populated"]
    except SingularError as exc:
        log(f"Kết nối nguồn: không đọc được trạng thái ({exc})")
        return
    for c in bad:
        log(f"⚠️  Kết nối nguồn '{c.get('data_connector_source_name')}' ngày {day}: {c.get('status')} "
            f"(cập nhật cuối {c.get('last_updated_utc')}) — chi phí/số của nguồn này có thể không về.")


def discover(client: Client, day: dt.date) -> None:
    log("== App Singular ==\n  " + ", ".join(app_names(client)))
    for dim in client.call("GET", client.base + "/reporting/filters").get("dimensions", []):
        if dim.get("name") == "source":
            log("== Nguồn (source) ==\n  " + ", ".join(
                f"{v.get('name')} ({v.get('display_name')})" for v in dim.get("values", [])))
    log("== Chỉ số cohort (tên API → tên hiển thị) ==")
    for m in client.call("GET", client.root + "/cohort_metrics").get("metrics", []):
        if "__" not in m["name"]:
            log(f"  {m['name']} → {m['display_name']}")
    log("== Sự kiện chuyển đổi ==")
    for m in client.call("GET", client.root + "/conversion_metrics").get("metrics", []):
        if not m["name"].endswith(("CPE", "ECVR")):
            log(f"  {m['name']} → {m['display_name']}")
    log(f"== Kết nối nguồn ngày {day} ==")
    for c in availability(client, day):
        log(f"  {c.get('data_connector_source_name')}: {c.get('status')} "
            f"(cập nhật cuối {c.get('last_updated_utc')})")


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(path)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Kéo báo cáo đo lường Singular theo ngày cho một sản phẩm.")
    p.add_argument("--product", "-P", help="Mã sản phẩm (xem config/projects.json). Tương đương PROJECT_CODE.")
    p.add_argument("--start", help="Ngày đầu YYYY-MM-DD. Mặc định = 13 ngày trước ngày cuối.")
    p.add_argument("--end", help="Ngày cuối YYYY-MM-DD. Mặc định = hôm qua (UTC).")
    p.add_argument("--preset", default="campaign_daily", help=f"Bộ cột: {', '.join(PRESETS)}.")
    p.add_argument("--config", default=str(DEFAULT_CONFIG), help="File khoá Singular.")
    p.add_argument("--out-dir", help="Thư mục ra khác mặc định.")
    p.add_argument("--discover", "--check", dest="discover", action="store_true",
                   help="In app/nguồn/chỉ số/kết nối rồi thoát, không ghi.")
    p.add_argument("--dry-run", action="store_true", help="Kéo và in tổng nhưng KHÔNG ghi file.")
    p.add_argument("--no-coverage-check", action="store_true", help="Bỏ cổng đối chiếu (chỉ khi gỡ lỗi).")
    p.add_argument("--strict-coverage", action="store_true", help="Thoát mã 2 nếu cổng đối chiếu không OK.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.preset not in PRESETS:
        raise SystemExit(f"--preset không hợp lệ: {args.preset}. Dùng: {', '.join(PRESETS)}.")
    code = focus()
    preset = PRESETS[args.preset]
    client = Client(load_credentials(Path(args.config)))

    yesterday = dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1)
    if args.discover:
        discover(client, yesterday)
        return 0
    end = parse_date(args.end, "--end") if args.end else yesterday
    start = parse_date(args.start, "--start") if args.start else end - dt.timedelta(days=CHUNK_DAYS - 1)
    if end < start:
        raise SystemExit("--end phải từ --start trở đi")

    apps = declared_apps(client, code)
    cohort = resolve_cohort(client, preset["cohort_metrics"])
    periods = preset["cohort_periods"]
    dims, metrics = preset["dimensions"], preset["metrics"]
    cohort_cols = [f"{label}_{p}" for label, _ in cohort for p in periods]
    fieldnames = ["date"] + dims + metrics + cohort_cols + ["pulled_at"]
    log(f"Singular · sản phẩm {code} · app {', '.join(apps)} · cửa sổ {start}..{end} · preset {args.preset}")
    warn_connectors(client, end)

    def build(s: dt.date, e: dt.date) -> dict[str, str]:
        return {
            "start_date": s.isoformat(), "end_date": e.isoformat(),
            "dimensions": ",".join(dims), "metrics": ",".join(metrics),
            "cohort_metrics": ",".join(name for _, name in cohort), "cohort_periods": ",".join(periods),
            "time_breakdown": preset["time_breakdown"], "format": "csv", "country_code_format": "iso",
            "app": ",".join(apps),
        }

    app_set = {a.lower() for a in apps}
    pulled_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    fresh: list[dict[str, str]] = []
    ok_days: set[str] = set()
    failures: list[str] = []
    dropped = 0
    for c_start, c_end, rows, error in run_chunks(client, build, date_chunks(start, end)):
        if rows is None:
            failures.append(f"{c_start}..{c_end}: {error}")
            log(f"  ✗ {c_start}..{c_end}: {error}")
            continue
        for raw in rows:
            if raw.get("app", "").lower() not in app_set:
                dropped += 1
                continue
            row = {"date": raw.get("start_date", ""), "pulled_at": pulled_at}
            for col in dims + metrics:
                row[col] = raw.get(col, "")
            for label, name in cohort:
                cell = cohort_cell(raw.get(name))
                for p in periods:
                    row[f"{label}_{p}"] = cell.get(p, "") if cell is not None else raw.get(f"{name}_{p}", "")
            fresh.append(row)
        day = c_start
        while day <= c_end:
            ok_days.add(day.isoformat())
            day += dt.timedelta(days=1)
        log(f"  ✓ {c_start}..{c_end}: {len(rows)} dòng")
    if dropped:
        log(f"⚠️  Loại {dropped} dòng không thuộc app của sản phẩm {code}.")

    sums = {c: sum((to_decimal(r.get(c)) for r in fresh), Decimal("0")) for c in SUM_COLUMNS}
    by_source: dict[str, Decimal] = {}
    for r in fresh:
        by_source[r["source"]] = by_source.get(r["source"], Decimal("0")) + to_decimal(r.get("custom_installs"))
    log(f"Tổng cửa sổ: {len(fresh)} dòng · {len({r['date'] for r in fresh})} ngày có số · "
        f"click {sums['custom_clicks']} · cài {sums['custom_installs']} · cài theo nguồn: "
        + ", ".join(f"{k}={v}" for k, v in sorted(by_source.items(), key=lambda kv: -kv[1])))

    status = 1 if failures else 0
    if args.dry_run or not ok_days:
        return status
    out_dir = Path(args.out_dir) if args.out_dir else raw_dir("UA", "Attribution", "Singular", code=code, ensure=True)
    if not out_dir.is_absolute():
        out_dir = ROOT / out_dir
    path = out_dir / f"singular_{args.preset}_{code}.csv" if args.preset != "campaign_daily" \
        else out_dir / f"singular_campaign_daily_{code}.csv"
    kept = [r for r in read_csv(path) if (r.get("date") or "") not in ok_days]
    merged = sorted(kept + fresh, key=lambda r: (r.get("date", ""), r.get("source", ""), r.get("os", ""),
                                                  r.get("unified_campaign_id", ""), r.get("country_field", "")))
    write_csv(path, fieldnames, merged)
    log(f"Đã ghi {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path} ({len(merged)} dòng cả file)")

    if args.no_coverage_check:
        return status
    return max(status, reconcile(client, code, apps, start, end, ok_days, fresh, out_dir, args.strict_coverage))


def reconcile(client: Client, code: str, apps: list[str], start: dt.date, end: dt.date,
              ok_days: set[str], fresh: list[dict[str, str]], out_dir: Path, strict: bool) -> int:
    """So tổng cài + click từng ngày giữa file vừa ghi và báo cáo THÔ HƠN (chỉ app × nguồn)."""
    def build(s: dt.date, e: dt.date) -> dict[str, str]:
        return {"start_date": s.isoformat(), "end_date": e.isoformat(), "dimensions": "app,source",
                "metrics": ",".join(SUM_COLUMNS), "time_breakdown": "day", "format": "csv",
                "country_code_format": "iso", "app": ",".join(apps)}

    truth: dict[str, dict[str, Decimal]] = {}
    notes: list[str] = []
    for c_start, c_end, rows, error in run_chunks(client, build, date_chunks(start, end)):
        if rows is None:
            notes.append(f"{c_start}..{c_end}: {error}")
            continue
        for raw in rows:
            bucket = truth.setdefault(raw.get("start_date", ""), {c: Decimal("0") for c in SUM_COLUMNS})
            for c in SUM_COLUMNS:
                bucket[c] += to_decimal(raw.get(c))
    landed: dict[str, dict[str, Decimal]] = {}
    for r in fresh:
        bucket = landed.setdefault(r["date"], {c: Decimal("0") for c in SUM_COLUMNS})
        for c in SUM_COLUMNS:
            bucket[c] += to_decimal(r.get(c))
    mismatches: list[str] = []
    for day in sorted(d for d in ok_days if d in truth):
        for c in SUM_COLUMNS:
            want, have = truth[day][c], landed.get(day, {}).get(c, Decimal("0"))
            if want != have:
                mismatches.append(f"{day} {c}: Singular {want} so file {have}")
    status = "OK" if truth and not mismatches else ("KHÔNG ĐỐI CHIẾU ĐƯỢC" if not truth else "LỆCH")
    log(f"Cổng đối chiếu [singular]: {status} · {len(truth)} ngày có số · {len(mismatches)} chỗ lệch"
        + (f" · lỗi hỏi lại: {notes[0]}" if notes else ""))
    for line in mismatches[:10]:
        log(f"  LỆCH {line}")
    write_ledger(out_dir / "_pull_coverage.json", channel="singular", project=code, log=log, report={
        "channel": "singular", "project": code, "window": {"start": start.isoformat(), "end": end.isoformat()},
        "checked_at": dt.datetime.now().isoformat(timespec="seconds"), "status": status,
        "truth_source": "Singular báo cáo thô hơn (app × nguồn, theo ngày): custom_installs + custom_clicks",
        "days_checked": len(truth), "mismatches": mismatches[:60], "api_notes": notes,
    })
    return 2 if (strict and status != "OK") else 0


if __name__ == "__main__":
    raise SystemExit(main())
