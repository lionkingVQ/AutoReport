#!/usr/bin/env python3
"""Pull iOS ASO data (impressions / product page views / installs by traffic source
× market) from App Store Connect Analytics, writing clean per-metric×source CSVs.

WHY this exists: the app-store-connect MCP's asc_get_analytics reuses the ONGOING
analytics report request, whose instances don't cover historical dates (and whose
latest-instance fetch 500s). The full history actually lives in a ONE_TIME_SNAPSHOT
report instance (one instance, dated when processed, whose segments contain every
day). This script reads that snapshot directly via the ASC API.

Auth: individual ASC key (sub:"user", no issuer), ES256 signed with `cryptography`
(no PyJWT needed). Reads key id + p8 path from .mcp.json (app-store-connect env).

Output: Raw Data/UA/ASO/App Store Connect/{Impression,ProductPageView,Install}/
  {Metric}_iOS_{Source}_api_{period}.csv  — header: Date,JP,VN,TW,ID,US
NOTE: clean API-based series, NOT the legacy French manual-export format. Values
reconcile to ~90-95% of the old manual files for overlap months (Apple restatement
/ source-bucket differences) — do NOT naively concatenate the two bases.

CLI:
  python scripts/asc_pull.py --start 2026-04-01 --end 2026-06-21 [--markets JP,VN,TW,ID,US]
  python scripts/asc_pull.py --access ongoing --start 2026-06-24 --end 2026-07-14
  python scripts/asc_pull.py --start 2026-04-01            # end = latest available
"""
from __future__ import annotations
import argparse, base64, csv, gzip, io, json, sys, time, urllib.request, urllib.error
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import ec, utils

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import market_codes, project_field  # noqa: E402
import registry
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://api.appstoreconnect.apple.com/v1"
OUT_DIR = raw_dir("UA", "ASO", "App Store Connect", code=PROJECT)
APP_ID = project_field("asc_app_id")
MARKETS = market_codes()

# API Source Type -> existing file token
SOURCE_TOKEN = {
    "App Store search": "StoreSearch",
    "App Store browse": "Browse",
    "App referrer": "AppReferrer",
    "Web referrer": "WebReferrer",
}
# (metric folder, API event) for the Discovery & Engagement report
DISCOVERY_METRICS = [("Impression", "Impression"), ("ProductPageView", "Page view")]


def load_asc_cfg() -> tuple[str, Path, str | None]:
    """Chìa App Store Connect của ĐÚNG nhà Apple chứa sản phẩm đang xét.

    Danh mục nằm trên nhiều nhà Apple; mỗi nhà một chìa riêng khai ở
    config/asc-accounts.json, sản phẩm trỏ tới nhà của mình bằng `asc_account`.
    Dùng chung một chìa cho mọi sản phẩm thì app khác nhà trả 403 — hoặc tệ hơn,
    nếu trùng tên app thì lấy số của app khác mà không có gì báo.

    Trả thêm issuerId (None cho khoá individual). Khoá TEAM bắt buộc ký JWT
    kèm `iss`, khoá individual ký `sub:"user"` không có `iss` — lẫn kiểu là 401
    NOT_AUTHORIZED (đã xảy ra với nhà Apple thứ tư của AA, khoá Team).
    """
    accounts_path = ROOT / "config" / "asc-accounts.json"
    want = None
    try:
        want = registry.project_field("asc_account")
    except Exception:
        want = None
    if accounts_path.exists():
        accounts = json.loads(accounts_path.read_text(encoding="utf-8"))
        chosen = None
        for a in accounts:
            if want and a.get("name") == want:
                chosen = a
                break
        if chosen is None and not want:
            chosen = accounts[0] if accounts else None
        if chosen is None:
            raise SystemExit(
                f"Sản phẩm khai asc_account='{want}' nhưng config/asc-accounts.json "
                f"không có nhà nào tên đó. Có: {[a.get('name') for a in accounts]}"
            )
        issuer_id = str(chosen["issuerId"]) if chosen.get("keyType") == "team" else None
        return str(chosen["keyId"]), ROOT / str(chosen["p8Path"]), issuer_id
    cfg = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))
    servers = cfg.get("mcpServers", cfg)
    env = servers["app-store-connect"]["env"]
    key_id = env["ASC_KEY_ID"]
    p8 = ROOT / env["ASC_P8_PATH"]
    issuer_id = env.get("ASC_ISSUER_ID") if env.get("ASC_KEY_TYPE") == "team" else None
    return key_id, p8, issuer_id


