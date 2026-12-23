#!/usr/bin/env python3
"""Kéo báo cáo quảng cáo AppLovin (phía nhà quảng cáo) theo NGÀY cho MỘT sản phẩm.

Nguồn: https://r.applovin.com/report (Reporting API, `report_type=advertiser`), đọc Report Key
trong `config/applovin-credentials.json`. Chỉ đọc — không đổi được chiến dịch hay ngân sách.
Script không bao giờ in Report Key (chìa nằm trong URL nên mọi thông báo lỗi đều bị che).

Ba đặc điểm của nguồn này quyết định cách script chạy — đọc trước khi sửa:

  1. CỬA SỔ 45 NGÀY. AppLovin chỉ trả dữ liệu trong 45 ngày gần nhất; ngày cũ hơn mất vĩnh
     viễn nếu không kéo kịp. Vì vậy script chạy lặp được: mỗi lượt GHI ĐÈ đúng các ngày vừa kéo
     và GIỮ NGUYÊN mọi ngày cũ hơn đã có trên đĩa. Cần kéo định kỳ, tối đa mỗi ~4 tuần.
  2. MỘT Report Key phủ MỌI app của tài khoản. Sản phẩm nào là app nào lấy từ
     `config/projects.json` (`asc_app_id` = mã iOS, `play_package` = gói Android) rồi lọc theo
     `campaign_store_id`. Dòng không thuộc sản phẩm bị loại ở phía mình và được đếm ra — không
     mượn số của app khác.
  3. Tên campaign ĐỔI ĐƯỢC (campaign nhân bản rồi đổi tên vẫn giữ nguyên mã). Khoá nối với
     Singular và giữa các lượt kéo là `campaign_id_external` (= `unified_campaign_id` bên
     Singular), KHÔNG phải `campaign`.

Ra (một file cho mỗi cấp, gộp theo ngày, `pulled_at` = lúc kéo dòng đó):
  Raw Data/UA/Paid Ads/AppLovin/applovin_campaign_daily_usd_<MÃ>.csv   ngày × campaign × nước × nền tảng
  Raw Data/UA/Paid Ads/AppLovin/applovin_creative_daily_usd_<MÃ>.csv   thêm creative set + ad
  Raw Data/UA/Paid Ads/AppLovin/applovin_asset_daily_usd_<MÃ>.csv      ngày × campaign × creative set × ASSET (video/ảnh/HTML)
  Raw Data/UA/Paid Ads/AppLovin/applovin_playable_daily_usd_<MÃ>.csv   ngày × asset HTML × nền tảng × nhóm nước (US/G1/G2/ROW)
Tên cột giữ NGUYÊN VĂN của AppLovin (`day`, `campaign`, `cost`, `conversions`…). `cost` là USD (bản
CSV của chính AppLovin in kèm ký hiệu `$`). `conversions` = lượt cài do AppLovin tự đếm — khác số
cài do Singular quy cho AppLovin (đối chiếu hai bên bằng `campaign_id_external`).

Hai cấp thêm (mặc định kéo cùng, `--level all`):
  · `asset`  = Asset Reporting API (`/assetAnalyticsReport`). API này KHÔNG có cột `day` nên script gọi TỪNG NGÀY
    rồi gắn `day`. Lọc sản phẩm bằng `filter_campaign_package_name` = `play_package` (asset không có mã app).
    `cost` theo asset KHÔNG cộng được thành tổng chi: một creative set có nhiều asset thì chi bị lặp ở từng asset.
  · `playable` = HTML Metrics API (`/playableMetrics`), chỉ asset HTML: tương tác, chuyển store, sự kiện Playable
    Analytics (`html_displayed`, `challenge_*`, `cta_clicked`, `endcard_shown`…), lỗi (`black_view_error`…). API không có
    cột gói ứng dụng nên script lấy tập `asset_id` của sản phẩm từ `/assetAnalyticsReport` rồi LỌC theo tập đó
    (dòng của app khác bị loại và đếm ra). Mặc định số liệu được GỘP THEO NGÀY HIỂN THỊ (cohort), nên ngày gần nhất còn
    tăng dần khi sự kiện đến muộn — mỗi lượt kéo ghi đè cả cửa sổ nên tự sửa. Tỉ lệ (`*_rate`) không kéo: tự chia
    `cột / impressions`; `average_duration` là trung bình theo dòng, KHÔNG cộng được.
    Cả hai cấp thêm dùng chung Report Key + cửa sổ 45 ngày + giờ UTC (hôm qua ổn định sau 06:00 UTC).

Cổng độ phủ (bắt buộc cho mọi kênh trả phí, `scripts/paid_coverage.py`): sau khi ghi, hỏi lại
AppLovin tổng chi từng ngày bằng đường thô hơn (`day,cost` — không chia campaign/nước) rồi so với
tổng đã ghi. Kết quả ghi vào `Raw Data/UA/Paid Ads/_pull_coverage.json`. Cổng này chỉ áp cho `campaign`/`creative`
(hai cấp thêm không cộng được về tổng chi); hai cấp thêm in số dòng + tổng để soi.

Lệnh:
  python scripts/applovin_pull.py --product <MÃ> --check              # thử chìa cả 3 endpoint + đếm dòng, KHÔNG ghi
  python scripts/applovin_pull.py --product <MÃ>                      # 45 ngày gần nhất, cả bốn cấp
  python scripts/applovin_pull.py --product <MÃ> --start 2026-10-01 --end 2026-10-16 --level campaign
  python scripts/applovin_pull.py --product <MÃ> --level playable,asset   # chỉ hai cấp thêm
  python scripts/applovin_pull.py --product <MÃ> --dry-run            # kéo + in tổng, KHÔNG ghi
  python scripts/applovin_pull.py --product <MÃ> --level device_placement   # chi/hiển thị/click theo thiết bị × loại vị trí
Cấp `device_placement` và `campaign_goal` KHÔNG có trong mặc định (chỉ chạy khi gọi rõ): ra applovin_<cấp>_daily_usd_<MÃ>.csv.
AppLovin không trả tên app chứa quảng cáo cho tài khoản nhà quảng cáo (cột `application` bị từ chối), nên không có cột đó.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from decimal import Decimal
from pathlib import Path
from typing import Any

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry  # noqa: E402
from paid_coverage import check_day_coverage, daily_from_rows, to_decimal  # noqa: E402
from product import focus, raw_dir  # noqa: E402

DEFAULT_CONFIG = ROOT / "config" / "applovin-credentials.json"
DEFAULT_BASE_URL = "https://r.applovin.com"
WINDOW_DAYS = 45  # AppLovin chỉ cho hỏi trong 45 ngày gần nhất (cả hôm nay)
PAGE_SIZE = 5000

COMMON_COLUMNS = ["campaign_store_id", "campaign_package_name", "platform", "country",
                  "impressions", "clicks", "conversions", "cost", "sales"]
LEVELS: dict[str, dict[str, Any]] = {
    "campaign": {
        "columns": ["day", "campaign", "campaign_id_external", "campaign_type", "campaign_ad_type",
                    "bidding_and_billing_method"] + COMMON_COLUMNS,
        "sort": ("day", "campaign_id_external", "campaign", "platform", "country"),
    },
    "creative": {
        "columns": ["day", "campaign", "campaign_id_external", "creative_set", "creative_set_id",
                    "ad", "ad_creative_type"] + COMMON_COLUMNS,
        "sort": ("day", "campaign_id_external", "creative_set_id", "ad", "platform", "country"),
    },
    # Chỉ kéo khi gọi rõ `--level device_placement` (không nằm trong DEFAULT_LEVELS). `device_type` = phone/tablet/trống,
    # `placement_type` = INTER/REWARDED_INTER/BANNER…; `conversions` (lượt cài) AppLovin gom vào dòng TRỐNG cả hai cột → không tính được CPI theo nhóm.
    "device_placement": {
        "columns": ["day", "campaign", "campaign_id_external", "platform", "device_type", "placement_type",
                    "campaign_store_id", "campaign_package_name", "impressions", "clicks", "conversions", "cost", "sales"],
        "sort": ("day", "campaign_id_external", "platform", "device_type", "placement_type"),
    },
    # Chỉ kéo khi gọi rõ `--level campaign_goal`: mục tiêu đang đặt của từng campaign theo NGÀY (`campaign_type`, giá thầu mục tiêu
    # `campaign_bid_goal` cho CPP/CPE, ROAS mục tiêu % `campaign_roas_goal`, ngày tối ưu `optimization_day_target`). Đây là giá trị AppLovin
    # trả theo ngày, KHÔNG phải lịch sử thay đổi có người thực hiện (khoá chỉ đọc không kéo được lịch sử đó).
    "campaign_goal": {
        "columns": ["day", "campaign", "campaign_id_external", "campaign_type", "campaign_bid_goal", "campaign_roas_goal",
                    "optimization_day_target", "bidding_and_billing_method", "campaign_store_id", "campaign_package_name",
                    "platform", "cost"],
        "sort": ("day", "campaign_id_external", "platform"),
    },
    # Hai cấp thêm (xem docstring): API khác `/report`, nên có `endpoint` riêng và không qua cổng độ phủ chi phí.
    "asset": {
        "endpoint": "assetAnalyticsReport",
        "columns": ["day", "asset_id", "asset_name", "campaign", "campaign_id", "campaign_package_name",
                    "creative_set", "creative_set_id", "impressions", "clicks", "cost", "ctr"],
        "sort": ("day", "campaign_id", "creative_set_id", "asset_id"),
    },
    "playable": {
        "endpoint": "playableMetrics",
        "columns": ["day", "asset_id", "html_name", "platform", "country", "impressions", "spend",
                    "total_interactions", "unique_interactions", "unique_redirects", "redirect_count", "cta_clicked",
                    "endcard_shown", "html_loading", "html_loaded", "html_displayed", "html_completed",
                    "challenge_started", "challenge_failed", "challenge_retry", "challenge_solved",
                    "challenge_pass_25", "challenge_pass_50", "challenge_pass_75",
                    "black_view_error", "rendering_error", "runtime_error", "average_duration"],
        "sort": ("day", "asset_id", "platform", "country"),
    },
}
DEFAULT_LEVELS = "campaign,creative,asset,playable"
EXTRA_LEVELS = ("asset", "playable")


class AppLovinError(RuntimeError):
    pass


def log(message: str) -> None:
    print(message, flush=True)


def utc_today() -> dt.date:
    return dt.datetime.now(dt.timezone.utc).date()


def parse_date(value: str, flag: str) -> dt.date:
    try:
        return dt.datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise SystemExit(f"{flag} phải theo dạng YYYY-MM-DD") from exc


def load_credentials(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"Không thấy file khoá AppLovin: {path}")
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not raw.get("report_key"):
        raise SystemExit(f"{path.name} thiếu `report_key`")
    return raw


class Client:
    def __init__(self, creds: dict[str, Any], timeout: int = 120, retries: int = 3) -> None:
        self.key = str(creds["report_key"])
        self.base = str(creds.get("base_url") or DEFAULT_BASE_URL).rstrip("/")
        self.timeout = timeout
        self.retries = retries

    def _redact(self, text: str) -> str:
        return text.replace(self.key, "***")

    def get(self, params: dict[str, str], path: str = "report") -> dict[str, Any]:
        query = dict(params)
        query["api_key"] = self.key
        url = f"{self.base}/{path}?{urllib.parse.urlencode(query)}"
        last = ""
        for attempt in range(1, self.retries + 1):
            try:
                with urllib.request.urlopen(urllib.request.Request(url), timeout=self.timeout) as resp:
                    body = resp.read().decode("utf-8", "replace")
                try:
                    data = json.loads(body)
                except json.JSONDecodeError:
                    raise AppLovinError(f"phản hồi không phải JSON: {self._redact(body)[:300]}") from None
                if not isinstance(data, dict) or data.get("code", 200) != 200:
                    raise AppLovinError(f"AppLovin trả lỗi: {self._redact(body)[:300]}")
                return data
            except urllib.error.HTTPError as exc:
                body = exc.read().decode("utf-8", "replace")
                last = f"HTTP {exc.code}: {self._redact(body)[:300]}"
                if exc.code in (400, 401, 403, 404):  # sai chìa / sai cột — thử lại vô ích
                    raise AppLovinError(last) from None
            except AppLovinError:
                raise
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last = f"{type(exc).__name__}: {self._redact(str(exc))[:200]}"
            time.sleep(2 * attempt)
        raise AppLovinError(f"hết {self.retries} lần thử — lỗi cuối: {last}")


def store_ids(code: str) -> list[str]:
    """Mã app của sản phẩm trên hai gian hàng, đọc từ registry (iOS: số; Android: tên gói)."""
    proj = registry.project(code)
    ids = [str(proj.get(field) or "").strip() for field in ("asc_app_id", "play_package")]
    ids = [x for x in ids if x]
    if not ids:
        raise SystemExit(
            f"Sản phẩm {code} chưa khai `asc_app_id` hoặc `play_package` trong config/projects.json "
            "— không có mã app thì không lọc được chiến dịch AppLovin của sản phẩm."
        )
    return ids


def fetch_rows(client: Client, start: dt.date, end: dt.date, columns: list[str],
               filters: dict[str, str], sort: tuple[str, ...] = ("day",)) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    offset = 0
    while True:
        params = {
            "start": start.isoformat(), "end": end.isoformat(), "columns": ",".join(columns),
            "format": "json", "report_type": "advertiser",
            "limit": str(PAGE_SIZE), "offset": str(offset),
        }
        params.update({f"sort_{col}": "ASC" for col in sort})
        params.update(filters)
        page = client.get(params).get("results") or []
        rows.extend({k: ("" if v is None else str(v)) for k, v in row.items()} for row in page)
        if len(page) < PAGE_SIZE:
            return rows
        offset += PAGE_SIZE


def paged(client: Client, path: str, params: dict[str, str]) -> list[dict[str, str]]:
    """Gọi một endpoint của AppLovin, tự phân trang bằng limit/offset; mọi giá trị về dạng chuỗi."""
    rows: list[dict[str, str]] = []
    offset = 0
    while True:
        page = client.get({**params, "limit": str(PAGE_SIZE), "offset": str(offset)}, path).get("results") or []
        rows.extend({k: ("" if v is None else str(v)) for k, v in row.items()} for row in page)
        if len(page) < PAGE_SIZE:
            return rows
        offset += PAGE_SIZE


def package_filter(code: str) -> tuple[dict[str, str], set[str]]:
    """Asset/HTML API không có mã app — lọc sản phẩm bằng tên gói (`play_package`) của campaign."""
    pkg = str(registry.project(code).get("play_package") or "").strip()
    if not pkg:
        raise SystemExit(
            f"Sản phẩm {code} chưa khai `play_package` trong config/projects.json — hai cấp `asset`/`playable` lọc "
            "sản phẩm bằng `campaign_package_name`, không có gói thì không lọc được (không kéo cả tài khoản)."
        )
    return {"filter_campaign_package_name": pkg}, {pkg.lower()}


def fetch_asset_rows(client: Client, start: dt.date, end: dt.date, pkg_filter: dict[str, str],
                     columns: list[str]) -> list[dict[str, str]]:
    """`/assetAnalyticsReport` không có cột `day` → gọi TỪNG NGÀY (start=end=ngày đó) rồi gắn `day`."""
    api_cols = [c for c in columns if c != "day"]
    out: list[dict[str, str]] = []
    day = start
    while day <= end:
        rows = paged(client, "assetAnalyticsReport", {
            "start": day.isoformat(), "end": day.isoformat(), "columns": ",".join(api_cols),
            "format": "json", **pkg_filter})
        for row in rows:
            row["day"] = day.isoformat()
        out.extend(rows)
        day += dt.timedelta(days=1)
    return out


def product_asset_ids(client: Client, start: dt.date, end: dt.date, pkg_filter: dict[str, str]) -> set[str]:
    rows = paged(client, "assetAnalyticsReport", {
        "start": start.isoformat(), "end": end.isoformat(), "columns": "asset_id,campaign_package_name",
        "format": "json", **pkg_filter})
    return {r["asset_id"] for r in rows if r.get("asset_id")}


def pull_extra(client: Client, level: str, start: dt.date, end: dt.date, pkg_filter: dict[str, str],
               pkg_set: set[str], cache: dict[str, set[str]]) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """Kéo một cấp thêm (asset | playable). Trả (dòng của sản phẩm, dòng bị loại)."""
    columns = LEVELS[level]["columns"]
    if level == "asset":
        rows = fetch_asset_rows(client, start, end, pkg_filter, columns)
        mine = [r for r in rows if r.get("campaign_package_name", "").lower() in pkg_set]
        dropped = [r for r in rows if r.get("campaign_package_name", "").lower() not in pkg_set]
        cache["asset_ids"] = {r["asset_id"] for r in mine}
        return mine, dropped
    ids = cache.get("asset_ids")
    if ids is None:
        ids = cache["asset_ids"] = product_asset_ids(client, start, end, pkg_filter)
    rows = paged(client, "playableMetrics", {
        "start": start.isoformat(), "end": end.isoformat(), "columns": ",".join(columns), "format": "json"})
    return [r for r in rows if r.get("asset_id") in ids], [r for r in rows if r.get("asset_id") not in ids]


def extra_totals(rows: list[dict[str, str]]) -> dict[str, Decimal]:
    keys = ("impressions", "clicks", "cost", "spend", "unique_interactions", "unique_redirects",
            "cta_clicked", "html_displayed")
    return {k: sum((to_decimal(r.get(k)) for r in rows), Decimal("0")) for k in keys}


def belongs(row: dict[str, str], ids: set[str]) -> bool:
    return (row.get("campaign_store_id", "").lower() in ids
            or row.get("campaign_package_name", "").lower() in ids)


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


def merge_window(existing: list[dict[str, str]], fresh: list[dict[str, str]],
                 start: dt.date, end: dt.date, sort: tuple[str, ...]) -> list[dict[str, str]]:
    """Thay TOÀN BỘ dòng của các ngày trong cửa sổ bằng dòng mới; ngày ngoài cửa sổ giữ nguyên."""
    lo, hi = start.isoformat(), end.isoformat()
    kept = [r for r in existing if not (lo <= (r.get("day") or "") <= hi)]
    merged = kept + fresh
    merged.sort(key=lambda r: tuple(r.get(c, "") for c in sort))
    return merged


def totals(rows: list[dict[str, str]]) -> dict[str, Decimal]:
    return {k: sum((to_decimal(r.get(k)) for r in rows), Decimal("0"))
            for k in ("cost", "impressions", "clicks", "conversions", "sales")}


def truth_daily_cost(client: Client, start: dt.date, end: dt.date,
                     filters: dict[str, str]) -> tuple[dict[str, Decimal], list[str]]:
    """Tổng chi từng ngày do AppLovin tự cộng (đường thô hơn đường vừa kéo)."""
    try:
        rows = fetch_rows(client, start, end, ["day", "cost"], filters)
    except AppLovinError as exc:
        return {}, [str(exc)]
    out: dict[str, Decimal] = {}
    for row in rows:
        day = row.get("day", "")[:10]
        out[day] = out.get(day, Decimal("0")) + to_decimal(row.get("cost"))
    return out, []


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Kéo báo cáo quảng cáo AppLovin theo ngày cho một sản phẩm.")
    p.add_argument("--product", "-P", help="Mã sản phẩm (xem config/projects.json). Tương đương PROJECT_CODE.")
    p.add_argument("--start", help=f"Ngày đầu YYYY-MM-DD (UTC). Mặc định = {WINDOW_DAYS - 1} ngày trước.")
    p.add_argument("--end", help="Ngày cuối YYYY-MM-DD (UTC). Mặc định = hôm nay.")
    p.add_argument("--level", default=DEFAULT_LEVELS,
                   help="campaign | creative | asset | playable | device_placement | campaign_goal, ngăn cách bằng dấu phẩy; "
                        "`all` = bốn cấp đầu (mặc định, không gồm device_placement và campaign_goal).")
    p.add_argument("--config", default=str(DEFAULT_CONFIG), help="File khoá AppLovin.")
    p.add_argument("--out-dir", help="Thư mục ra khác mặc định.")
    p.add_argument("--check", action="store_true", help="Chỉ thử chìa + đếm dòng, không ghi gì.")
    p.add_argument("--dry-run", action="store_true", help="Kéo và in tổng nhưng KHÔNG ghi file.")
    p.add_argument("--no-coverage-check", action="store_true", help="Bỏ cổng độ phủ (chỉ khi gỡ lỗi).")
    p.add_argument("--strict-coverage", action="store_true", help="Thoát mã 2 nếu cổng độ phủ không OK.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    code = focus()
    levels = [x.strip().lower() for x in (DEFAULT_LEVELS if args.level.strip().lower() == "all" else args.level).split(",")
              if x.strip()]
    bad = [x for x in levels if x not in LEVELS]
    if bad or not levels:
        raise SystemExit(f"--level không hợp lệ: {', '.join(bad) or '(rỗng)'}. Dùng: {', '.join(LEVELS)}.")

    today = utc_today()
    earliest = today - dt.timedelta(days=WINDOW_DAYS - 1)
    start = parse_date(args.start, "--start") if args.start else earliest
    end = parse_date(args.end, "--end") if args.end else today
    if end < start:
        raise SystemExit("--end phải từ --start trở đi")
    if start < earliest:
        log(f"⚠️  AppLovin chỉ trả {WINDOW_DAYS} ngày gần nhất — cắt cửa sổ từ {start} về {earliest}. "
            "Ngày cũ hơn KHÔNG kéo lại được từ nguồn này.")
        start = earliest
    if end < start:
        raise SystemExit("Cả cửa sổ yêu cầu nằm ngoài 45 ngày gần nhất — AppLovin không còn dữ liệu đó.")

    ids = store_ids(code)
    id_set = {x.lower() for x in ids}
    filters = {"filter_campaign_store_id": ",".join(ids)}
    client = Client(load_credentials(Path(args.config)))
    log(f"AppLovin · sản phẩm {code} · mã app {', '.join(ids)} · cửa sổ {start}..{end} (UTC)")

    extras = [lv for lv in levels if lv in EXTRA_LEVELS]
    pkg_filter, pkg_set = {}, set()
    if extras:
        try:
            pkg_filter, pkg_set = package_filter(code)
        except SystemExit as exc:         # sản phẩm không có gói Android: bỏ hai cấp thêm, vẫn kéo campaign/creative
            log(f"⚠️  {exc}")
            levels = [lv for lv in levels if lv not in EXTRA_LEVELS]
            extras = []
            if not levels:
                return 1
    cache: dict[str, set[str]] = {}

    if args.check:
        rows = fetch_rows(client, start, end, ["day", "campaign", "cost"], filters)
        log(f"Chìa dùng được: {len(rows)} dòng (ngày × campaign) của sản phẩm {code} trong cửa sổ; "
            f"chi {totals(rows)['cost']} USD.")
        for lv in extras:
            try:
                mine, dropped = pull_extra(client, lv, max(start, end - dt.timedelta(days=2)), end, pkg_filter, pkg_set, {})
            except AppLovinError as exc:
                log(f"[{lv}] KIỂM LỖI: {exc}")
                return 1
            log(f"[{lv}] Chìa dùng được: {len(mine)} dòng của sản phẩm {code} (3 ngày gần nhất), "
                f"loại {len(dropped)} dòng app khác.")
        return 0

    out_dir = Path(args.out_dir) if args.out_dir else raw_dir("UA", "Paid Ads", "AppLovin", code=code, ensure=True)
    if not out_dir.is_absolute():
        out_dir = ROOT / out_dir
    status = 0
    landed_campaign: list[dict[str, str]] = []
    pulled_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    for level in levels:
        spec = LEVELS[level]
        try:
            if level in EXTRA_LEVELS:
                mine, dropped = pull_extra(client, level, start, end, pkg_filter, pkg_set, cache)
            else:
                pulled = fetch_rows(client, start, end, spec["columns"], filters, sort=("day",))
                mine = [r for r in pulled if belongs(r, id_set)]
                dropped = [r for r in pulled if not belongs(r, id_set)]
        except AppLovinError as exc:
            log(f"[{level}] KÉO LỖI: {exc}")
            status = 1
            continue
        if dropped:
            spent = extra_totals(dropped) if level in EXTRA_LEVELS else totals(dropped)
            log(f"[{level}] ⚠️  Loại {len(dropped)} dòng không thuộc app của sản phẩm {code} "
                f"(chi {spent.get('cost', spent.get('spend'))} USD) — bộ lọc phía AppLovin chưa chặn hết.")
        for row in mine:
            row["pulled_at"] = pulled_at
        fieldnames = spec["columns"] + ["pulled_at"]
        path = out_dir / f"applovin_{level}_daily_usd_{code}.csv"
        merged = merge_window(read_csv(path), mine, start, end, spec["sort"])
        if level == "asset":
            t = extra_totals(mine)
            log(f"[asset] {len(mine)} dòng · {len({r['day'] for r in mine})} ngày · {len({r['asset_id'] for r in mine})} asset · "
                f"hiển thị {t['impressions']} · click {t['clicks']} (chi theo asset {t['cost']} USD — KHÔNG cộng được, "
                "một creative set nhiều asset thì chi lặp)")
        elif level == "playable":
            t = extra_totals(mine)
            log(f"[playable] {len(mine)} dòng · {len({r['day'] for r in mine})} ngày · {len({r['asset_id'] for r in mine})} asset HTML · "
                f"hiển thị {t['impressions']} · chi {t['spend']} USD · tương tác duy nhất {t['unique_interactions']} · "
                f"chuyển store {t['unique_redirects']} · html_displayed {t['html_displayed']} · cta_clicked {t['cta_clicked']}")
        else:
            t = totals(mine)
            log(f"[{level}] {len(mine)} dòng · {len({r['day'] for r in mine})} ngày · "
                f"{len({r['campaign_id_external'] for r in mine})} campaign · chi {t['cost']} USD · "
                f"hiển thị {t['impressions']} · click {t['clicks']} · cài {t['conversions']}")
        if args.dry_run:
            continue
        write_csv(path, fieldnames, merged)
        log(f"[{level}] Đã ghi {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path} "
            f"({len(merged)} dòng cả file)")
        if level == "campaign":
            landed_campaign = mine

    if args.dry_run or args.no_coverage_check or not levels:
        return status

    truth, notes = truth_daily_cost(client, start, end, filters)
    ledger = raw_dir("UA", "Paid Ads", code=code, ensure=True) / "_pull_coverage.json"
    for level in levels:
        if level in EXTRA_LEVELS:        # hai cấp thêm không cộng được về tổng chi → không qua cổng độ phủ chi phí
            continue
        rows = landed_campaign if level == "campaign" else read_csv(out_dir / f"applovin_{level}_daily_usd_{code}.csv")
        channel = "applovin" if level == "campaign" else f"applovin_{level}"
        report = check_day_coverage(
            channel=channel, project=code, start=start, end=end,
            landed=daily_from_rows(rows, date_key="day", spend_key="cost", start=start, end=end),
            truth=truth, ledger_path=ledger, currency="USD", notes=notes, log=log,
            truth_source="AppLovin báo cáo cột day,cost (tổng do AppLovin cộng, không chia campaign/nước/nền tảng), "
                         "lọc theo mã app của sản phẩm",
        )
        if report["status"] != "OK":
            status = max(status, 2 if args.strict_coverage else status)
    return status


if __name__ == "__main__":
    raise SystemExit(main())
