#!/usr/bin/env python3
"""Pull số liệu hiệu suất In-App Event của app khai trong config/projects.json (chỉ ĐỌC).

Nguồn: Analytics Reports API, báo cáo ONGOING "App Store Discovery and Engagement Detailed".
Báo cáo này có dòng `Page Type = In-app event`, `Page Title` = tên event (ngôn ngữ chính),
`Event` = Impression | Page view | Tap, `Engagement Type` = Get | Open | Re-download | Share.
Lấy instance DAILY và MONTHLY, ghi cột `Granularity`: MONTHLY của tháng đầu phủ các event chạy trước khi có DAILY.
KHÔNG cộng DAILY với MONTHLY của cùng ngày (nhân đôi số); WEEKLY bỏ qua.

Ghi ra products/<MÃ>/product-info/asc-inapp-events/analytics/:
  event_engagement_<MÃ>_<từ>_<đến>.csv         (chỉ dòng In-app event, có cột Granularity)
  _coverage.json                               (ngày có instance, số segment, lỗi)

CLI:
  PROJECT_CODE=AA python scripts/asc_inapp_events_perf_pull.py
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import sys
from pathlib import Path

from asc_pull import APP_ID, BASE, Client, load_asc_cfg, make_token

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import product_info_dir  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = product_info_dir("asc-inapp-events") / "analytics"
REPORT_NAME = "App Store Discovery and Engagement Detailed"
KEEP = ["Granularity", "ProcessingDate", "Date", "Page Title", "Event", "Engagement Type", "Source Type", "Source Info", "Territory", "Device", "Platform Version", "Counts", "Unique Counts"]


def pull() -> dict:
    key_id, p8, issuer_id = load_asc_cfg()
    cl = Client(make_token(key_id, p8, issuer_id))
    reqs = cl.get_all_data(f"{BASE}/apps/{APP_ID}/analyticsReportRequests?limit=50")
    rows: list[dict] = []
    cov = {"instances": [], "errors": []}
    seen_instances: set[str] = set()
    for r in reqs:
        if (r.get("attributes") or {}).get("accessType") != "ONGOING":
            continue
        for rep in cl.get_all_data(f"{BASE}/analyticsReportRequests/{r['id']}/reports?limit=200"):
            if (rep.get("attributes") or {}).get("name") != REPORT_NAME:
                continue
            for inst in cl.get_all_data(f"{BASE}/analyticsReports/{rep['id']}/instances?limit=200"):
                ia = inst.get("attributes") or {}
                if ia.get("granularity") not in ("DAILY", "MONTHLY") or inst["id"] in seen_instances:
                    continue
                seen_instances.add(inst["id"])
                n_before = len(rows)
                try:
                    for seg in cl.get_all_data(f"{BASE}/analyticsReportInstances/{inst['id']}/segments?limit=50"):
                        txt = cl.download_text(seg["attributes"]["url"])
                        for row in csv.DictReader(io.StringIO(txt), delimiter="\t"):
                            if row.get("Page Type") == "In-app event":
                                rows.append({"Granularity": ia.get("granularity"), "ProcessingDate": ia.get("processingDate"), **{k: row.get(k, "") for k in KEEP[2:]}})
                except SystemExit as exc:  # download_text báo lỗi bằng SystemExit
                    cov["errors"].append({"instance": inst["id"], "error": str(exc)})
                cov["instances"].append({"granularity": ia.get("granularity"), "processingDate": ia.get("processingDate"), "rows": len(rows) - n_before})
    dates = sorted({r["Date"] for r in rows if r["Date"]})
    cov["dateMin"], cov["dateMax"] = (dates[0], dates[-1]) if dates else ("", "")
    cov["rows"] = len(rows)
    cov["generatedAt"] = dt.datetime.now(dt.timezone.utc).isoformat()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    code = OUT_DIR.parents[2].name  # products/<MÃ>/product-info/asc-inapp-events/analytics
    out = OUT_DIR / f"event_engagement_{code}_{cov['dateMin']}_{cov['dateMax']}.csv"
    with out.open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=KEEP)
        w.writeheader()
        w.writerows(rows)
    (OUT_DIR / "_coverage.json").write_text(json.dumps(cov, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    cov["out"] = str(out.relative_to(ROOT)).replace("\\", "/")
    return cov


def main() -> int:
    argparse.ArgumentParser(description="Pull hiệu suất In-App Event từ ASC Analytics (chỉ đọc).").parse_args()
    cov = pull()
    print(f"ASC event engagement: rows={cov['rows']} date={cov['dateMin']}..{cov['dateMax']} "
          f"instances={len(cov['instances'])} errors={len(cov['errors'])} out={cov['out']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