def b64u(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def make_token(key_id: str, p8: Path, issuer_id: str | None = None) -> str:
    now = int(time.time())
    header = {"alg": "ES256", "kid": key_id, "typ": "JWT"}
    if issuer_id:
        payload = {"iss": issuer_id, "aud": "appstoreconnect-v1", "iat": now - 60, "exp": now + 1080}
    else:
        payload = {"sub": "user", "aud": "appstoreconnect-v1", "iat": now - 60, "exp": now + 1080}
    si = (b64u(json.dumps(header).encode()) + "." + b64u(json.dumps(payload).encode())).encode()
    key = serialization.load_pem_private_key(p8.read_bytes(), password=None)
    r, s = utils.decode_dss_signature(key.sign(si, ec.ECDSA(hashes.SHA256())))
    return si.decode() + "." + b64u(r.to_bytes(32, "big") + s.to_bytes(32, "big"))


class Client:
    def __init__(self, token: str):
        self.token = token

    def _raw(self, url: str, auth: bool = True) -> tuple[int, bytes]:
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {self.token}"} if auth else {})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def get_json(self, url: str, tries: int = 5) -> dict:
        st, b = 0, b""
        for i in range(tries):
            st, b = self._raw(url)
            try:
                j = json.loads(b)
            except Exception:
                j = {}
            if isinstance(j, dict) and "data" in j:
                return j
            sys.stderr.write(f"[retry {i+1}/{tries}] {st} {b[:160]!r}\n")
            time.sleep(6)
        raise SystemExit(f"ASC API fail after {tries}: status={st} body={b[:300]!r}")

    def get_all_data(self, url: str) -> list[dict]:
        out: list[dict] = []
        seen: set[str] = set()
        while url:
            if url in seen:
                raise SystemExit(f"ASC pagination loop: {url}")
            seen.add(url)
            j = self.get_json(url)
            out.extend(j.get("data", []))
            url = j.get("links", {}).get("next") or ""
        return out

    def download_text(self, url: str, tries: int = 4) -> str:
        for i in range(tries):
            st, raw = self._raw(url, auth=False)
            if st == 200 and raw:
                try:
                    return gzip.decompress(raw).decode("utf-8", "replace")
                except Exception:
                    return raw.decode("utf-8", "replace")
            time.sleep(5)
        raise SystemExit(f"segment download fail: status={st}")


def find_snapshot_report_ids(cl: Client) -> dict[str, str]:
    """Return {report_name: report_id} for the ONE_TIME_SNAPSHOT request."""
    reqs = cl.get_json(f"{BASE}/apps/{APP_ID}/analyticsReportRequests?limit=50")["data"]
    snaps = [r for r in reqs if r.get("attributes", {}).get("accessType") == "ONE_TIME_SNAPSHOT"]
    if not snaps:
        raise SystemExit("Không có ONE_TIME_SNAPSHOT request. Cần tạo (mất vài giờ generate) — chưa hỗ trợ tự tạo ở đây.")
    wanted = {"App Store Discovery and Engagement Detailed", "App Downloads Detailed"}
    # Một app có thể mang NHIỀU yêu cầu ảnh-chụp, và yêu cầu tạo hụt/đang sinh có ĐỦ 156 report
    # nhưng KHÔNG có bản dữ liệu nào. Lấy bừa cái đầu danh sách thì script chạy trót lọt, ghi ra
    # file rỗng và báo "Đã ghi (0)" — đọc như "app không có số" (đã mắc ngày 25/08/2026: một app
    # có hai yêu cầu ảnh-chụp, cái được chọn có 0 bản). Chọn theo yêu cầu THỰC SỰ CÓ BẢN DỮ LIỆU.
    best: dict[str, str] = {}
    best_instances = -1
    for snap in snaps:
        reports = cl.get_json(f"{BASE}/analyticsReportRequests/{snap['id']}/reports?limit=200")["data"]
        found = {
            rep.get("attributes", {}).get("name", ""): rep["id"]
            for rep in reports
            if rep.get("attributes", {}).get("name", "") in wanted
        }
        if not found:
            continue
        probe = next(iter(found.values()))
        try:
            count = len(cl.get_json(f"{BASE}/analyticsReports/{probe}/instances?limit=50").get("data", []))
        except Exception:
            count = 0
        if count > best_instances:
            best, best_instances = found, count
    if best_instances <= 0:
        raise SystemExit(
            "Có yêu cầu ONE_TIME_SNAPSHOT nhưng CHƯA có bản dữ liệu nào — Apple còn đang sinh "
            "(mất vài giờ tới vài ngày). Thử lại sau, hoặc dùng --access ongoing để lấy phần đang có."
        )
    return best


def find_ongoing_report_ids(cl: Client) -> dict[str, str]:
    """Return {report_name: report_id} for the ONGOING request."""
    reqs = cl.get_all_data(f"{BASE}/apps/{APP_ID}/analyticsReportRequests?limit=50")
    ongoing = [r for r in reqs if r.get("attributes", {}).get("accessType") == "ONGOING"]
    if not ongoing:
        raise SystemExit("Khong co ONGOING analytics report request.")

    wanted = {"App Store Discovery and Engagement Detailed", "App Downloads Detailed"}
    out = {}
    for req in ongoing:
        reports = cl.get_all_data(f"{BASE}/analyticsReportRequests/{req['id']}/reports?limit=200")
        for rep in reports:
            name = rep.get("attributes", {}).get("name", "")
            if name in wanted and name not in out:
                out[name] = rep["id"]
        if wanted.issubset(out):
            break

    missing = wanted - out.keys()
    if missing:
        raise SystemExit(f"ONGOING request missing reports: {', '.join(sorted(missing))}")
    return out


def fetch_report_rows(cl: Client, report_id: str) -> tuple[list[str], list[dict]]:
    """Download all DAILY segments of a report instance -> (columns, list of dict rows)."""
    insts = cl.get_json(f"{BASE}/analyticsReports/{report_id}/instances?filter[granularity]=DAILY&limit=10")["data"]
    if not insts:
        return [], []
    inst_id = insts[0]["id"]
    segs = cl.get_json(f"{BASE}/analyticsReportInstances/{inst_id}/segments?limit=200")["data"]
    cols: list[str] = []
    rows: list[dict] = []
    for seg in segs:
        url = seg.get("attributes", {}).get("url")
        if not url:
            continue
        text = cl.download_text(url)
        rd = csv.DictReader(io.StringIO(text), delimiter="\t")
        cols = rd.fieldnames or cols
        rows.extend(rd)
    return cols, rows


def metric_key_field(row: dict) -> str:
    return "Event" if "Event" in row else "Download Type"


def metric_row_key(row: dict) -> tuple[str, str, str, str, str]:
    key_field = metric_key_field(row)
    return (
        key_field,
        row.get("Date", ""),
        row.get("Territory", ""),
        row.get("Source Type", ""),
        row.get(key_field, ""),
    )


def format_count(v: float) -> str:
    return str(int(v)) if float(v).is_integer() else str(v)


def fetch_ongoing_report_rows(cl: Client, report_id: str, merge_mode: str = "latest") -> tuple[list[str], list[dict], dict]:
    """Download ONGOING DAILY instances and merge rows by metric key.

    ONGOING daily instances can repeat the same data date in adjacent processing
    dates. Snapshot overlap is the arbiter for whether repeated keys should be
    kept as latest restatements or summed.
    """
    if merge_mode not in {"latest", "sum"}:
        raise ValueError(f"unsupported merge_mode={merge_mode}")

    insts = cl.get_all_data(f"{BASE}/analyticsReports/{report_id}/instances?filter[granularity]=DAILY&limit=200")
    if not insts:
        # `duplicate_versions` phải có mặt: nhánh in tóm tắt đọc thẳng khoá này, thiếu nó thì
        # app CHƯA CÓ instance nào (yêu cầu báo cáo mới tạo) làm script chết KeyError thay vì
        # báo "không có dữ liệu".
        return [], [], {"instances": 0, "segments": 0, "raw_rows": 0, "collapsed_rows": 0, "duplicate_keys": 0, "duplicate_versions": 0, "merge_mode": merge_mode}

    cols: list[str] = []
    latest: dict[tuple[str, str, str, str, str], tuple[tuple[str, str], float]] = {}
    summed: dict[tuple[str, str, str, str, str], float] = defaultdict(float)
    key_instances: dict[tuple[str, str, str, str, str], set[str]] = defaultdict(set)
    processing_dates = [
        inst.get("attributes", {}).get("processingDate", "")
        for inst in insts
        if inst.get("attributes", {}).get("processingDate")
    ]
    segment_count = 0
    raw_rows = 0

    for inst in insts:
        inst_id = inst["id"]
        processing_date = inst.get("attributes", {}).get("processingDate", "")
        inst_order = (processing_date, inst_id)
        instance_counts: dict[tuple[str, str, str, str, str], float] = defaultdict(float)
        segs = cl.get_all_data(f"{BASE}/analyticsReportInstances/{inst['id']}/segments?limit=200")
        segment_count += len(segs)
        for seg in segs:
            url = seg.get("attributes", {}).get("url")
            if not url:
                continue
            text = cl.download_text(url)
            rd = csv.DictReader(io.StringIO(text), delimiter="\t")
            cols = rd.fieldnames or cols
            for row in rd:
                raw_rows += 1
                key = metric_row_key(row)
                if not key[1]:
                    continue
                try:
                    instance_counts[key] += float(row.get("Counts", "0") or 0)
                except ValueError:
                    pass

        for key, count in instance_counts.items():
            key_instances[key].add(processing_date)
            if merge_mode == "sum":
                summed[key] += count
            elif key not in latest or inst_order > latest[key][0]:
                latest[key] = (inst_order, count)

    rows: list[dict] = []
    merged_counts = summed if merge_mode == "sum" else {key: count for key, (_, count) in latest.items()}
    for key, count in merged_counts.items():
        key_field, d, territory, source_type, metric_value = key
        rows.append(
            {
                "Date": d,
                "Territory": territory,
                "Source Type": source_type,
                key_field: metric_value,
                "Counts": format_count(count),
            }
        )

    stats = {
        "instances": len(insts),
        "segments": segment_count,
        "raw_rows": raw_rows,
        "collapsed_rows": len(rows),
        "duplicate_keys": sum(1 for seen in key_instances.values() if len(seen) > 1),
        "duplicate_versions": sum(max(0, len(seen) - 1) for seen in key_instances.values()),
        "first_instance": min(processing_dates) if processing_dates else "",
        "last_instance": max(processing_dates) if processing_dates else "",
        "merge_mode": merge_mode,
    }
    return cols, rows, stats


def in_range(d: str, start: str, end: str) -> bool:
    return bool(d) and start <= d <= end


def date_axis(start: str, end: str) -> list[str]:
    s = date.fromisoformat(start)
    e = date.fromisoformat(end)
    out, cur = [], s
    while cur <= e:
        out.append(cur.isoformat())
        cur += timedelta(days=1)
    return out


def write_metric(folder: str, source_token: str, period: str, daily: dict, axis: list[str],
                 markets: list[str], dry: bool, covered: tuple[str, str] | None = None):
    """daily[date][market] = value -> CSV Date,<markets> trên trục ngày.

    `covered` = (ngày đầu, ngày cuối) mà BẢN BÁO CÁO thực sự phủ. Ngày nằm NGOÀI khoảng đó
    được ghi TRỐNG, không ghi 0: report ONGOING của Apple chỉ giữ ~7 tháng gần nhất, nên điền
    0 cho phần ngoài phạm vi làm "không có dữ liệu" trông y hệt "không có lượt cài" và mọi so
    sánh cùng kỳ lệch im lặng. Trong khoảng phủ thì 0 vẫn là 0 thật.
    """
    out = OUT_DIR / folder / f"{folder}_iOS_{source_token}_api_{period}.csv"
    nonzero = sum(1 for d in axis if any(daily.get(d, {}).get(m) for m in markets))
    lo, hi = covered if covered else (None, None)
    outside = sum(1 for d in axis if lo and hi and not (lo <= d <= hi))
    note = f", {outside} ngày ngoài phạm vi báo cáo → để TRỐNG" if outside else ""
    print(f"  {'[dry] ' if dry else ''}{out.relative_to(ROOT)}  ({len(axis)} ngày, {nonzero} ngày có data{note})")
    if dry:
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Date"] + markets)
        for d in axis:
            if lo and hi and not (lo <= d <= hi):
                w.writerow([d] + ["" for _ in markets])
                continue
            w.writerow([d] + [int(daily.get(d, {}).get(m, 0)) for m in markets])


def main() -> int:
    ap = argparse.ArgumentParser(description="Pull iOS ASO (impression/PPV/install by source×market) from ASC snapshot.")
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--access", choices=["snapshot", "ongoing"], default="snapshot", help="ASC report access type (default: snapshot)")
    ap.add_argument("--start", required=True, help="YYYY-MM-DD")
    ap.add_argument("--end", default="9999-12-31", help="YYYY-MM-DD (default: latest available)")
    ap.add_argument("--markets", default=",".join(MARKETS))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    markets = [m.strip().upper() for m in args.markets.split(",") if m.strip()]
    if args.access == "ongoing":
        end_label = args.end if args.end != "9999-12-31" else "latest"
        period = f"ongoing_{args.start}_{end_label}"
    else:
        period = f"{args.start[:7]}_{args.end[:7]}" if args.end != "9999-12-31" else f"{args.start[:7]}_latest"

    key_id, p8, issuer_id = load_asc_cfg()
    cl = Client(make_token(key_id, p8, issuer_id))
    reports = find_ongoing_report_ids(cl) if args.access == "ongoing" else find_snapshot_report_ids(cl)
    print(f"{args.access.title()} reports: {list(reports)}")

    # results[(folder, token)][date][market] = value
    results: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
    max_date = args.start
    seen_data_dates: set[str] = set()

    # --- Discovery & Engagement: Impression + Page view ---
    disc_id = reports.get("App Store Discovery and Engagement Detailed")
    if disc_id:
        if args.access == "ongoing":
            _, rows, stats = fetch_ongoing_report_rows(cl, disc_id, merge_mode="latest")
            print(
                "Discovery&Engagement: "
                f"{stats['collapsed_rows']} collapsed rows ({stats['raw_rows']} raw), "
                f"{stats['instances']} instances {stats.get('first_instance', '')}..{stats.get('last_instance', '')}, "
                f"{stats['segments']} segments, "
                f"{stats['duplicate_keys']} duplicate keys across instances ({stats['duplicate_versions']} older versions ignored, mode=latest)"
            )
        else:
            _, rows = fetch_report_rows(cl, disc_id)
            print(f"Discovery&Engagement: {len(rows)} rows")
        for r in rows:
            d = r.get("Date", "")
            if d:
                seen_data_dates.add(d)
            token = SOURCE_TOKEN.get(r.get("Source Type", ""))
            terr = r.get("Territory", "")
            if not token or terr not in markets or not in_range(d, args.start, args.end):
                continue
            folder = next((f for f, ev in DISCOVERY_METRICS if ev == r.get("Event")), None)
            if not folder:
                continue
            try:
                results[(folder, token)][d][terr] += float(r.get("Counts", "0") or 0)
                max_date = max(max_date, d)
            except ValueError:
                pass

    # --- Downloads Detailed: installs (First-time download only) ---
    dl_id = reports.get("App Downloads Detailed")
    if dl_id:
        if args.access == "ongoing":
            _, rows, stats = fetch_ongoing_report_rows(cl, dl_id, merge_mode="latest")
            print(
                "Downloads Detailed: "
                f"{stats['collapsed_rows']} collapsed rows ({stats['raw_rows']} raw), "
                f"{stats['instances']} instances {stats.get('first_instance', '')}..{stats.get('last_instance', '')}, "
                f"{stats['segments']} segments, "
                f"{stats['duplicate_keys']} duplicate keys across instances ({stats['duplicate_versions']} older versions ignored, mode=latest)"
            )
        else:
            _, rows = fetch_report_rows(cl, dl_id)
            print(f"Downloads Detailed: {len(rows)} rows")
        for r in rows:
            d = r.get("Date", "")
            if d:
                seen_data_dates.add(d)
            token = SOURCE_TOKEN.get(r.get("Source Type", ""))
            terr = r.get("Territory", "")
            if not token or terr not in markets or not in_range(d, args.start, args.end):
                continue
            if r.get("Download Type") != "First-time download":
                continue
            try:
                results[("Install", token)][d][terr] += float(r.get("Counts", "0") or 0)
                max_date = max(max_date, d)
            except ValueError:
                pass

    covered: tuple[str, str] | None = None
    if args.access == "ongoing":
        in_range_dates = sorted(d for d in seen_data_dates if in_range(d, args.start, args.end))
        if in_range_dates:
            max_date = max(max_date, in_range_dates[-1])
        if seen_data_dates:
            first_data = min(seen_data_dates)
            last_data = max(seen_data_dates)
            print(f"ONGOING data dates available: {first_data} .. {last_data}")
            # Phạm vi báo cáo THẬT — dùng để ghi trống phần ngoài, thay vì 0.
            covered = (max(first_data, args.start), last_data)
            if first_data > args.start:
                print(f"WARNING: ONGOING earliest data date {first_data} is after requested start {args.start}")
                print("         → ngày trước mốc đó sẽ để TRỐNG trong CSV (không phải 0).")

    axis = date_axis(args.start, max_date)
    print(f"\nDate axis: {axis[0]} .. {axis[-1]} ({len(axis)} ngày)")
    written = []
    for (folder, token) in sorted(results.keys()):
        write_metric(folder, token, period, results[(folder, token)], axis, markets, args.dry_run,
                     covered=covered)
        written.append(f"{folder}/{token}")

    print("\n=== TÓM TẮT ===")
    print(f"Đã ghi ({len(written)}): {', '.join(written)}")
    print(f"Latest data date: {max_date}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
