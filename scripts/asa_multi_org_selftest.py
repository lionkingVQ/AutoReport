#!/usr/bin/env python3
"""Tự kiểm offline — sản phẩm Apple Ads chạy ở NHIỀU tài khoản (`asa_extra_credentials`).

Không mạng, không chạm Raw Data: thay `list_campaigns` / `fetch_daily_report` bằng bản giả, kéo qua
`pull_campaign_daily_multi` + `collect_campaign_work` rồi kiểm bốn điều:
  1. số dòng + chi tiêu = TỔNG hai tài khoản (không mất một bên, không đếm đôi);
  2. độ phủ đối chiếu trên tổng hai tài khoản, ra OK;
  3. cùng một campaignId ở hai tài khoản → dừng (không gộp đôi);
  4. `extra_sources_for` chỉ gắn tài khoản phụ khi --config là chìa MẶC ĐỊNH của sản phẩm.
Chạy:  python scripts/asa_multi_org_selftest.py     (exit 0 = đạt)
"""
from __future__ import annotations

import os
import sys
import tempfile
from datetime import date
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import registry  # noqa: E402

# Sản phẩm dùng để thử = sản phẩm đang hoạt động ĐẦU TIÊN có khai asa_adam_id (đọc lúc chạy, không gõ cứng mã nào).
CODE = next(c for c in registry.project_codes(active_only=True) if registry.project_field_or_none("asa_adam_id", c))
ADAM = str(registry.project_field("asa_adam_id", CODE))
os.environ["PROJECT_CODE"] = CODE

import asa_pull as a  # noqa: E402

CAMPAIGNS = {
    "A": [{"campaignId": "1", "campaignName": f"KR_{CODE}_a", "adamId": ADAM},
          {"campaignId": "2", "campaignName": "KR_ZZZ_other", "adamId": "999"}],  # app khác → phải bị gạn
    "B": [{"campaignId": "3", "campaignName": f"TW_{CODE}_b", "adamId": ADAM}],
}
SPEND = {"1": "10.5", "3": "20.25", "2": "7"}
FAILS: list[str] = []


def chk(label: str, ok: bool, detail: str = "") -> None:
    print(("PASS  " if ok else "FAIL  ") + label + (f" — {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(label)


def _fake_list(client, org_id, limit=1000):
    return [dict(c) for c in CAMPAIGNS[org_id]]


def _fake_report(client, *, org_id, path, level, label, start, end, campaign_id_filter=None):
    rows = [{"date": "2026-11-10", "campaignId": c["campaignId"], "localSpend": SPEND[c["campaignId"]],
             "impressions": 100, "taps": 10, "totalInstalls": 4, "currency": "USD"}
            for c in CAMPAIGNS[org_id]]
    if campaign_id_filter:
        rows = [r for r in rows if r["campaignId"] in set(campaign_id_filter)]
    return rows, None


def main() -> int:
    a.list_campaigns, a.fetch_daily_report = _fake_list, _fake_report
    projects = (CODE,)
    start = end = date(2026, 11, 10)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "x" / "Cleaned" / "asa.csv"
        n_camp, n_rows, spend = a.pull_campaign_daily_multi(
            object(), org_id="A", extra_sources=[(object(), "B")], start=start, end=end,
            out_path=out, projects=projects, coverage_check=True)
        chk("gộp 2 tài khoản: 2 dòng (campaign 1 + 3), campaign app khác bị gạn", n_rows == 2 and n_camp == 2,
            f"campaigns={n_camp} rows={n_rows}")
        chk("chi tiêu = tổng hai tài khoản (30,75), không đếm đôi", spend == Decimal("30.75"), str(spend))
        ledger = (Path(tmp) / "x" / "_pull_coverage.json").read_text(encoding="utf-8")
        chk("độ phủ ghi nhận trên tổng hai tài khoản (OK)", '"asa"' in ledger and "OK" in ledger.upper())

    CAMPAIGNS["B"] = [{"campaignId": "1", "campaignName": f"TW_{CODE}_dup", "adamId": ADAM}]
    try:
        a.collect_campaign_work(object(), "A", [(object(), "B")], projects)
        chk("campaignId trùng giữa hai tài khoản → dừng", False, "không báo lỗi")
    except SystemExit as exc:
        chk("campaignId trùng giữa hai tài khoản → dừng", "có ở cả org" in str(exc))

    chk("--config không phải chìa mặc định → không gắn tài khoản phụ",
        a.extra_sources_for(projects, config_path=Path(tmp) / "khac.json", primary_org="173550") == [])
    chk("không có --project → không gắn tài khoản phụ",
        a.extra_sources_for(None, config_path=a.DEFAULT_CONFIG, primary_org="173550") == [])

    print(f"\n{'ĐẠT' if not FAILS else 'KHÔNG ĐẠT'} — {len(FAILS)} lỗi")
    return 1 if FAILS else 0


if __name__ == "__main__":
    raise SystemExit(main())
