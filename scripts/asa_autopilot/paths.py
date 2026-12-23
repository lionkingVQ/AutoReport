"""paths — mọi đường dẫn của ASA Autopilot, qua scripts/product.py (gốc sản phẩm) — KHÔNG hardcode.

Gốc repo theo `registry.repo_root()` (biến CLAUDE_PROJECT_DIR đổi được → selftest dựng gốc giả)."""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402


def _product():
    import product
    return product


def _registry():
    import registry
    return registry


def repo_root() -> Path:
    return _registry().repo_root()


def policy_path() -> Path:
    return repo_root() / "config" / M.POLICY_FILE


def control_path(code: str) -> Path:
    return _product().product_info_dir(M.CONTROL_SUBDIR, code=code) / M.CONTROL_FILE


def audit_dir(code: str, ensure: bool = False) -> Path:
    return _product().audited_dir(M.AUDIT_SUBDIR, code=code, ensure=ensure)


def ledger_dir(code: str, ensure: bool = False) -> Path:
    p = audit_dir(code) / M.LEDGER_SUBDIR
    if ensure:
        p.mkdir(parents=True, exist_ok=True)
    return p


def writer_log_dir(code: str | None, ensure: bool = False) -> Path:
    p = (audit_dir(code) if code else portfolio_audit_dir()) / M.WRITER_LOG_SUBDIR
    if ensure:
        p.mkdir(parents=True, exist_ok=True)
    return p


def evidence_dir(code: str, ensure: bool = False) -> Path:
    p = audit_dir(code) / M.EVIDENCE_SUBDIR
    if ensure:
        p.mkdir(parents=True, exist_ok=True)
    return p


def kill_file(code: str) -> Path:
    """File dừng khẩn (tạo bằng `run.py kill`); có mặt = G01 BLOCK. Không cần khoá để tạo."""
    return audit_dir(code) / "KILL"


def portfolio_audit_dir(ensure: bool = False) -> Path:
    return _product().portfolio_dir("Audited", M.AUDIT_SUBDIR, ensure=ensure)


def secrets_dir() -> Path:
    return repo_root().joinpath(*M.SECRETS_SUBDIR)


def cleaned_dir(code: str) -> Path:
    """asa_pull.py: asa_campaign_daily_usd_<MÃ>_*, asa_adgroup_daily_usd_<MÃ>_*, asa_api_keywords_<MÃ>_*."""
    return _product().raw_dir("UA", "Paid Ads", "Cleaned", code=code)


def asa_raw_dir(code: str) -> Path:
    """asa_change_history_<adAccountId>_<MÃ>_*.csv (asa_change_history_pull.py) + asa_settings_<MÃ>_<ngày>.csv
    (snapshot)."""
    return _product().raw_dir("UA", "Paid Ads", "ASA", code=code)


CHANGE_HISTORY_LEDGER = "asa_change_history_coverage.json"


def change_history_ledger() -> Path:
    """Sổ độ phủ change history (asa_change_history_pull.py) — Portfolio, khoá theo adAccountId, mỗi mục mang org_id +
    status; chỉ được ghi khi lượt kéo đối chiếu khớp. Bằng chứng 'đã kéo tới ngày X' kể cả khi không có thay đổi."""
    return _product().portfolio_dir("Raw Data", "UA", "Paid Ads", "ASA") / CHANGE_HISTORY_LEDGER


def coverage_file(code: str) -> Path:
    return _product().raw_dir("UA", "Paid Ads", code=code) / "_pull_coverage.json"


def snapshot_path(code: str, day: date) -> Path:
    return asa_raw_dir(code) / f"{M.SNAPSHOT_PREFIX}{code}_{day.isoformat()}.csv"


def product_pages_path(code: str, day: date) -> Path:
    """Danh sách Custom Product Page Apple Ads thấy được cho app (asa_settings_snapshot.py, v1 /product-pages)."""
    return asa_raw_dir(code) / f"{M.PRODUCT_PAGES_PREFIX}{code}_{day.isoformat()}.csv"


def asc_cpp_manifest(code: str) -> Path:
    """Manifest CPP của App Store Connect (asc_cpp_pull.py) — locale từng CPP."""
    return _product().raw_dir("UA", "ASO", "App Store Connect", "CPP", code=code) / "manifest.json"


def export_dir(code: str, ensure: bool = False) -> Path:
    """Bản sổ đã làm sạch (xuất tuần) — knowledge-base/actions/asa-autopilot/ của sản phẩm."""
    return _product().kb_dir("actions", M.AUDIT_SUBDIR, code=code, ensure=ensure)


def portfolio_raw_dir() -> Path:
    """asa_portfolio_pull.py: asa_pf_searchterms_*, asa_pf_sov_*, asa_pf_bids_*, asa_pf_negatives_*."""
    return _product().portfolio_dir("Raw Data", "UA", "Paid Ads", "ASA Portfolio")


def perf_dir(code: str, year: int) -> Path:
    """<prefix>productPerf_daily_<năm>.csv (powerbi_api_productperf.py)."""
    return _product().raw_dir("Product Performance Metrics", str(year), code=code)


def busmetrics_dir(code: str, year: int) -> Path:
    """<prefix>busMetrics_<MKT>_iOS_Q<q>_<năm>.csv — cột `User Ads`."""
    return _product().raw_dir("Business Metrics", str(year), code=code)


def reports_dir(code: str, ensure: bool = False) -> Path:
    return _product().reports_dir("UA", code=code, ensure=ensure)


def file_prefix(code: str) -> str:
    return _product().file_prefix(code)
