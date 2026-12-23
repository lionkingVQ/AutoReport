#!/usr/bin/env python3
"""Automate the Power BI Business Metrics export through the browser UI.

This script intentionally drives Power BI Service with Playwright instead of
calling private/export APIs. The Microsoft 365 login remains human-in-the-loop:
run `--login` once in a visible browser, then headless `--pull` reuses the
saved storage state from `.secrets/pbi_session_state.json`.
"""

from __future__ import annotations

import argparse
import calendar
import csv
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import uuid
import warnings
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Iterable

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402
from registry import market_codes, project_display_names  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()
FP = file_prefix(PROJECT)

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
REPORT_URL = (
    "https://app.powerbi.com/groups/e7b91dae-f0e2-4403-b529-43df8e5f8809/"
    "reports/7601a839-22b5-4cde-8fc9-c2b8c919f15a"
)
GROUP_ID = "e7b91dae-f0e2-4403-b529-43df8e5f8809"
REPORT_ID = "7601a839-22b5-4cde-8fc9-c2b8c919f15a"
SECRETS_DIR = REPO_ROOT / ".secrets"
STATE_FILE = SECRETS_DIR / "pbi_session_state.json"
# Credential tài khoản DÙNG CHUNG (commit vào repo cho zero-setup — tài khoản read-only, không bí mật).
# Session cookie (.secrets/pbi_session_state.json) chỉ là cache runtime, tự tạo lại từ credential này.
CREDENTIALS_FILE = REPO_ROOT / "config" / "powerbi-credentials.json"
PROJECTS_CONFIG_FILE = REPO_ROOT / "config" / "powerbi_projects.json"
BM_ROOT = raw_dir("Business Metrics", code=PROJECT)
# Thu muc nhap cua phien Claude: <temp>/claude/<slug-repo>/<ma-phien>/scratchpad.
# KHONG gan cung slug cua mot may (no mang ca ten san pham lan duong dan cua mot nguoi):
# nguoi khac pull repo ve co slug khac va se bi tu choi duong ghi hop le.
TEMP_CLAUDE_SCRATCH_ROOT = Path(tempfile.gettempdir()) / "claude"
POWERBI_DEBUG_ROOT = REPO_ROOT / "scratchpad" / "powerbi_pull" / "debug"
# Bảng tên↔mã dựng từ config/projects.json (nguồn sự thật duy nhất), KHÔNG gõ cứng tên
# sản phẩm: gõ cứng thì sản phẩm khác lặng lẽ mang nhãn + mã của sản phẩm đầu tiên.
def _registry_project_codes() -> dict:
    return project_display_names()


def _registry_default_project() -> str:
    codes = _registry_project_codes()
    focused = focus()
    for name, code in codes.items():
        if code == focused:
            return name
    raise PowerBIAbort(
        f"Dự án đang chạy ({focused}) chưa khai `name`/`powerbi_name` trong "
        "config/projects.json nên không biết nó hiện tên gì trên báo cáo BI."
    )

LOGIN_TIMEOUT_MS = 1_200_000
NAV_TIMEOUT_MS = 120_000
RENDER_TIMEOUT_MS = 180_000
DOWNLOAD_TIMEOUT_MS = 300_000

MORE_OPTIONS_RE = re.compile(r"(More options|Xem th.m|T.y ch.n kh.c|Th.m t.y ch.n|Options|\.{3}|…)", re.I)
EXPORT_DATA_RE = re.compile(r"(Export data|Xu.t d. li.u)", re.I)
UNDERLYING_RE = re.compile(r"(Underlying data|D. li.u c. b.n|D. li.u chi ti.t)", re.I)
SUMMARIZED_RE = re.compile(r"(Summarized data|Data with current layout|D. li.u t.m t.t|b. c.c hi.n t.i)", re.I)
EXPORT_BUTTON_RE = re.compile(r"^(Export|Xuất)$", re.I)
YES_RE = re.compile(r"^(Yes|Có)$", re.I)
DISMISS_RE = re.compile(r"^(OK|Close|Đóng|Dong|Got it|Đã hiểu|Da hieu)$", re.I)
FORMAT_LABEL_RE = re.compile(r"(File format|Format|Định dạng|Định dạng tệp)", re.I)
VISUAL_KIND_RE = re.compile(r"(table|matrix|bảng|ma trận|business|metric|month|country|platform)", re.I)
BUSMETRICS_TERMS = ("month_year", "country", "platform", "re", "iap", "purchase mobile", "purchase web", "admob")
BUSMETRICS_EXPORT_METRICS = (
    "Re",
    "IAP",
    "Purchase Mobile",
    "Purchase Web",
    "Admob",
    "Số Đơn",
    "ARPU",
    "%CR_Tổng",
    "%CR_NU",
    "FO",
    "User Tổng",
    "New User Tổng",
    "Returning User",
    "User Ads",
    "User Organic",
    "ME Tổng",
    "CPI Tổng",
    "CPI Ads",
    "ME Ads Install",
    "ME Ads Non-Install",
    "Me/Re",
    "Thuế",
)
BUSMETRICS_EXPORT_COLUMNS = ("Month_Year", "Country", "Platform", *BUSMETRICS_EXPORT_METRICS)
DATE_INPUT_SELECTOR = (
    'input.date-slicer-datepicker, input.date-slicer-date, '
    'input[aria-description*="dd/MM/yyyy"], '
    'input[aria-label*="Ngày bắt đầu"], input[aria-label*="Ngày kết thúc"]'
)


class PowerBIAbort(RuntimeError):
    pass


class SessionExpired(PowerBIAbort):
    pass


@dataclass
class BrowserSession:
    browser: Any
    context: Any
    page: Any


@dataclass
class VisualTarget:
    frame: Any
    locator: Any
    token: str
    descriptor: dict[str, Any]


@dataclass
class ExportVerification:
    sheet_name: str
    row_count: int
    month_values: list[str]
    countries: list[str]
    platforms: list[str]
    columns: list[str]
    filter_caption: str
    filter_caption_row: int | None
    report_page: str | None


@dataclass
class GenericExportVerification:
    sheet_name: str
    row_count: int
    columns: list[str]
    sample_rows: list[dict[str, str]]


@dataclass(frozen=True)
class PowerBIProjectConfig:
    default_project: str
    project_codes: dict[str, str]


@dataclass(frozen=True)
class ProjectScope:
    project: str
    project_code: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export Business Metrics từ Power BI Service bằng Playwright.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    mode.add_argument(
        "--login",
        action="store_true",
        help="Mở Chromium có giao diện để đăng nhập Microsoft 365/MFA một lần rồi lưu session.",
    )
    mode.add_argument(
        "--list-visuals",
        action="store_true",
        help="Mở report bằng session đã lưu và in danh sách visual/table tìm thấy.",
    )
    mode.add_argument(
        "--pull",
        action="store_true",
        help="Export visual mục tiêu. Đây là mode mặc định nếu không chọn mode khác.",
    )
    parser.add_argument("--headed", action="store_true", help="Chạy browser có giao diện khi debug --pull/--list-visuals.")
    parser.add_argument(
        "--headless-login-check",
        action="store_true",
        help="Smoke test auth wall cho CI/headless: mở report không lưu session và xác nhận tới Microsoft login.",
    )
    parser.add_argument(
        "--login-hint",
        help="Email công ty để đi qua bước Power BI singleSignOn trước khi Microsoft 365/MFA hỏi tiếp.",
    )
    parser.add_argument("--visual", help="Tên/title/aria-label của visual cần export. Bỏ trống sẽ chọn table/matrix tốt nhất.")
    parser.add_argument("--visual-index", type=int, help="Chọn visual theo visual_index trong output --list-visuals (1-based).")
    parser.add_argument("--section", help="Power BI report page/section id, ví dụ d505190fbfe381b19d68.")
    parser.add_argument("--report-url", help="Full Power BI report URL cần mở thay cho URL BusMetrics mặc định.")
    parser.add_argument("--format", choices=("xlsx", "csv"), default="xlsx", help="Định dạng export. CSV có giới hạn dòng thấp hơn XLSX.")
    parser.add_argument("--data", choices=("underlying", "summarized"), default="underlying", help="Loại dữ liệu export.")
    parser.add_argument("--project", help="Tên project hiển thị trên report BusMetrics. Mặc định đọc từ config/powerbi_projects.json.")
    parser.add_argument(
        "--page",
        default=None,
        help="Tên Page Filter trong report cần chọn trước khi export. Mặc định không đổi Page Filter vì base report URL mở trang Bảng Số có flat BusMetrics grid.",
    )
    parser.add_argument("--all-platforms", action="store_true", help="Trước khi export, đặt slicer Platform về Chọn tất cả/All.")
    parser.add_argument("--month", help="Đặt slicer Date Range về trọn 1 tháng (YYYY-MM), vd 2026-05, trước khi export.")
    parser.add_argument("--start", help="Đặt slicer Date Range từ ngày này (YYYY-MM-DD); phải đi cùng --end và không dùng chung --month.")
    parser.add_argument("--end", help="Đặt slicer Date Range đến ngày này (YYYY-MM-DD); phải đi cùng --start và không dùng chung --month.")
    parser.add_argument("--year", type=int, help="Năm thư mục output dưới Raw Data/Business Metrics/.")
    parser.add_argument("--out", type=Path, help="File hoặc thư mục output, bắt buộc nằm trong Raw Data/Business Metrics/ hoặc scratchpad được phép.")
    parser.add_argument("--parse", action="store_true", help="Sau khi tải xong, chạy scripts/parse_busmetrics_v2.py --input <file>.")
    parser.add_argument("--render-timeout-ms", type=int, default=RENDER_TIMEOUT_MS, help="Timeout chờ report render.")
    parser.add_argument("--download-timeout-ms", type=int, default=DOWNLOAD_TIMEOUT_MS, help="Timeout chờ Power BI tạo file export.")
    return parser.parse_args()


def print_login_required() -> None:
    if load_credentials():
        print(
            "Tự đăng nhập thất bại. Kiểm tra email/mật khẩu trong config/powerbi-credentials.json "
            "(hoặc tài khoản đã bật thêm xác thực 2 lớp).",
            file=sys.stderr,
        )
    else:
        print(
            "Phiên Power BI đã hết hạn hoặc chưa có session cache. "
            "Cần người chạy 1 lần: python scripts/powerbi_pull.py --login",
            file=sys.stderr,
        )


def is_login_url(url: str) -> bool:
    value = (url or "").lower()
    return any(
        marker in value
        for marker in (
            "app.powerbi.com/singlesignon",
            "app.powerbi.com/signin",
            "route=login",
            "login.microsoftonline.com",
            "login.live.com",
            "login.microsoft.com",
            "microsoftonline.com/common/oauth2",
            "microsoftonline.com/organizations/oauth2",
        )
    )


def auth_wall_name(url: str) -> str:
    value = (url or "").lower()
    if "login.microsoftonline.com" in value or "login.microsoft.com" in value:
        return "Microsoft 365 login"
    if "app.powerbi.com/singlesignon" in value:
        return "Power BI singleSignOn email gate"
    return "login page"


def is_powerbi_url(url: str) -> bool:
    value = (url or "").lower()
    return "app.powerbi.com" in value


def report_id_from_url(report_url: str | None) -> str | None:
    match = re.search(r"/reports/([^/?#]+)", report_url or REPORT_URL)
    return match.group(1) if match else None


def page_has_expected_report(page, report_url: str | None = None) -> bool:
    target_report_id = report_id_from_url(report_url)
    if not target_report_id:
        return True
    urls = [page.url, *(frame.url for frame in all_frames(page))]
    return any(target_report_id in (url or "") and "/reports/" in (url or "") for url in urls)


def powerbi_blocker_message(page) -> str | None:
    patterns = [
        ("license_gate", re.compile(r"(Nâng cấp lên giấy phép Power BI trả phí|Upgrade to a paid Power BI license)", re.I)),
        ("access_gate", re.compile(r"(không có quyền truy nhập|do not have access|request access|yêu cầu quyền truy nhập)", re.I)),
    ]
    for frame in all_frames(page):
        try:
            text = frame.evaluate("() => (document.body?.innerText || '').replace(/\\s+/g, ' ').slice(0, 8000)")
        except PlaywrightError:
            continue
        for label, pattern in patterns:
            match = pattern.search(text or "")
            if match:
                return f"{label}: {normalize_text(match.group(0), 240)}"
    return None


def ensure_private_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    if os.name == "posix":
        os.chmod(path, 0o700)


def normalize_text(value: str | None, limit: int = 240) -> str:
    cleaned = re.sub(r"\s+", " ", value or "").strip()
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[: limit - 1].rstrip() + "…"


def fold_text(value: str | None) -> str:
    normalized = unicodedata.normalize("NFD", normalize_text(value, 10_000))
    normalized = "".join(ch for ch in normalized if unicodedata.category(ch) != "Mn")
    return normalized.replace("đ", "d").replace("Đ", "D").lower()


def is_custom_report_target(args: argparse.Namespace) -> bool:
    return bool(getattr(args, "section", None) or getattr(args, "report_url", None))


def is_default_busmetrics_target(args: argparse.Namespace) -> bool:
    return (
        not is_custom_report_target(args)
        and not getattr(args, "visual", None)
        and getattr(args, "visual_index", None) is None
    )


def resolve_report_url(args: argparse.Namespace | None = None) -> str:
    if args is None:
        return REPORT_URL
    report_url = (getattr(args, "report_url", None) or "").strip()
    section = (getattr(args, "section", None) or "").strip().strip("/")
    if report_url and section:
        raise PowerBIAbort("Chỉ dùng một trong --section hoặc --report-url.")
    if report_url:
        if not is_powerbi_url(report_url):
            raise PowerBIAbort("--report-url phải là URL app.powerbi.com.")
        return report_url
    if section:
        if "/" in section or "?" in section:
            raise PowerBIAbort("--section chỉ nhận id section, không nhận path/query.")
        return f"{REPORT_URL}/{section}?experience=power-bi"
    return REPORT_URL


def safe_slug(value: str, fallback: str = "custom") -> str:
    folded = fold_text(value)
    slug = re.sub(r"[^a-z0-9]+", "_", folded).strip("_")
    return slug[:80] or fallback


def unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    for index in range(1, 1000):
        candidate = path.with_name(f"{path.stem}_{index}{path.suffix}")
        if not candidate.exists():
            return candidate
    raise PowerBIAbort(f"Không tạo được file output duy nhất cho: {path}")


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def warn_project_config(message: str) -> None:
    print(f"Cảnh báo powerbi_projects.json: {message}", file=sys.stderr)


def load_powerbi_project_config() -> PowerBIProjectConfig:
    """Bảng tên-trên-báo-cáo-BI ↔ mã dự án.

    **Nguồn chuẩn: `config/projects.json`** (qua `registry.project_display_names()`), vì đó
    là nơi duy nhất khai danh mục sản phẩm. `config/powerbi_projects.json` chỉ còn là lớp
    **ghi đè tuỳ chọn** cho trường hợp tên hiện trên báo cáo BI khác tên sản phẩm; không có
    file đó là bình thường, không cảnh báo.

    Vì sao đổi (21/08/2026): trước đây bảng này lấy từ file ghi-đè (3 mã) và khi file thiếu
    thì rơi về một cặp tên-mã gõ cứng. Sản phẩm thứ tư kéo Business Metrics sẽ lặng lẽ mang
    nhãn + mã của sản phẩm đầu tiên, ghi ra `<MÃ SAI>_busMetrics_*` mà không báo lỗi gì.
    """
    codes = _registry_project_codes()
    default_project = _registry_default_project()

    override = {}
    if PROJECTS_CONFIG_FILE.exists():
        try:
            raw = json.loads(PROJECTS_CONFIG_FILE.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            warn_project_config(f"không đọc/parse được ({exc}); bỏ qua lớp ghi đè, dùng config/projects.json.")
            raw = None
        if isinstance(raw, dict):
            override = raw.get("project_codes") if isinstance(raw.get("project_codes"), dict) else {}
            named = raw.get("default_project")
            if isinstance(named, str) and named.strip():
                default_project = named.strip()
        elif raw is not None:
            warn_project_config("root không phải object; bỏ qua lớp ghi đè, dùng config/projects.json.")

    for name, code in override.items():
        name, code = str(name).strip(), str(code).strip()
        if name and code:
            codes[name] = code
    return PowerBIProjectConfig(default_project, codes)


def resolve_project_scope(project_name: str | None) -> ProjectScope:
    config = load_powerbi_project_config()
    project = (project_name or config.default_project).strip()
    if not project:
        raise PowerBIAbort("Project rỗng. Hãy truyền --project hoặc cấu hình default_project trong config/powerbi_projects.json.")
    try:
        project_code = config.project_codes[project]
    except KeyError as exc:
        raise PowerBIAbort(
            f"Project {project!r} chưa có code; thêm {project!r} vào config/powerbi_projects.json."
        ) from exc
    return ProjectScope(project=project, project_code=project_code)


def write_powerbi_diagnostics(page, reason: str) -> Path:
    """Write screenshot + DOM/text probes for render/login ambiguity."""
    POWERBI_DEBUG_ROOT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    base = unique_path(POWERBI_DEBUG_ROOT / f"{stamp}_{safe_slug(reason)}.json")
    png_path = base.with_suffix(".png")
    html_path = base.with_suffix(".html")
    try:
        page.screenshot(path=str(png_path), full_page=True, timeout=30_000)
    except PlaywrightError as exc:
        png_path = Path(f"screenshot_failed:{type(exc).__name__}:{exc}")

    frames: list[dict[str, Any]] = []
    for index, frame in enumerate(all_frames(page)):
        try:
            frame_state = frame.evaluate(
                """
                () => {
                  const visible = (el) => {
                    const r = el.getBoundingClientRect();
                    const s = getComputedStyle(el);
                    return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
                      s.visibility !== 'hidden' && s.display !== 'none';
                  };
                  const summarize = (sel) => [...document.querySelectorAll(sel)]
                    .filter(visible)
                    .slice(0, 25)
                    .map(el => ({
                      tag: el.tagName.toLowerCase(),
                      role: el.getAttribute('role') || '',
                      aria: el.getAttribute('aria-label') || '',
                      title: el.getAttribute('title') || '',
                      text: (el.innerText || el.textContent || '').trim().replace(/\\s+/g, ' ').slice(0, 220),
                    }));
                  return {
                    title: document.title,
                    bodyText: (document.body?.innerText || '').trim().replace(/\\s+/g, ' ').slice(0, 5000),
                    busy: summarize('[aria-busy="true"], [role="progressbar"], .spinner'),
                    buttons: summarize('button, [role="button"], [role="menuitem"]'),
                    visuals: summarize('[role="table"], [role="grid"], [role="region"], [role="group"], canvas, [aria-label]'),
                    html: document.documentElement.outerHTML,
                  };
                }
                """
            )
        except PlaywrightError as exc:
            frame_state = {"error": f"{type(exc).__name__}: {exc}"}
        html_file: str | None = None
        html = frame_state.pop("html", None) if isinstance(frame_state, dict) else None
        if html:
            frame_html_path = html_path.with_name(f"{html_path.stem}_frame{index}.html")
            frame_html_path.write_text(str(html), encoding="utf-8", errors="replace")
            html_file = display_path(frame_html_path)
        frames.append(
            {
                "index": index,
                "url": frame.url,
                "name": frame.name,
                "probe": frame_render_probe(frame),
                "html_file": html_file,
                "state": frame_state,
            }
        )

    data = {
        "reason": reason,
        "created_at": datetime.now().isoformat(),
        "page_url": page.url,
        "is_login_url": is_login_url(page.url),
        "is_powerbi_url": is_powerbi_url(page.url),
        "screenshot": display_path(png_path) if png_path.exists() else str(png_path),
        "frames": frames,
    }
    base.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Power BI diagnostics: {display_path(base)}", file=sys.stderr)
    return base


def is_allowed_scratchpad_path(path: Path) -> bool:
    resolved = path.resolve()
    repo_scratch = (REPO_ROOT / "scratchpad").resolve()
    if resolved == repo_scratch or repo_scratch in resolved.parents:
        return True

    root = TEMP_CLAUDE_SCRATCH_ROOT.resolve()
    try:
        rel = resolved.relative_to(root)
    except ValueError:
        return False
    parts = rel.parts
    # <slug-repo>/<ma-phien>/scratchpad/...
    return len(parts) >= 3 and parts[2].lower() == "scratchpad"


def resolve_output_path(args: argparse.Namespace, project_scope: ProjectScope | None = None) -> Path:
    custom_target = is_custom_report_target(args)
    if custom_target and args.out is None:
        raise PowerBIAbort("Khi dùng --section/--report-url, hãy truyền --out để tránh ghi nhầm vào output BusMetrics mặc định.")

    # Tên file mặc định theo THÁNG DATA (không phải ngày chạy) → kéo lại cùng tháng GHI ĐÈ,
    # mỗi tháng chỉ giữ 1 file xlsx gốc, không xếp chồng _1/_2.
    date_range = cli_date_range(args)
    if args.month:
        period = args.month
        try:
            year = args.year or int(args.month.split("-")[0])
        except ValueError:
            year = args.year or datetime.now().year
    elif date_range:
        start_date, end_date = date_range
        period = f"{start_date.isoformat()}_{end_date.isoformat()}"
        year = args.year or start_date.year
    else:
        period = datetime.now().strftime("%Y-%m")
        year = args.year or datetime.now().year
    if custom_target:
        target_label = args.section or "custom_report"
        default_name = f"{FP}powerbi_{safe_slug(target_label)}_{period}.{args.format}"
    else:
        if project_scope is None:
            project_scope = resolve_project_scope(getattr(args, "project", None))
        default_name = f"{project_scope.project_code}_busMetrics_pbiauto_{period}.{args.format}"

    bm_root = BM_ROOT.resolve()
    if args.out is None:
        # Output mặc định (lệnh vận hành): ghi đè file cùng tháng, KHÔNG uniquify.
        resolved = (BM_ROOT / str(year) / default_name).resolve()
        if not (resolved == bm_root or bm_root in resolved.parents):
            raise PowerBIAbort("Output mặc định phải nằm trong Raw Data/Business Metrics/.")
        resolved.parent.mkdir(parents=True, exist_ok=True)
        return resolved

    # --out tường minh (ad-hoc / đối chiếu): tôn trọng path user + giữ uniquify để không clobber.
    raw = args.out if args.out.is_absolute() else (REPO_ROOT / args.out)
    target = raw.resolve()
    if target.suffix.lower() not in (".xlsx", ".csv"):
        target = target / default_name
    elif target.suffix.lower() != f".{args.format}":
        raise PowerBIAbort(f"--out phải có đuôi .{args.format} khi --format {args.format}.")
    resolved = target.resolve()
    in_bm = resolved == bm_root or bm_root in resolved.parents
    in_scratchpad = is_allowed_scratchpad_path(resolved)
    if not (in_bm or in_scratchpad):
        raise PowerBIAbort("--out phải nằm trong Raw Data/Business Metrics/ hoặc scratchpad được phép.")
    resolved.parent.mkdir(parents=True, exist_ok=True)
    if is_custom_report_target(args) and in_bm:
        return resolved
    return unique_path(resolved)


def launch_session(playwright, *, headless: bool, storage_state: Path | None) -> BrowserSession:
    browser = playwright.chromium.launch(headless=headless)
    context_kwargs: dict[str, Any] = {
        "accept_downloads": True,
        "viewport": {"width": 1440, "height": 1000},
        "locale": "vi-VN",
        "timezone_id": "Asia/Ho_Chi_Minh",
    }
    if storage_state is not None:
        context_kwargs["storage_state"] = str(storage_state)
    context = browser.new_context(**context_kwargs)
    page = context.new_page()
    page.set_default_timeout(30_000)
    page.set_default_navigation_timeout(NAV_TIMEOUT_MS)
    return BrowserSession(browser=browser, context=context, page=page)


def close_session(session: BrowserSession) -> None:
    try:
        session.context.close()
    finally:
        session.browser.close()


def all_frames(page) -> list[Any]:
    return list(page.frames)


def click_optional_yes(page) -> bool:
    for frame in all_frames(page):
        for pattern in (YES_RE, DISMISS_RE):
            try:
                button = frame.get_by_role("button", name=pattern).first
                if button.is_visible(timeout=500):
                    button.click(timeout=2_000)
                    return True
            except PlaywrightError:
                continue
    return False


def submit_login_hint_if_present(page, login_hint: str | None) -> bool:
    if not login_hint:
        return False
    if "app.powerbi.com/singlesignon" not in (page.url or "").lower():
        return False
    for frame in all_frames(page):
        try:
            textbox = frame.get_by_role("textbox", name=re.compile(r"(Email|email|E-mail)", re.I)).first
            if textbox.is_visible(timeout=700):
                textbox.fill(login_hint, timeout=2_000)
                # Trang SSO email của Power BI chỉ có 1 ô + nút submit; nhấn Enter
                # đáng tin hơn là dò đúng chữ nút (nút có thể đổi label/không có role button).
                try:
                    textbox.press("Enter", timeout=2_000)
                except PlaywrightError:
                    click_by_role_or_text(
                        page,
                        re.compile(r"^(Submit|Gửi|Send|Next|Tiếp tục|Continue)$", re.I),
                        "Submit/Gửi",
                        roles=("button",),
                    )
                return True
        except PlaywrightError:
            continue
    return False


def frame_render_probe(frame) -> dict[str, Any]:
    try:
        return frame.evaluate(
            """
            () => {
              const visible = (el) => {
                const r = el.getBoundingClientRect();
                const s = getComputedStyle(el);
                return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
                  s.visibility !== 'hidden' && s.display !== 'none';
              };
              const visualish = [
                '[role="table"]',
                '[role="grid"]',
                '[role="region"]',
                '[role="group"]',
                '[aria-label*="visual" i]',
                '[aria-label*="table" i]',
                '[aria-label*="matrix" i]',
                '[aria-label*="bảng" i]',
                '[aria-label*="ma trận" i]',
                'canvas'
              ];
              const count = visualish
                .flatMap(sel => [...document.querySelectorAll(sel)])
                .filter(visible).length;
              const busy = [...document.querySelectorAll('[aria-busy="true"], [role="progressbar"]')]
                .some(visible);
              const bodyText = (document.body?.innerText || '').slice(0, 2000);
              return {
                visualishCount: count,
                busy,
                hasExportText: /Export data|Xuất dữ liệu|More options|Tùy chọn khác|Thêm tùy chọn/i.test(bodyText),
                hasPowerBIText: /Power BI|Microsoft/i.test(bodyText)
              };
            }
            """
        )
    except PlaywrightError:
        return {"visualishCount": 0, "busy": False, "hasExportText": False, "hasPowerBIText": False}


def report_has_rendered(page, report_url: str | None = None) -> bool:
    if is_login_url(page.url):
        return False
    if not is_powerbi_url(page.url):
        return False
    if not page_has_expected_report(page, report_url):
        return False
    probes = [frame_render_probe(frame) for frame in all_frames(page)]
    if any(probe.get("busy") for probe in probes):
        return False
    return any(probe.get("visualishCount", 0) > 0 for probe in probes)


def wait_for_report_render(page, timeout_ms: int, report_url: str | None = None) -> None:
    deadline = time.monotonic() + (timeout_ms / 1000)
    last_url = page.url
    while time.monotonic() < deadline:
        blocker = powerbi_blocker_message(page)
        if blocker:
            diagnostics = write_powerbi_diagnostics(page, blocker)
            raise PowerBIAbort(f"Power BI bị chặn bởi {blocker}; diagnostics={display_path(diagnostics)}")
        click_optional_yes(page)
        last_url = page.url
        if is_login_url(last_url):
            raise SessionExpired()
        if report_has_rendered(page, report_url):
            page.wait_for_timeout(2_000)
            return
        page.wait_for_timeout(1_000)
    diagnostics = write_powerbi_diagnostics(page, f"render_timeout_{timeout_ms // 1000}s")
    raise PowerBIAbort(
        f"Power BI chưa render xong sau {timeout_ms // 1000}s; "
        f"url={last_url!r}; diagnostics={display_path(diagnostics)}"
    )


def report_busy_signature(page) -> tuple[bool, str]:
    busy = False
    signatures: list[str] = []
    for frame in all_frames(page):
        try:
            probe = frame.evaluate(
                """
                () => {
                  const visible = (el) => {
                    const r = el.getBoundingClientRect();
                    const s = getComputedStyle(el);
                    return r.width > 0 && r.height > 0 &&
                      s.visibility !== 'hidden' && s.display !== 'none';
                  };
                  const busy = [...document.querySelectorAll('[aria-busy="true"], [role="progressbar"], .spinner')]
                    .some(visible);
                  const text = (document.body?.innerText || '')
                    .replace(/\\s+/g, ' ')
                    .slice(0, 2500);
                  return {busy, text};
                }
                """
            )
            busy = busy or bool(probe.get("busy"))
            signatures.append(str(probe.get("text") or ""))
        except PlaywrightError:
            continue
    return busy, "|".join(signatures)


def wait_for_report_idle(page, *, timeout_ms: int = 60_000, stable_seconds: float = 2.5) -> None:
    deadline = time.monotonic() + (timeout_ms / 1000)
    last_signature: str | None = None
    stable_since: float | None = None
    while time.monotonic() < deadline:
        if is_login_url(page.url):
            raise SessionExpired()
        busy, signature = report_busy_signature(page)
        now = time.monotonic()
        if not busy and signature == last_signature:
            if stable_since is None:
                stable_since = now
            if now - stable_since >= stable_seconds:
                return
        else:
            stable_since = None
            last_signature = signature
        page.wait_for_timeout(700)
    raise PowerBIAbort("Power BI chưa ổn định sau khi đổi filter/page; chưa export để tránh sai kỳ.")


def busmetrics_grid_present(page, *, expected_month: str | None = None) -> bool:
    for frame in all_frames(page):
        try:
            found = frame.evaluate(
                """
                ({expectedMonth}) => {
                  const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
                  const fold = (s) => norm(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
                  const visibleEnough = (el) => {
                    const r = el.getBoundingClientRect();
                    const s = getComputedStyle(el);
                    return r.width > 20 && r.height > 20 &&
                      s.visibility !== 'hidden' && s.display !== 'none';
                  };
                  const terms = ['month_year', 'country', 'platform', 're', 'iap', 'purchase mobile', 'purchase web', 'admob'];
                  for (const el of [...document.querySelectorAll('[role="grid"]')]) {
                    if (!visibleEnough(el)) continue;
                    const rawText = el.innerText || el.textContent || '';
                    const text = fold(rawText);
                    const score = terms.filter(term => text.includes(term)).length;
                    if (
                      score >= 6 &&
                      text.includes('month_year country platform') &&
                      (!expectedMonth || rawText.includes(expectedMonth))
                    ) return true;
                  }
                  return false;
                }
                """,
                {"expectedMonth": expected_month},
            )
            if found:
                return True
        except PlaywrightError:
            continue
    return False


def ensure_busmetrics_grid_rendered(page, *, timeout_ms: int = 90_000, expected_month: str | None = None) -> None:
    deadline = time.monotonic() + (timeout_ms / 1000)
    scrolls = [-2600, -2600, 900, 900, 1100, 1100, 1300, 1300, 1500, 1500, -900, 900]
    index = 0
    while time.monotonic() < deadline:
        if busmetrics_grid_present(page, expected_month=expected_month):
            return
        _scroll_to_render(page, delta_y=scrolls[index % len(scrolls)])
        index += 1
        page.wait_for_timeout(900)
        close_powerbi_overlays(page)
    raise PowerBIAbort(
        "Không render được grid BusMetrics thật "
        f"(role=grid, signature>=6{', Month_Year=' + expected_month if expected_month else ''}) sau khi đổi filter/page; "
        "đã dừng để tránh export nhầm visual."
    )


def find_slicer_combobox(page, field_name: str) -> tuple[Any, Any, str, dict[str, float]]:
    field_re = re.compile(rf"^{re.escape(field_name)}$", re.I)
    for frame in all_frames(page):
        try:
            combo = frame.get_by_role("combobox", name=field_re).first
            if not combo.is_visible(timeout=700):
                continue
            box = combo.bounding_box(timeout=2_000)
            if not box:
                continue
            current = normalize_text(combo.inner_text(timeout=1_000), 120)
            return frame, combo, current, box
        except PlaywrightError:
            continue
    raise PowerBIAbort(f"Không tìm thấy slicer/combobox {field_name!r} trong report.")


def get_dropdown_slicer_current(page, field_name: str) -> str:
    _frame, _combo, current, _box = find_slicer_combobox(page, field_name)
    return current


def open_slicer_dropdown(page, field_name: str) -> tuple[Any, dict[str, float], str]:
    frame, combo, current, box = find_slicer_combobox(page, field_name)
    for _ in range(3):
        try:
            expanded = (combo.get_attribute("aria-expanded", timeout=700) or "").lower()
            if expanded == "true":
                return frame, box, current
        except PlaywrightError:
            pass
        try:
            combo.click(position={"x": max(box["width"] - 8, 1), "y": max(box["height"] / 2, 1)}, timeout=3_000)
        except PlaywrightError:
            page.mouse.click(box["x"] + box["width"] - 8, box["y"] + box["height"] / 2)
        page.wait_for_timeout(900)
    try:
        expanded = (combo.get_attribute("aria-expanded", timeout=700) or "").lower()
    except PlaywrightError:
        expanded = ""
    if expanded != "true":
        raise PowerBIAbort(f"Không mở được dropdown slicer {field_name!r}.")
    return frame, box, current


def dropdown_slicer_state(frame, field_name: str) -> dict[str, Any]:
    return frame.evaluate(
        """
        ({fieldName}) => {
          const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
          const fold = (s) => norm(s).normalize('NFD')
            .replace(/[\\u0300-\\u036f]/g, '')
            .replace(/\\u0111/g, 'd')
            .replace(/\\u0110/g, 'D')
            .toLowerCase();
          const visible = (el) => {
            const r = el.getBoundingClientRect();
            const st = getComputedStyle(el);
            return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
              st.visibility !== 'hidden' && st.display !== 'none';
          };
          const combo = [...document.querySelectorAll('[role="combobox"][aria-expanded="true"]')]
            .filter(visible)
            .find(el => fold(el.getAttribute('aria-label') || '') === fold(fieldName));
          if (!combo) return {options: [], scroller: null};
          const cr = combo.getBoundingClientRect();
          const containers = [...document.querySelectorAll('.scrollbar-inner, .scroll-content, [role="listbox"]')]
            .filter(visible)
            .map(el => {
              const r = el.getBoundingClientRect();
              const dx = Math.abs((r.left + r.right) / 2 - (cr.left + cr.right) / 2);
              return {el, r, dx, area: r.width * r.height};
            })
            .filter(x => x.r.top >= cr.bottom - 8 && x.dx <= Math.max(260, cr.width * 2.2) && x.r.height >= 20)
            .sort((a, b) => a.dx - b.dx || a.r.top - b.r.top || b.area - a.area);
          const root = containers[0]?.el;
          if (!root) return {options: [], scroller: null};
          const rr = root.getBoundingClientRect();
          const options = [...root.querySelectorAll('[role="option"], .slicerItemContainer')]
            .filter(visible)
            .map(el => {
              const r = el.getBoundingClientRect();
              return {
                text: norm(el.innerText || el.textContent || el.getAttribute('title') || ''),
                title: norm(el.getAttribute('title') || ''),
                selected: el.getAttribute('aria-selected') || '',
                checked: el.getAttribute('aria-checked') || '',
                bbox: {x: r.x, y: r.y, width: r.width, height: r.height}
              };
            })
            .filter(x => x.text || x.title);
          return {
            options,
            scroller: {
              x: rr.x, y: rr.y, width: rr.width, height: rr.height,
              scrollTop: root.scrollTop, scrollHeight: root.scrollHeight, clientHeight: root.clientHeight
            }
          };
        }
        """,
        {"fieldName": field_name},
    )


def click_dropdown_slicer_option(frame, field_name: str, *, option_text: str | None = None, select_all: bool = False) -> str | None:
    return frame.evaluate(
        """
        ({fieldName, optionText, selectAll}) => {
          const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
          const fold = (s) => norm(s).normalize('NFD')
            .replace(/[\\u0300-\\u036f]/g, '')
            .replace(/\\u0111/g, 'd')
            .replace(/\\u0110/g, 'D')
            .toLowerCase();
          const visible = (el) => {
            const r = el.getBoundingClientRect();
            const st = getComputedStyle(el);
            return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
              st.visibility !== 'hidden' && st.display !== 'none';
          };
          const combo = [...document.querySelectorAll('[role="combobox"][aria-expanded="true"]')]
            .filter(visible)
            .find(el => fold(el.getAttribute('aria-label') || '') === fold(fieldName));
          if (!combo) return null;
          const cr = combo.getBoundingClientRect();
          const containers = [...document.querySelectorAll('.scrollbar-inner, .scroll-content, [role="listbox"]')]
            .filter(visible)
            .map(el => {
              const r = el.getBoundingClientRect();
              const dx = Math.abs((r.left + r.right) / 2 - (cr.left + cr.right) / 2);
              return {el, r, dx, area: r.width * r.height};
            })
            .filter(x => x.r.top >= cr.bottom - 8 && x.dx <= Math.max(260, cr.width * 2.2) && x.r.height >= 20)
            .sort((a, b) => a.dx - b.dx || a.r.top - b.r.top || b.area - a.area);
          const root = containers[0]?.el;
          if (!root) return null;
          const targetFold = fold(optionText || '');
          const nodes = [...root.querySelectorAll('[role="option"], .slicerItemContainer')]
            .filter(visible)
            .map(el => {
              const label = norm(el.innerText || el.textContent || el.getAttribute('title') || '');
              return {el, label, folded: fold(label)};
            });
          const target = selectAll
            ? nodes.find(x => x.folded.includes('chon tat ca') || x.folded.includes('select all'))
            : nodes.find(x => x.folded === targetFold);
          if (!target) return null;
          const r = target.el.getBoundingClientRect();
          const x = r.left + Math.min(Math.max(r.width / 2, 8), Math.max(r.width - 8, 8));
          const y = r.top + r.height / 2;
          for (const type of ['mouseover', 'mousedown', 'mouseup', 'click']) {
            target.el.dispatchEvent(new MouseEvent(type, {
              bubbles: true,
              clientX: x,
              clientY: y,
              buttons: type === 'mousedown' ? 1 : 0
            }));
          }
          try { target.el.click(); } catch (e) {}
          return target.label;
        }
        """,
        {"fieldName": field_name, "optionText": option_text, "selectAll": select_all},
    )


def wheel_open_slicer_dropdown(page, frame, field_name: str, delta_y: int) -> bool:
    state = dropdown_slicer_state(frame, field_name)
    scroller = state.get("scroller") if isinstance(state, dict) else None
    if not scroller:
        return False
    page.mouse.move(scroller["x"] + scroller["width"] / 2, scroller["y"] + min(scroller["height"] / 2, 100))
    page.mouse.wheel(0, delta_y)
    page.wait_for_timeout(250)
    return True


def mouse_click_visible_dropdown_option(
    page,
    frame,
    field_name: str,
    *,
    option_text: str | None = None,
    select_all: bool = False,
) -> str | None:
    state = dropdown_slicer_state(frame, field_name)
    target: dict[str, Any] | None = None
    for option in state.get("options", []):
        text = normalize_text(option.get("text") or option.get("title") or "", 120)
        folded = fold_text(text)
        if select_all:
            if "chon tat ca" in folded or "select all" in folded:
                target = option
                break
        elif option_text is not None and folded == fold_text(option_text):
            target = option
            break
    if not target:
        return None
    bbox = target.get("bbox") or {}
    page.mouse.click(bbox["x"] + bbox["width"] / 2, bbox["y"] + bbox["height"] / 2)
    return normalize_text(target.get("text") or target.get("title") or "", 120)


def choose_dropdown_slicer_option(page, field_name: str, option_text: str, *, display_name: str | None = None) -> bool:
    label = display_name or field_name
    current = get_dropdown_slicer_current(page, field_name)
    if fold_text(current) == fold_text(option_text):
        print(f"{label} filter: đã là {option_text}.")
        return False
    frame, _box, _current = open_slicer_dropdown(page, field_name)
    for _ in range(8):
        wheel_open_slicer_dropdown(page, frame, field_name, -300)
    seen: list[str] = []
    for _ in range(50):
        state = dropdown_slicer_state(frame, field_name)
        for option in state.get("options", []):
            text = normalize_text(option.get("text") or option.get("title") or "", 120)
            if text and text not in seen:
                seen.append(text)
        clicked = mouse_click_visible_dropdown_option(page, frame, field_name, option_text=option_text)
        if clicked:
            page.wait_for_timeout(2_000)
            current_after = get_dropdown_slicer_current(page, field_name)
            if fold_text(current_after) != fold_text(option_text):
                raise PowerBIAbort(f"{label} filter: đã click {option_text!r} nhưng hiện tại là {current_after!r}.")
            print(f"{label} filter: đã chọn {option_text}.")
            return True
        if not wheel_open_slicer_dropdown(page, frame, field_name, 100):
            break
    raise PowerBIAbort(
        f"Không tìm thấy option {option_text!r} trong slicer {field_name!r}. "
        f"Options đã thấy: {json.dumps(seen, ensure_ascii=False)}"
    )


def choose_dropdown_slicer_all(page, field_name: str, *, display_name: str | None = None) -> bool:
    label = display_name or field_name
    current = get_dropdown_slicer_current(page, field_name)
    if re.search(r"(Tất cả|Tất cả|All)", current, re.I):
        print(f"{label} filter: đã là tất cả.")
        return False
    frame, _box, _current = open_slicer_dropdown(page, field_name)
    for _ in range(8):
        wheel_open_slicer_dropdown(page, frame, field_name, -300)
    seen: list[str] = []
    for _ in range(30):
        state = dropdown_slicer_state(frame, field_name)
        for option in state.get("options", []):
            text = normalize_text(option.get("text") or option.get("title") or "", 120)
            if text and text not in seen:
                seen.append(text)
        clicked = mouse_click_visible_dropdown_option(page, frame, field_name, select_all=True)
        if clicked:
            page.wait_for_timeout(2_000)
            current_after = get_dropdown_slicer_current(page, field_name)
            if not re.search(r"(Tất cả|Tất cả|All)", current_after, re.I):
                raise PowerBIAbort(f"{label} filter: đã click 'Chọn tất cả' nhưng hiện tại là {current_after!r}.")
            print(f"{label} filter: đã chọn tất cả.")
            return True
        if not wheel_open_slicer_dropdown(page, frame, field_name, 100):
            break
    raise PowerBIAbort(
        f"Không chọn được 'Chọn tất cả' trong slicer {field_name!r}. "
        f"Options đã thấy: {json.dumps(seen, ensure_ascii=False)}"
    )


def collect_dropdown_slicer_options(page, field_name: str) -> list[str]:
    frame, _box, _current = open_slicer_dropdown(page, field_name)
    for _ in range(10):
        wheel_open_slicer_dropdown(page, frame, field_name, -400)
    seen: list[str] = []
    stagnant_steps = 0
    for _ in range(80):
        before = len(seen)
        state = dropdown_slicer_state(frame, field_name)
        for option in state.get("options", []):
            text = normalize_text(option.get("text") or option.get("title") or "", 120)
            if text and text not in seen and not re.search(r"^(Chọn tất cả|Tất cả|All)$", text, re.I):
                seen.append(text)
        if len(seen) == before:
            stagnant_steps += 1
        else:
            stagnant_steps = 0
        if stagnant_steps >= 8:
            break
        if not wheel_open_slicer_dropdown(page, frame, field_name, 100):
            break
    close_powerbi_overlays(page)
    return seen


def collect_busmetrics_button_slicers(frame) -> list[dict[str, Any]]:
    """Đọc các field-parameter slicer theo option universe, không theo visual_index."""
    try:
        return frame.evaluate(
            r"""
            () => {
              const norm = (s) => (s || '').trim().replace(/\s+/g, ' ');
              const fold = (s) => norm(s).normalize('NFD')
                .replace(/[\u0300-\u036f]/g, '')
                .replace(/đ/g, 'd')
                .replace(/Đ/g, 'D')
                .toLowerCase();
              const visibleEnough = (el) => {
                const r = el.getBoundingClientRect();
                const st = getComputedStyle(el);
                return r.width > 20 && r.height > 20 &&
                  st.visibility !== 'hidden' && st.display !== 'none';
              };
              const optionState = (el) => {
                for (const attr of ['aria-selected', 'aria-checked', 'aria-pressed']) {
                  const value = (el.getAttribute(attr) || '').toLowerCase();
                  if (value === 'true' || value === 'false') {
                    return {selected: value === 'true', signal: attr};
                  }
                }
                const input = el.matches('input') ? el : el.querySelector('input');
                if (input && typeof input.checked === 'boolean') {
                  return {selected: Boolean(input.checked), signal: 'input.checked'};
                }
                const checkbox = el.querySelector('.slicerCheckbox');
                if (checkbox) {
                  const classes = String(checkbox.className || '').split(/\s+/);
                  return {selected: classes.includes('selected'), signal: 'slicerCheckbox'};
                }
                return {selected: null, signal: ''};
              };
              const out = [];
              const visuals = [...document.querySelectorAll('.visualContainer')];
              for (let visualIndex = 0; visualIndex < visuals.length; visualIndex += 1) {
                const visual = visuals[visualIndex];
                if (!visibleEnough(visual)) continue;
                const optionNodes = [...new Set([
                  ...visual.querySelectorAll('.slicerItemContainer'),
                  ...visual.querySelectorAll('.individualItemContainer[role="option"]')
                ])];
                const options = optionNodes.map(el => {
                  const label = norm(
                    el.getAttribute('title') || el.innerText || el.textContent || el.getAttribute('aria-label') || ''
                  );
                  const state = optionState(el);
                  const r = el.getBoundingClientRect();
                  return {
                    label,
                    folded: fold(label),
                    selected: state.selected,
                    signal: state.signal,
                    bbox: {x: r.x, y: r.y, width: r.width, height: r.height}
                  };
                }).filter(item => item.label);
                const labels = new Set(options.map(item => item.folded));
                let kind = '';
                if (labels.size === 2 && labels.has('date') && labels.has('month_year')) {
                  kind = 'option_bs';
                } else if (
                  labels.size === 5 &&
                  ['date', 'month_year', 'country', 'platform', 'project'].every(label => labels.has(label))
                ) {
                  kind = 'option_dimension';
                } else if (
                  labels.size >= 22 &&
                  ['re', 'iap', 'user ads', 'user organic', 'me tong', 'cpi tong', 'cpi ads',
                   'me ads install', 'me ads non-install', 'me/re', 'thue'].every(label => labels.has(label))
                ) {
                  kind = 'option_bs1';
                }
                if (!kind) continue;
                const vr = visual.getBoundingClientRect();
                const title = norm(
                  visual.querySelector('.visualTitle, .slicer-header-text, h1, h2, h3, h4')?.innerText || ''
                );
                out.push({
                  kind,
                  dom_index: visualIndex,
                  title,
                  options,
                  bbox: {x: vr.x, y: vr.y, width: vr.width, height: vr.height},
                  viewport_height: window.innerHeight
                });
              }
              return out;
            }
            """
        )
    except PlaywrightError:
        return []


def find_busmetrics_button_slicer(
    page,
    kind: str,
    *,
    timeout_ms: int = 45_000,
) -> tuple[Any, dict[str, Any]]:
    deadline = time.monotonic() + (timeout_ms / 1000)
    scrolls = (-2600, -2600, 800, 800, 900, 900, 1100, 1100, -900, 900)
    scroll_index = 0
    last_seen: list[dict[str, Any]] = []
    while time.monotonic() < deadline:
        matches: list[tuple[Any, dict[str, Any]]] = []
        seen_summary: list[dict[str, Any]] = []
        for frame in all_frames(page):
            for candidate in collect_busmetrics_button_slicers(frame):
                seen_summary.append(
                    {
                        "kind": candidate.get("kind"),
                        "title": candidate.get("title"),
                        "options": [item.get("label") for item in candidate.get("options", [])],
                        "bbox": candidate.get("bbox"),
                    }
                )
                if candidate.get("kind") == kind:
                    matches.append((frame, candidate))
        last_seen = seen_summary
        if len(matches) == 1:
            frame, candidate = matches[0]
            unknown = [item.get("label") for item in candidate.get("options", []) if item.get("selected") is None]
            if unknown:
                raise PowerBIAbort(
                    f"Slicer {kind} có trạng thái option không đọc được: {unknown}; "
                    "đã dừng để không click mù."
                )
            return frame, candidate
        if len(matches) > 1:
            details = [
                {
                    "title": candidate.get("title"),
                    "bbox": candidate.get("bbox"),
                    "options": [item.get("label") for item in candidate.get("options", [])],
                }
                for _frame, candidate in matches
            ]
            raise PowerBIAbort(
                f"Tìm thấy nhiều slicer {kind} nên không thể chọn an toàn: "
                f"{json.dumps(details, ensure_ascii=False)}"
            )
        _scroll_to_render(page, delta_y=scrolls[scroll_index % len(scrolls)])
        scroll_index += 1
        page.wait_for_timeout(700)
    raise PowerBIAbort(
        f"Không tìm thấy slicer {kind} theo option universe; "
        f"các slicer đã thấy: {json.dumps(last_seen, ensure_ascii=False)}"
    )


def busmetrics_slicer_selected(candidate: dict[str, Any]) -> set[str]:
    return {
        str(item.get("label"))
        for item in candidate.get("options", [])
        if item.get("selected") is True
    }


def busmetrics_slicer_state_summary(candidate: dict[str, Any]) -> str:
    states = [
        f"{item.get('label')}={'on' if item.get('selected') else 'off'}[{item.get('signal') or '?'}]"
        for item in candidate.get("options", [])
    ]
    return ", ".join(states)


def click_busmetrics_slicer_option(
    page,
    kind: str,
    option_text: str,
    *,
    ctrl: bool = False,
    settle_ms: int = 800,
) -> None:
    frame, candidate = find_busmetrics_button_slicer(page, kind, timeout_ms=12_000)
    dom_index = candidate.get("dom_index")
    if not isinstance(dom_index, int):
        raise PowerBIAbort(f"Slicer {kind} không có dom_index để click an toàn.")
    visual = frame.locator(".visualContainer").nth(dom_index)
    option_nodes = visual.locator(
        ".slicerItemContainer, .individualItemContainer[role='option']"
    )
    matches: list[int] = []
    try:
        for index in range(option_nodes.count()):
            node = option_nodes.nth(index)
            label = node.get_attribute("title") or node.inner_text(timeout=1_500)
            if fold_text(label) == fold_text(option_text):
                matches.append(index)
    except (PlaywrightError, PlaywrightTimeoutError) as exc:
        raise PowerBIAbort(
            f"Không đọc được DOM option {kind}={option_text!r} trước khi click: {exc}"
        ) from exc
    if len(matches) != 1:
        raise PowerBIAbort(
            f"Slicer {kind}: cần đúng một DOM option {option_text!r}, tìm thấy {len(matches)}."
        )
    target = option_nodes.nth(matches[0])
    try:
        page.keyboard.press("Escape")
    except PlaywrightError:
        pass
    try:
        target.scroll_into_view_if_needed(timeout=5_000)
        target.click(modifiers=["Control"] if ctrl else [], timeout=8_000)
    except (PlaywrightError, PlaywrightTimeoutError) as exc:
        raise PowerBIAbort(
            f"Không click được DOM option {kind}={option_text!r}: {exc}"
        ) from exc
    page.wait_for_timeout(settle_ms)


def clear_busmetrics_multiselect(page, kind: str) -> bool:
    _frame, state = find_busmetrics_button_slicer(page, kind)
    selected = busmetrics_slicer_selected(state)
    if not selected:
        return False
    # Power BI: click thường vào một item đang chọn sẽ clear selection của multi-select slicer.
    anchor = next(item.get("label") for item in state.get("options", []) if item.get("selected") is True)
    click_busmetrics_slicer_option(page, kind, str(anchor), settle_ms=1_000)
    _frame, state = find_busmetrics_button_slicer(page, kind)
    selected = busmetrics_slicer_selected(state)
    if selected:
        # Fallback cho variant chỉ toggle item: Ctrl-click từng item còn lại, luôn re-read DOM.
        for label in list(selected):
            click_busmetrics_slicer_option(page, kind, label, ctrl=True, settle_ms=650)
            _frame, state = find_busmetrics_button_slicer(page, kind)
            if label in busmetrics_slicer_selected(state):
                raise PowerBIAbort(
                    f"Không clear được {kind}={label!r}; state={busmetrics_slicer_state_summary(state)}"
                )
    _frame, state = find_busmetrics_button_slicer(page, kind)
    if busmetrics_slicer_selected(state):
        raise PowerBIAbort(
            f"Slicer {kind} chưa clear hết: {busmetrics_slicer_state_summary(state)}"
        )
    return True


def select_busmetrics_multiselect_exact(
    page,
    kind: str,
    ordered_options: Iterable[str],
    *,
    force: bool = False,
) -> bool:
    ordered = list(ordered_options)
    target = set(ordered)
    _frame, state = find_busmetrics_button_slicer(page, kind)
    if busmetrics_slicer_selected(state) == target and not force:
        return False
    clear_busmetrics_multiselect(page, kind)
    expected: set[str] = set()
    for index, label in enumerate(ordered):
        before = set(expected)
        wanted = before | {label}
        for attempt in range(1, 4):
            click_busmetrics_slicer_option(page, kind, label, ctrl=index > 0, settle_ms=850)
            _frame, state = find_busmetrics_button_slicer(page, kind)
            actual = busmetrics_slicer_selected(state)
            if actual == wanted:
                break
            if actual != before:
                # Chuỗi bấm dài luôn có click rơi giữa lúc visual re-render (đo 11/08/2026).
                # Không fail ở đây — bấm hết rồi vá phần lệch ở vòng đối chiếu bên dưới.
                break
            if attempt < 3:
                # Power BI có thể bỏ một click khi visual vừa re-render.
                page.wait_for_timeout(650)
                _frame, state = find_busmetrics_button_slicer(page, kind)
                actual = busmetrics_slicer_selected(state)
                if actual == wanted:
                    break
        expected = busmetrics_slicer_selected(state)
    # Vòng đối chiếu: đọc lại trạng thái THẬT rồi ctrl-click đúng phần lệch, chờ report rảnh
    # giữa mỗi lần bấm. Fail-closed nếu sau 3 vòng vẫn chưa khớp.
    for _pass in range(3):
        wait_for_report_idle(page, timeout_ms=120_000)
        _frame, state = find_busmetrics_button_slicer(page, kind)
        actual = busmetrics_slicer_selected(state)
        if actual == target:
            return True
        for label in sorted(target - actual) + sorted(actual - target):
            click_busmetrics_slicer_option(page, kind, label, ctrl=True, settle_ms=900)
            wait_for_report_idle(page, timeout_ms=60_000)
    _frame, state = find_busmetrics_button_slicer(page, kind)
    actual = busmetrics_slicer_selected(state)
    if actual != target:
        raise PowerBIAbort(
            f"Slicer {kind} verify cuối sai: hiện tại={sorted(actual)!r}, cần={sorted(target)!r}; "
            f"chi tiết={busmetrics_slicer_state_summary(state)}"
        )
    return True


def set_busmetrics_field_parameters(page, *, force: bool = False) -> bool:
    """Chuẩn hóa option_bs, option_dimension và bộ cột export; idempotent + fail-closed."""
    changed = False
    _frame, parameter = find_busmetrics_button_slicer(page, "option_bs")
    parameter_selected = busmetrics_slicer_selected(parameter)
    if parameter_selected != {"Month_Year"} or force:
        if parameter_selected == {"Month_Year"} and force:
            click_busmetrics_slicer_option(page, "option_bs", "Date", settle_ms=1_000)
            _frame, parameter = find_busmetrics_button_slicer(page, "option_bs")
            if busmetrics_slicer_selected(parameter) != {"Date"}:
                raise PowerBIAbort(
                    "Không chuyển tạm option_bs về Date để refresh visual: "
                    + busmetrics_slicer_state_summary(parameter)
                )
        click_busmetrics_slicer_option(page, "option_bs", "Month_Year", settle_ms=1_200)
        wait_for_report_idle(page, timeout_ms=90_000)
        changed = True
    _frame, parameter = find_busmetrics_button_slicer(page, "option_bs")
    if busmetrics_slicer_selected(parameter) != {"Month_Year"}:
        raise PowerBIAbort(
            "option_bs chưa ở Month_Year sau khi set: " + busmetrics_slicer_state_summary(parameter)
        )

    primary_dimensions = ("Country", "Platform")
    fallback_dimensions = ("Month_Year", "Country", "Platform")
    _frame, dimension = find_busmetrics_button_slicer(page, "option_dimension")
    dimension_selected = busmetrics_slicer_selected(dimension)
    use_dimension_fallback = (
        not force
        and dimension_selected == set(fallback_dimensions)
        and busmetrics_grid_present(page)
    )
    if not use_dimension_fallback:
        changed = select_busmetrics_multiselect_exact(
            page,
            "option_dimension",
            primary_dimensions,
            force=force,
        ) or changed
    changed = select_busmetrics_multiselect_exact(
        page,
        "option_bs1",
        BUSMETRICS_EXPORT_METRICS,
        force=force,
    ) or changed

    if not busmetrics_grid_present(page):
        # Có report state mà option_bs hiển thị Month_Year nhưng interaction với grid bị
        # tắt/personalize; thêm chính field đó vào Dimension là đường binding tương đương.
        # Chỉ dùng khi grid chứng minh đường chuẩn không tạo cột kỳ, rồi verify lại ngay.
        print(
            "BusMetrics binding: option_bs=Month_Year chưa tạo cột kỳ; "
            "đang thêm Month_Year trực tiếp vào option_dimension."
        )
        changed = select_busmetrics_multiselect_exact(
            page,
            "option_dimension",
            fallback_dimensions,
        ) or changed
        wait_for_report_idle(page, timeout_ms=120_000, stable_seconds=5.0)
        if not busmetrics_grid_present(page):
            _frame, dimension = find_busmetrics_button_slicer(page, "option_dimension")
            raise PowerBIAbort(
                "Đã set option_bs=Month_Year và option_dimension gồm Month_Year+Country+Platform "
                "nhưng grid vẫn không có đủ cột kỳ/quốc gia/nền tảng; state="
                + busmetrics_slicer_state_summary(dimension)
            )
        use_dimension_fallback = True
    print(
        "BusMetrics parameters: option_bs=Month_Year; "
        f"option_dimension={'Month_Year+' if use_dimension_fallback else ''}Country+Platform; "
        "option_bs1=22 chỉ số chuẩn."
    )
    return changed


def reset_powerbi_view_to_default(page) -> bool:
    """Reset personal view của Power BI khi state slicer đúng nhưng visual layout vẫn sai."""
    reset_button = None
    for frame in all_frames(page):
        try:
            button = frame.locator("button.resetBtn").first
            if button.is_visible(timeout=700):
                reset_button = button
                break
        except PlaywrightError:
            continue
    if reset_button is None:
        raise PowerBIAbort("Không tìm thấy nút Reset to default của Power BI để phục hồi visual state.")
    disabled = reset_button.get_attribute("disabled") is not None
    aria_disabled = (reset_button.get_attribute("aria-disabled") or "").lower() == "true"
    if disabled or aria_disabled:
        print("Power BI view: đã ở default, không cần reset; sẽ ép set lại các slicer.")
        return False
    reset_button.click(timeout=5_000)
    page.wait_for_timeout(900)
    confirm = None
    for frame in all_frames(page):
        try:
            button = frame.locator(
                '[role="dialog"] button.primaryBtn, mat-dialog-container button.primaryBtn, '
                '.cdk-overlay-pane button.primaryBtn'
            ).last
            if button.is_visible(timeout=700):
                confirm = button
                break
        except PlaywrightError:
            continue
    if confirm is None:
        raise PowerBIAbort("Đã bấm Reset to default nhưng không thấy nút xác nhận; không tiếp tục export.")
    confirm.click(timeout=5_000)
    page.wait_for_timeout(2_500)
    wait_for_report_idle(page, timeout_ms=180_000, stable_seconds=5.0)
    try:
        page.keyboard.press("Escape")
    except PlaywrightError:
        pass
    print("Power BI view: đã Reset to default để xóa visual state bị giữ từ phiên trước.")
    return True


def set_busmetrics_default_scope(page, project_name: str) -> None:
    changed_project = choose_dropdown_slicer_option(page, "project", project_name, display_name="Project")
    if changed_project:
        wait_for_report_idle(page, timeout_ms=90_000)
    changed_country = choose_dropdown_slicer_all(page, "country_name", display_name="Country")
    if changed_country:
        wait_for_report_idle(page, timeout_ms=90_000)
    current_project = get_dropdown_slicer_current(page, "project")
    current_country = get_dropdown_slicer_current(page, "country_name")
    if fold_text(current_project) != fold_text(project_name):
        raise PowerBIAbort(f"Project filter chưa đúng: hiện tại {current_project!r}, cần {project_name!r}.")
    if not re.search(r"(Tất cả|Tất cả|All)", current_country, re.I):
        raise PowerBIAbort(f"Country filter chưa clear tất cả: hiện tại {current_country!r}.")
    print(f"BusMetrics scope: project={project_name}, country_name=tất cả.")


def set_platform_all(page) -> bool:
    """Best-effort clear the top Platform slicer to all platforms."""
    last_error: Exception | None = None
    for attempt in range(1, 4):
        try:
            changed = choose_dropdown_slicer_all(page, "Platform", display_name="Platform")
            if changed:
                wait_for_report_idle(page, timeout_ms=90_000)
            return changed
        except (PowerBIAbort, PlaywrightError, PlaywrightTimeoutError) as exc:
            last_error = exc
            close_powerbi_overlays(page)
            page.wait_for_timeout(1_000 * attempt)
    raise PowerBIAbort(f"Không chọn được 'Chọn tất cả' trong slicer Platform sau 3 lần thử: {last_error}")


def select_report_page(page, page_name: str | None) -> bool:
    if page_name is None:
        return False
    page_name = page_name.strip()
    if not page_name:
        return False
    if not open_page_filter_menu(page):
        raise PowerBIAbort("Không mở được Page Filter trong report.")
    if not click_page_filter_option(page, page_name):
        raise PowerBIAbort(f"Không chọn được Page Filter '{page_name}'.")
    if not click_page_filter_apply(page):
        raise PowerBIAbort("Không bấm được APPLY trong Page Filter.")
    wait_for_report_idle(page, timeout_ms=90_000)
    print(f"Page Filter: đã chọn {page_name}.")
    return True


def open_page_filter_menu(page) -> bool:
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        for frame in all_frames(page):
            try:
                if page_filter_menu_visible(frame):
                    return True
                click_point = frame.evaluate(
                    """
                    () => {
                      const visible = (el) => {
                        const r = el.getBoundingClientRect();
                        const s = getComputedStyle(el);
                        return r.width > 0 && r.height > 0 &&
                          s.visibility !== 'hidden' && s.display !== 'none';
                      };
                      const candidates = [...document.querySelectorAll('.visual-actionButton, [data-testid="visual-content-desc"]')]
                        .filter(visible)
                        .map(el => {
                          const r = el.getBoundingClientRect();
                          const small = r.width <= 80 && r.height <= 80;
                          const topLeft = r.x < 380 && r.y < 260;
                          return {el, score: (small ? 100 : 0) + (topLeft ? 100 : 0) - r.x / 100 - r.y / 100, bbox: r};
                        })
                        .filter(x => x.score > 120)
                        .sort((a, b) => b.score - a.score);
                      const target = candidates[0]?.el;
                      if (!target) return null;
                      const r = target.getBoundingClientRect();
                      return {x: r.left + r.width / 2, y: r.top + r.height / 2};
                    }
                    """
                )
                if click_point:
                    page.mouse.click(click_point["x"], click_point["y"])
                    page.wait_for_timeout(900)
                    if page_filter_menu_visible(frame):
                        return True
            except PlaywrightError:
                continue
        page.wait_for_timeout(500)
    return False


def page_filter_menu_visible(frame) -> bool:
    try:
        return bool(
            frame.evaluate(
                """
                () => {
                  const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
                  const visible = (el) => {
                    const r = el.getBoundingClientRect();
                    const s = getComputedStyle(el);
                    return r.width > 0 && r.height > 0 &&
                      r.x >= 250 && r.x <= 540 && r.y >= 130 && r.y <= 500 &&
                      s.visibility !== 'hidden' && s.display !== 'none';
                  };
                  const texts = [...document.querySelectorAll('span,div,[role="checkbox"],[role="radio"]')]
                    .filter(visible)
                    .map(el => norm(el.innerText || el.textContent || el.getAttribute('title') || ''));
                  return texts.some(text => text === 'Page Filter') && texts.some(text => text === 'UA Ads');
                }
                """
            )
        )
    except PlaywrightError:
        return False


def click_page_filter_option(page, page_name: str) -> bool:
    folded_target = fold_text(page_name)
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        for frame in all_frames(page):
            try:
                point = frame.evaluate(
                    """
                    ({foldedTarget}) => {
                      const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
                      const fold = (s) => norm(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
                      const visible = (el) => {
                        const r = el.getBoundingClientRect();
                        const s = getComputedStyle(el);
                        return r.width > 0 && r.height > 0 &&
                          s.visibility !== 'hidden' && s.display !== 'none';
                      };
                      if (!/Page Filter/i.test(document.body?.innerText || '')) return false;
                      const nodes = [...document.querySelectorAll('[role="radio"], [role="checkbox"], label, span, div')]
                        .filter(visible)
                        .map(el => ({el, text: norm(el.innerText || el.textContent || el.getAttribute('aria-label') || el.getAttribute('title') || '')}))
                        .filter(x => x.text && x.text.length <= 80 && fold(x.text) === foldedTarget);
                      for (const node of nodes) {
                        let cur = node.el;
                        for (let depth = 0; depth < 5 && cur; depth += 1, cur = cur.parentElement) {
                          const role = cur.getAttribute('role') || '';
                          if (/radio|checkbox|button/.test(role) || cur.tagName === 'LABEL' || String(cur.className || '').includes('slicerItemContainer')) {
                            const r = cur.getBoundingClientRect();
                            return {x: r.left + Math.min(14, Math.max(6, r.width / 12)), y: r.top + r.height / 2};
                          }
                        }
                        const r = node.el.getBoundingClientRect();
                        return {x: r.left + Math.min(14, Math.max(6, r.width / 12)), y: r.top + r.height / 2};
                      }
                      return null;
                    }
                    """,
                    {"foldedTarget": folded_target},
                )
                if point:
                    page.mouse.click(point["x"], point["y"])
                    page.wait_for_timeout(500)
                    return True
            except PlaywrightError:
                continue
        page.wait_for_timeout(400)
    return False


def click_page_filter_apply(page) -> bool:
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        for frame in all_frames(page):
            try:
                point = frame.evaluate(
                    """
                    () => {
                      const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
                      const visible = (el) => {
                        const r = el.getBoundingClientRect();
                        const s = getComputedStyle(el);
                        return r.width > 0 && r.height > 0 &&
                          r.x >= 250 && r.x <= 540 && r.y >= 380 && r.y <= 490 &&
                          s.visibility !== 'hidden' && s.display !== 'none';
                      };
                      const candidates = [...document.querySelectorAll('.visual-actionButton, [role="link"], div, span')]
                        .filter(visible)
                        .map(el => {
                          const r = el.getBoundingClientRect();
                          const text = norm(el.innerText || el.textContent || '');
                          const action = String(el.className || '').includes('visual-actionButton');
                          return {el, text, score: (text === 'APPLY' ? 100 : 0) + (action ? 40 : 0) + r.width * r.height / 10000, r};
                        })
                        .filter(x => x.text === 'APPLY')
                        .sort((a, b) => b.score - a.score);
                      const target = candidates[0]?.el;
                      if (!target) return null;
                      const r = target.getBoundingClientRect();
                      return {x: r.left + r.width / 2, y: r.top + r.height / 2};
                    }
                    """
                )
                if point:
                    page.mouse.click(point["x"], point["y"])
                    page.wait_for_timeout(900)
                    return True
            except PlaywrightError:
                continue
        page.wait_for_timeout(300)
    return False


def parse_month_value(month: str) -> tuple[int, int]:
    m = re.fullmatch(r"(\d{4})-(\d{2})", month.strip())
    if not m:
        raise PowerBIAbort("--month phải dạng YYYY-MM, vd 2026-05.")
    year, mon = int(m.group(1)), int(m.group(2))
    if not 1 <= mon <= 12:
        raise PowerBIAbort("--month tháng phải 01-12.")
    return year, mon


def format_slicer_date(value: date) -> str:
    return value.strftime("%d/%m/%Y")


def parse_slicer_date_text(value: str | None) -> date | None:
    text = (value or "").strip()
    match = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", text)
    if not match:
        return None
    day, month, year = (int(part) for part in match.groups())
    try:
        return date(year, month, day)
    except ValueError:
        return None


def parse_date_value(flag: str, value: str) -> date:
    text = value.strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        raise PowerBIAbort(f"{flag} phải dạng YYYY-MM-DD, vd 2026-06-01.")
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise PowerBIAbort(f"{flag} không phải ngày hợp lệ: {text}.") from exc


def cli_date_range(args: argparse.Namespace) -> tuple[date, date] | None:
    if args.start is None and args.end is None:
        return None
    if args.start is None or args.end is None:
        raise PowerBIAbort("--start và --end phải đi theo cặp.")
    start = parse_date_value("--start", args.start)
    end = parse_date_value("--end", args.end)
    if start > end:
        raise PowerBIAbort("--start phải nhỏ hơn hoặc bằng --end.")
    return start, end


def validate_date_filter_args(args: argparse.Namespace) -> None:
    if args.month and (args.start or args.end):
        raise PowerBIAbort("--month và cặp --start/--end loại trừ lẫn nhau; chỉ dùng một kiểu date filter.")
    if args.month:
        parse_month_value(args.month)
    cli_date_range(args)


def month_to_range(month: str) -> tuple[str, str]:
    """'2026-05' -> ('01/05/2026', '31/05/2026') theo định dạng DD/MM/YYYY của slicer."""
    year, mon = parse_month_value(month)
    last = calendar.monthrange(year, mon)[1]
    return f"01/{mon:02d}/{year}", f"{last:02d}/{mon:02d}/{year}"


def month_to_caption_bounds(month: str) -> tuple[str, str]:
    year, mon = parse_month_value(month)
    start = date(year, mon, 1)
    if mon == 12:
        next_start = date(year + 1, 1, 1)
    else:
        next_start = date(year, mon + 1, 1)
    return format_slicer_date(start), format_slicer_date(next_start)


def month_values_between(start: date, end: date) -> list[str]:
    values: list[str] = []
    current = date(start.year, start.month, 1)
    end_month = date(end.year, end.month, 1)
    while current <= end_month:
        values.append(current.strftime("%Y-%m"))
        if current.month == 12:
            current = date(current.year + 1, 1, 1)
        else:
            current = date(current.year, current.month + 1, 1)
    return values


def slicer_range_for_args(args: argparse.Namespace) -> tuple[str, str] | None:
    if args.month:
        return month_to_range(args.month)
    date_range = cli_date_range(args)
    if date_range:
        start, end = date_range
        return format_slicer_date(start), format_slicer_date(end)
    return None


def expected_grid_month_for_args(args: argparse.Namespace) -> str | None:
    if args.month:
        return args.month
    date_range = cli_date_range(args)
    if not date_range:
        return None
    start, end = date_range
    if start.year == end.year and start.month == end.month:
        return start.strftime("%Y-%m")
    return None


@dataclass(frozen=True)
class DateFilterExpectation:
    month_values: list[str]
    caption_start: str
    caption_upper_values: list[str]
    caption_description: str


def date_filter_expectation_for_args(args: argparse.Namespace) -> DateFilterExpectation | None:
    if args.month:
        start_caption, next_caption = month_to_caption_bounds(args.month)
        return DateFilterExpectation(
            month_values=[args.month],
            caption_start=start_caption,
            caption_upper_values=[next_caption],
            caption_description=f"full month ({start_caption} đến trước {next_caption})",
        )
    date_range = cli_date_range(args)
    if not date_range:
        return None
    start, end = date_range
    end_caption = format_slicer_date(end)
    next_day_caption = format_slicer_date(end + timedelta(days=1))
    upper_values = [end_caption]
    if next_day_caption != end_caption:
        upper_values.append(next_day_caption)
    return DateFilterExpectation(
        month_values=month_values_between(start, end),
        caption_start=format_slicer_date(start),
        caption_upper_values=upper_values,
        caption_description=f"date range {format_slicer_date(start)} → {end_caption}",
    )


def _scroll_to_render(page, *, delta_y: int = 900) -> None:
    """Cuộn bằng wheel thật để Power BI materialize các visual lazy-render."""
    try:
        page.mouse.move(720, 520)
        page.mouse.wheel(0, delta_y)
    except PlaywrightError:
        pass
    for frame in all_frames(page):
        try:
            frame.evaluate(
                """(deltaY) => {
                  const conts = [document.scrollingElement, document.body,
                    ...document.querySelectorAll('.explorationContainer, .displayArea, .visualContainerHost, [class*="scroll" i]')];
                  for (const c of conts) {
                    if (!c) continue;
                    try {
                      c.scrollTop = Math.max(0, Math.min((c.scrollTop || 0) + deltaY, c.scrollHeight || 0));
                    } catch (e) {}
                  }
                }""",
                delta_y,
            )
        except PlaywrightError:
            continue


def mark_date_range_inputs(frame, token: str) -> dict[str, Any] | None:
    try:
        result = frame.evaluate(
            """
            ({token}) => {
              const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
              const fold = (s) => norm(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
              const visible = (el) => {
                const r = el.getBoundingClientRect();
                const s = getComputedStyle(el);
                return r.width > 0 && r.height > 0 &&
                  s.visibility !== 'hidden' && s.display !== 'none';
              };
              const centerClick = (el) => {
                const r = el.getBoundingClientRect();
                const x = r.left + Math.max(1, Math.min(r.width / 2, r.width - 1));
                const y = r.top + Math.max(1, Math.min(r.height / 2, r.height - 1));
                for (const type of ['mouseover', 'mousemove', 'mousedown', 'mouseup', 'click']) {
                  el.dispatchEvent(new MouseEvent(type, {bubbles: true, clientX: x, clientY: y, buttons: type === 'mousedown' ? 1 : 0}));
                }
              };
              const inputSelector = [
                'input.date-slicer-date',
                'input.date-slicer-datepicker',
                'input[aria-label*="Ngày bắt đầu"]',
                'input[aria-label*="Ngày kết thúc"]',
                'input[aria-label*="Start date" i]',
                'input[aria-label*="End date" i]'
              ].join(',');
              const mark = (inputs, source, headerText) => {
                const sorted = [...inputs]
                  .filter(visible)
                  .sort((a, b) => {
                    const ar = a.getBoundingClientRect();
                    const br = b.getBoundingClientRect();
                    return ar.top - br.top || ar.left - br.left;
                  });
                if (sorted.length < 2) return null;
                sorted.slice(0, 2).forEach((input, index) => {
                  input.setAttribute('data-pbi-date-range-token', token);
                  input.setAttribute('data-pbi-date-range-index', String(index));
                });
                return {
                  found: true,
                  token,
                  source,
                  header_text: headerText || '',
                  inputs: sorted.slice(0, 2).map((input, index) => ({
                    index,
                    value: input.value || '',
                    aria_label: input.getAttribute('aria-label') || '',
                    class_name: String(input.className || ''),
                    bbox: (() => {
                      const r = input.getBoundingClientRect();
                      return {x: Math.round(r.x), y: Math.round(r.y), width: Math.round(r.width), height: Math.round(r.height)};
                    })()
                  }))
                };
              };

              const headerNodes = [...document.querySelectorAll('h1,h2,h3,h4,[role="heading"],.slicer-header-text,span,div')]
                .map(el => ({el, text: norm(el.innerText || el.textContent || el.getAttribute('aria-label') || el.getAttribute('title') || '')}))
                .filter(x => x.text && x.text.length <= 80 && fold(x.text).includes('date range'));

              for (const item of headerNodes) {
                let cur = item.el;
                for (let depth = 0; depth < 14 && cur; depth += 1, cur = cur.parentElement) {
                  try { cur.scrollIntoView({block: 'center', inline: 'center'}); } catch (e) {}
                  try { centerClick(cur); } catch (e) {}
                  const marked = mark(cur.querySelectorAll(inputSelector), `header:${depth}`, item.text);
                  if (marked) return marked;
                }
              }

              const visibleInputs = [...document.querySelectorAll(inputSelector)].filter(visible);
              const fallback = mark(visibleInputs, 'visible-input-fallback', '');
              if (fallback) return fallback;
              return {
                found: false,
                token,
                header_seen: headerNodes.length,
                visible_input_count: visibleInputs.length,
                body_sample: norm(document.body?.innerText || '').slice(0, 500)
              };
            }
            """,
            {"token": token},
        )
        if result and result.get("found"):
            return result
    except PlaywrightError:
        return None
    return None


def find_date_range_inputs(page, *, timeout_ms: int = 90_000) -> tuple[Any, dict[str, Any]]:
    deadline = time.monotonic() + (timeout_ms / 1000)
    token = f"pbi-date-{uuid.uuid4().hex}"
    scroll_pattern = [-2500, -2500, 700, 700, 700, 900, 900, 1100, 1100, 1300, 1300, -900, -900, 900]
    scroll_index = 0
    while time.monotonic() < deadline:
        if is_login_url(page.url):
            raise SessionExpired()
        for frame in all_frames(page):
            state = mark_date_range_inputs(frame, token)
            if state:
                return frame, state
        delta = scroll_pattern[scroll_index % len(scroll_pattern)]
        scroll_index += 1
        _scroll_to_render(page, delta_y=delta)
        page.wait_for_timeout(900)
    raise PowerBIAbort("Không tìm thấy slicer Date Range sau khi đã cuộn report. Hãy chạy --headed --list-visuals để kiểm tra report page.")


def fill_date_range_input(frame, token: str, index: int, value: str) -> None:
    selector = f'input[data-pbi-date-range-token="{token}"][data-pbi-date-range-index="{index}"]'
    input_box = frame.locator(selector).first
    try:
        frame.page.keyboard.press("Escape")
    except PlaywrightError:
        pass
    input_box.scroll_into_view_if_needed(timeout=10_000)
    input_box.click(timeout=5_000, force=True)
    input_box.fill(value, timeout=5_000)
    if input_box.input_value(timeout=2_000) != value:
        input_box.evaluate(
            """
            (el, value) => {
              const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')?.set;
              if (setter) setter.call(el, value);
              else el.value = value;
              el.dispatchEvent(new InputEvent('input', {bubbles: true, inputType: 'insertText', data: value}));
              el.dispatchEvent(new Event('change', {bubbles: true}));
            }
            """,
            value,
        )
    input_box.press("Enter")
    try:
        frame.page.keyboard.press("Escape")
    except PlaywrightError:
        pass
    frame.wait_for_timeout(1_200)
    actual = input_box.input_value(timeout=2_000)
    if actual != value:
        raise PowerBIAbort(f"Date Range input {index + 1} chưa nhận giá trị {value!r}; đọc lại {actual!r}.")


def set_date_range(page, start_str: str, end_str: str) -> bool:
    """Đặt slicer canvas 'Date Range' về [start, end] DD/MM/YYYY."""
    frame, state = find_date_range_inputs(page)
    current_start = parse_slicer_date_text((state.get("inputs") or [{}])[0].get("value"))
    current_end = parse_slicer_date_text((state.get("inputs") or [{}, {}])[1].get("value"))
    target_start = parse_slicer_date_text(start_str)
    target_end = parse_slicer_date_text(end_str)
    order = [0, 1]
    if target_start and current_end and target_start > current_end:
        order = [1, 0]
    elif target_end and current_start and target_end < current_start:
        order = [0, 1]
    for index in order:
        frame, state = find_date_range_inputs(page)
        fill_date_range_input(frame, state["token"], index, start_str if index == 0 else end_str)
    close_powerbi_overlays(page)
    wait_for_report_idle(page, timeout_ms=90_000)
    print(f"Date Range slicer: đã đặt {start_str} → {end_str}.")
    return True


def goto_report(page, report_url: str | None = None) -> None:
    page.goto(report_url or REPORT_URL, wait_until="domcontentloaded", timeout=NAV_TIMEOUT_MS)


def load_credentials() -> dict[str, str] | None:
    """Đọc config/powerbi-credentials.json (tài khoản dùng chung, commit sẵn). None nếu chưa có/placeholder."""
    if not CREDENTIALS_FILE.exists():
        return None
    try:
        data = json.loads(CREDENTIALS_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
    email = (data.get("email") or "").strip()
    password = (data.get("password") or "").strip()
    if not email or not password or "DAN_" in email.upper() or "DAN_" in password.upper():
        return None  # chưa điền / còn placeholder
    return {"email": email, "password": password, "totp_secret": (data.get("totp_secret") or "").strip()}


def _click_login_next(frame) -> None:
    """Bấm nút tiếp tục/đăng nhập của form M365."""
    for getter in (
        lambda: frame.locator("#idSIButton9").first,
        lambda: frame.locator("input[type=submit]").first,
        lambda: frame.get_by_role("button", name=re.compile(r"^(Next|Sign in|Đăng nhập|Tiếp theo|Tiếp tục|Có|Yes)$", re.I)).first,
    ):
        try:
            btn = getter()
            if btn.is_visible(timeout=600):
                btn.click(timeout=2_000)
                return
        except PlaywrightError:
            continue


def fill_login_form(page, creds: dict[str, str]) -> bool:
    """Điền 1 bước của form đăng nhập M365 (email / password / TOTP) nếu đang hiện. True nếu có điền."""
    for frame in all_frames(page):
        # 1) Email
        try:
            box = frame.locator("input[type=email], input[name=loginfmt]").first
            if box.is_visible(timeout=400):
                if not (box.input_value() or "").strip():
                    box.fill(creds["email"], timeout=2_000)
                _click_login_next(frame)
                return True
        except PlaywrightError:
            pass
        # 2) Password
        try:
            box = frame.locator("input[type=password], input[name=passwd]").first
            if box.is_visible(timeout=400):
                box.fill(creds["password"], timeout=2_000)
                _click_login_next(frame)
                return True
        except PlaywrightError:
            pass
        # 3) TOTP (chỉ khi tài khoản bật MFA dạng app + đã có totp_secret)
        if creds.get("totp_secret"):
            try:
                box = frame.locator("input[name=otc], input[autocomplete=one-time-code]").first
                if box.is_visible(timeout=400):
                    import pyotp  # lazy: chỉ cần khi có MFA TOTP
                    box.fill(pyotp.TOTP(creds["totp_secret"]).now(), timeout=2_000)
                    _click_login_next(frame)
                    return True
            except PlaywrightError:
                pass
    return False


def auto_login(playwright, creds: dict[str, str], render_timeout_ms: int, report_url: str | None = None) -> None:
    """Tự đăng nhập headless bằng tài khoản dùng chung → lưu session vào STATE_FILE."""
    ensure_private_dir(SECRETS_DIR)
    session = launch_session(playwright, headless=True, storage_state=None)
    try:
        goto_report(session.page, report_url)
        deadline = time.monotonic() + (LOGIN_TIMEOUT_MS / 1000)
        while time.monotonic() < deadline:
            submit_login_hint_if_present(session.page, creds["email"])
            fill_login_form(session.page, creds)
            click_optional_yes(session.page)
            if report_has_rendered(session.page, report_url):
                session.context.storage_state(path=str(STATE_FILE))
                print("Đã tự đăng nhập Power BI bằng tài khoản dùng chung và lưu phiên.")
                return
            session.page.wait_for_timeout(1_500)
        raise SessionExpired()
    finally:
        close_session(session)


def login(args: argparse.Namespace) -> int:
    ensure_private_dir(SECRETS_DIR)
    report_url = resolve_report_url(args)
    with sync_playwright() as playwright:
        session = launch_session(
            playwright,
            headless=bool(args.headless_login_check),
            storage_state=STATE_FILE if STATE_FILE.exists() and not args.headless_login_check else None,
        )
        try:
            goto_report(session.page, report_url)
            if args.headless_login_check:
                deadline = time.monotonic() + 60
                while time.monotonic() < deadline:
                    submit_login_hint_if_present(session.page, args.login_hint)
                    if is_login_url(session.page.url):
                        print(f"Đã tới auth wall ({auth_wall_name(session.page.url)}): {session.page.url}")
                        return 0
                    if report_has_rendered(session.page, report_url):
                        print("Report đã render bằng session hiện có; không tới auth wall.")
                        return 0
                    session.page.wait_for_timeout(1_000)
                raise PowerBIAbort(f"Chưa xác nhận được auth wall; url={session.page.url!r}")

            print("Đã mở Power BI. Hãy đăng nhập Microsoft 365 và hoàn tất MFA trong cửa sổ Chromium.")
            print("Script sẽ tự lưu session khi report render xong.")
            deadline = time.monotonic() + (LOGIN_TIMEOUT_MS / 1000)
            while time.monotonic() < deadline:
                submit_login_hint_if_present(session.page, args.login_hint)
                click_optional_yes(session.page)
                if report_has_rendered(session.page, report_url):
                    session.context.storage_state(path=str(STATE_FILE))
                    print(f"Đã lưu phiên đăng nhập Power BI vào {STATE_FILE.relative_to(REPO_ROOT)}.")
                    print("Lần sau có thể chạy: python scripts/powerbi_pull.py --pull")
                    return 0
                session.page.wait_for_timeout(1_000)
            raise PowerBIAbort("Chưa thấy report Power BI render sau 5 phút. Kiểm tra lại MFA/quyền truy cập rồi chạy --login lại.")
        finally:
            close_session(session)


def require_state_file() -> None:
    if not STATE_FILE.exists():
        raise SessionExpired()


def open_authenticated_report(playwright, *, headless: bool, render_timeout_ms: int, report_url: str | None = None) -> BrowserSession:
    creds = load_credentials()
    # Chưa có phiên cache → tự đăng nhập bằng credential dùng chung (zero-setup cho cả team).
    if not STATE_FILE.exists():
        if creds:
            auto_login(playwright, creds, render_timeout_ms, report_url)
        else:
            raise SessionExpired()

    def _open() -> BrowserSession:
        session = launch_session(playwright, headless=headless, storage_state=STATE_FILE)
        try:
            goto_report(session.page, report_url)
            wait_for_report_render(session.page, render_timeout_ms, report_url)
            return session
        except Exception:
            close_session(session)
            raise

    try:
        return _open()
    except SessionExpired:
        # Phiên cache hết hạn → đăng nhập lại từ credential rồi thử lại 1 lần.
        if not creds:
            raise
        auto_login(playwright, creds, render_timeout_ms, report_url)
        return _open()
    except PowerBIAbort as exc:
        # Session cache can land on the report URL but never finish rendering
        # after tenant/session changes. Rebuild the storage state once before
        # returning the render failure to the caller.
        if not creds:
            raise
        print(f"Power BI session cache không render được; thử auto-login lại một lần. Lỗi gốc: {exc}", file=sys.stderr)
        auto_login(playwright, creds, render_timeout_ms, report_url)
        return _open()


def collect_visuals_from_frame(frame) -> list[dict[str, Any]]:
    try:
        return frame.evaluate(
            """
            (frameUrl) => {
              const visible = (el) => {
                const r = el.getBoundingClientRect();
                const s = getComputedStyle(el);
                return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
                  s.visibility !== 'hidden' && s.display !== 'none';
              };
              const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
              const fold = (s) => norm(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
              const signatureTerms = ['month_year', 'country', 'platform', 're', 'iap', 'purchase mobile', 'purchase web', 'admob'];
              const packageTerms = ['package', 'plan', 'goi', '3m', '1y', 'lifetime', 'subscription', 'sub duration', 'duration', 'order', 'revenue', 'doanh thu', 'so don', 'product', 'purchase', 'trial', 'renew'];
              const signatureScore = (s) => {
                const f = fold(s);
                return signatureTerms.filter(term => f.includes(term)).length;
              };
              const packageTermsIn = (s) => {
                const f = fold(s);
                return packageTerms.filter(term => f.includes(term));
              };
              const selectors = [
                '[role="table"]',
                '[role="grid"]',
                '[role="region"]',
                '[role="group"]',
                '[role="img"]',
                '[aria-label]'
              ].join(',');
              const seen = new Set();
              const out = [];
              for (const el of [...document.querySelectorAll(selectors)]) {
                if (!visible(el)) continue;
                const r = el.getBoundingClientRect();
                if (r.width < 20 || r.height < 20) continue;
                const role = el.getAttribute('role') || '';
                const aria = el.getAttribute('aria-label') || '';
                const title = el.getAttribute('title') || '';
                const heading = [...el.querySelectorAll('[role="heading"], h1, h2, h3, h4')]
                  .map(x => norm(x.innerText || x.textContent)).find(Boolean) || '';
                const fullText = norm(el.innerText || el.textContent);
                const text = fullText.slice(0, 500);
                const key = [role, aria, title, heading, text].join('|');
                if (seen.has(key)) continue;
                seen.add(key);
                const sig = signatureScore([role, aria, title, heading, fullText].join(' '));
                const visibleTerms = packageTermsIn([role, aria, title, heading, fullText].join(' '));
                out.push({
                  frame_url: frameUrl,
                  role,
                  aria_label: aria,
                  title,
                  heading,
                  text_sample: text,
                  signature_score: sig,
                  busmetrics_candidate: role === 'grid' && sig >= 6,
                  package_signature_score: visibleTerms.length,
                  visible_terms: visibleTerms,
                  package_candidate: visibleTerms.length >= 2 && role !== 'region',
                  bbox: {
                    x: Math.round(r.x),
                    y: Math.round(r.y),
                    width: Math.round(r.width),
                    height: Math.round(r.height)
                  }
                });
              }
              return out;
            }
            """,
            frame.url,
        )
    except PlaywrightError:
        return []


def list_visuals(args: argparse.Namespace) -> int:
    report_url = resolve_report_url(args)
    with sync_playwright() as playwright:
        session = open_authenticated_report(
            playwright,
            headless=not args.headed,
            render_timeout_ms=args.render_timeout_ms,
            report_url=report_url,
        )
        try:
            visuals: list[dict[str, Any]] = []
            for frame in all_frames(session.page):
                visuals.extend(collect_visuals_from_frame(frame))
            for index, visual in enumerate(visuals, start=1):
                visual["visual_index"] = index
            print(
                json.dumps(
                    {
                        "report_url": report_url,
                        "group_id": GROUP_ID,
                        "report_id": REPORT_ID,
                        "visual_count": len(visuals),
                        "visuals": visuals,
                    },
                    ensure_ascii=False,
                    indent=2,
                )
            )
            return 0
        finally:
            close_session(session)


def mark_visual_in_frame(
    frame,
    visual_name: str | None,
    visual_index: int | None,
    start_index: int,
    prefer_package: bool = False,
) -> tuple[dict[str, Any] | None, int]:
    try:
        result = frame.evaluate(
            """
            ({needle, visualIndex, startIndex, token, preferPackage}) => {
              const visible = (el) => {
                const r = el.getBoundingClientRect();
                const s = getComputedStyle(el);
                return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
                  s.visibility !== 'hidden' && s.display !== 'none';
              };
              const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
              const fold = (s) => norm(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
              const lowerNeedle = fold(needle || '');
              const signatureTerms = ['month_year', 'country', 'platform', 're', 'iap', 'purchase mobile', 'purchase web', 'admob'];
              const packageTerms = ['package', 'plan', 'goi', '3m', '1y', 'lifetime', 'subscription', 'sub duration', 'duration', 'order', 'revenue', 'doanh thu', 'so don', 'product', 'purchase', 'trial', 'renew'];
              const signatureScore = (s) => {
                const f = fold(s);
                return signatureTerms.filter(term => f.includes(term)).length;
              };
              const packageTermsIn = (s) => {
                const f = fold(s);
                return packageTerms.filter(term => f.includes(term));
              };
              const visualContainerFor = (el, sourceText) => {
                const sourceBox = el.getBoundingClientRect();
                let cur = el;
                let best = el;
                for (let i = 0; i < 14 && cur; i++, cur = cur.parentElement) {
                  const role = cur.getAttribute('role') || '';
                  const text = norm(cur.innerText || cur.textContent);
                  const sig = signatureScore(text || sourceText);
                  const r = cur.getBoundingClientRect();
                  const isVisualGroup = role === 'group' && sig >= 4 &&
                    r.width >= sourceBox.width && r.height >= sourceBox.height &&
                    r.width < 1200 && r.height < 1200;
                  if (isVisualGroup) best = cur;
                }
                return best;
              };
              const selectors = [
                '[role="table"]',
                '[role="grid"]',
                '[role="region"]',
                '[role="group"]',
                '[role="img"]',
                '[aria-label]'
              ].join(',');
              const candidates = [];
              const seen = new Set();
              for (const el of [...document.querySelectorAll(selectors)]) {
                if (!visible(el)) continue;
                const r = el.getBoundingClientRect();
                if (r.width < 20 || r.height < 20) continue;
                const role = el.getAttribute('role') || '';
                const aria = el.getAttribute('aria-label') || '';
                const title = el.getAttribute('title') || '';
                const heading = [...el.querySelectorAll('[role="heading"], h1, h2, h3, h4')]
                  .map(x => norm(x.innerText || x.textContent)).find(Boolean) || '';
                const text = norm(el.innerText || el.textContent);
                const key = [role, aria, title, heading, text.slice(0, 500)].join('|');
                if (seen.has(key)) continue;
                seen.add(key);
                const haystackRaw = [role, aria, title, heading, text].join(' ');
                const haystack = fold(haystackRaw);
                if (lowerNeedle && !haystack.includes(lowerNeedle)) continue;
                const sig = signatureScore(haystackRaw);
                const visibleTerms = packageTermsIn(haystackRaw);
                const pkg = visibleTerms.length;
                const exactLabel = [aria, title, heading].map(fold).some(label => label === lowerNeedle);
                const namedLabel = [aria, title, heading].map(fold).some(label => lowerNeedle && label.includes(lowerNeedle));
                let score = 0;
                if (/table|grid/i.test(role)) score += 500;
                if (/table|matrix|bảng|ma trận/i.test(aria + ' ' + title + ' ' + heading)) score += 120;
                score += sig * 220;
                if (sig >= 6 && role === 'grid') score += 2000;
                if (haystack.includes('month_year') && haystack.includes('country') && haystack.includes('platform')) score += 800;
                if (preferPackage) {
                  score += pkg * 420;
                  if (pkg >= 3) score += 1200;
                  if (role === 'group') score += 300;
                  if (/table|grid/i.test(role)) score += 700;
                  if (haystack.includes('sub duration')) score += 900;
                  if (haystack.includes('lifetime') || haystack.includes('3m') || haystack.includes('1y')) score += 500;
                  if (haystack.includes('total revenue')) score += 250;
                  if (haystack.includes('order number')) score += 150;
                }
                if (lowerNeedle && exactLabel) score += 6000;
                if (lowerNeedle && namedLabel) score += 2500;
                if (lowerNeedle && !namedLabel && (role === 'region' || text.length > 1000 || r.height > 800)) score -= 7000;
                if (lowerNeedle) score += 10000;
                score += Math.min((r.width * r.height) / 25000, 60);
                if (role === 'region' && haystack.includes('bao cao power bi')) score -= 3000;
                if (r.height > 1500 || text.length > 8000) score -= 1500;
                const listIndex = startIndex + candidates.length + 1;
                candidates.push({el, listIndex, score, signatureScore: sig, packageScore: pkg, visibleTerms, textLength: text.length, role, aria, title, heading, text: text.slice(0, 500), bbox: {
                  x: Math.round(r.x), y: Math.round(r.y), width: Math.round(r.width), height: Math.round(r.height)
                }});
              }
              const total = candidates.length;
              if (visualIndex) {
                const indexed = candidates.find(c => c.listIndex === visualIndex);
                if (!indexed) return {selected: null, total};
                const target = visualContainerFor(indexed.el, indexed.text);
                target.setAttribute('data-pbi-auto-target', token);
                return {selected: {
                  token,
                  visual_index: indexed.listIndex,
                  frame_url: location.href,
                  score: Math.round(indexed.score),
                  signature_score: indexed.signatureScore,
                  package_signature_score: indexed.packageScore,
                  visible_terms: indexed.visibleTerms,
                  source_role: indexed.role,
                  target_role: target.getAttribute('role') || '',
                  aria_label: indexed.aria,
                  title: indexed.title,
                  heading: indexed.heading,
                  text_sample: indexed.text,
                  bbox: indexed.bbox
                }, total};
              }
              let pool = candidates;
              if (!lowerNeedle) {
                if (preferPackage) {
                  pool = candidates.filter(c =>
                    c.packageScore >= 2 &&
                    c.role !== 'region' &&
                    !(c.role === '' && (c.textLength > 1000 || c.bbox.height > 800))
                  );
                } else {
                  const strong = candidates.filter(c => {
                    const folded = fold(c.text);
                    return c.signatureScore >= 6 && c.role === 'grid' &&
                      folded.includes('month_year country platform');
                  });
                  pool = strong;
                }
              }
              pool.sort((a, b) => b.score - a.score);
              const best = pool[0];
              if (!best) return {selected: null, total};
              const target = visualContainerFor(best.el, best.text);
              target.setAttribute('data-pbi-auto-target', token);
              return {selected: {
                token,
                visual_index: best.listIndex,
                frame_url: location.href,
                score: Math.round(best.score),
                signature_score: best.signatureScore,
                package_signature_score: best.packageScore,
                visible_terms: best.visibleTerms,
                source_role: best.role,
                target_role: target.getAttribute('role') || '',
                aria_label: best.aria,
                title: best.title,
                heading: best.heading,
                text_sample: best.text,
                bbox: best.bbox
              }, total};
            }
            """,
            {
                "needle": visual_name,
                "visualIndex": visual_index,
                "startIndex": start_index,
                "token": f"pbi-{uuid.uuid4().hex}",
                "preferPackage": prefer_package,
            },
        )
        return result.get("selected"), start_index + int(result.get("total") or 0)
    except PlaywrightError:
        return None, start_index


def locate_visual(page, visual_name: str | None, visual_index: int | None, *, prefer_package: bool = False) -> VisualTarget:
    if visual_index is not None and visual_index <= 0:
        raise PowerBIAbort("--visual-index phải là số >= 1.")
    matches: list[VisualTarget] = []
    start_index = 0
    for frame in all_frames(page):
        descriptor, start_index = mark_visual_in_frame(frame, visual_name, visual_index, start_index, prefer_package=prefer_package)
        if descriptor:
            locator = frame.locator(f'[data-pbi-auto-target="{descriptor["token"]}"]').first
            matches.append(VisualTarget(frame=frame, locator=locator, token=descriptor["token"], descriptor=descriptor))
    if not matches:
        if visual_index is not None:
            raise PowerBIAbort(
                f"Không tìm thấy visual_index={visual_index}. Chạy `python scripts/powerbi_pull.py --list-visuals` để lấy index hiện tại."
            )
        if visual_name:
            raise PowerBIAbort(
                f"Không tìm thấy visual {visual_name!r}. Chạy `python scripts/powerbi_pull.py --list-visuals` để lấy đúng tên."
            )
        if prefer_package:
            raise PowerBIAbort(
                "Chưa thấy visual có dấu hiệu package/subscription đủ mạnh để auto-export. "
                "Chạy --list-visuals --section/--report-url rồi truyền --visual-index rõ ràng."
            )
        raise PowerBIAbort(
            "Chưa thấy grid BusMetrics thật để export (cần role=grid và signature>=6). "
            "Script đã dừng thay vì chọn visual yếu/sai."
        )
    matches.sort(key=lambda item: item.descriptor.get("score", 0), reverse=True)
    chosen = matches[0]
    label = chosen.descriptor.get("aria_label") or chosen.descriptor.get("heading") or chosen.descriptor.get("title")
    print(
        "Visual được chọn: "
        f"index={chosen.descriptor.get('visual_index')} "
        f"role={chosen.descriptor.get('source_role')} "
        f"signature={chosen.descriptor.get('signature_score')} "
        f"package_signature={chosen.descriptor.get('package_signature_score', 0)} "
        f"{normalize_text(label or chosen.descriptor.get('text_sample') or '(không có tên)', 160)}"
    )
    return chosen


def js_click_more_options(frame, token: str) -> bool:
    try:
        return bool(
            frame.evaluate(
                """
                (token) => {
                  const target = document.querySelector(`[data-pbi-auto-target="${token}"]`);
                  if (!target) return false;
                  const visible = (el) => {
                    const r = el.getBoundingClientRect();
                    const s = getComputedStyle(el);
                    return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
                      s.visibility !== 'hidden' && s.display !== 'none';
                  };
                  const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
                  const fold = (s) => norm(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
                  const name = (el) => norm(
                    el.getAttribute('aria-label') || el.getAttribute('title') || el.innerText || el.textContent
                  ).toLowerCase();
                  const t = target.getBoundingClientRect();
                  const buttons = [...document.querySelectorAll('button, [role="button"]')]
                    .filter(visible)
                    .map(el => {
                      const r = el.getBoundingClientRect();
                      const n = name(el);
                      const folded = fold(n + ' ' + (el.className || ''));
                      const dx = Math.max(0, Math.max(t.left - r.right, r.left - t.right));
                      const dy = Math.max(0, Math.max(t.top - r.bottom, r.top - t.bottom));
                      return {el, n, folded, distance: Math.sqrt(dx * dx + dy * dy), area: r.width * r.height};
                    })
                    .filter(x => (
                      x.folded.includes('vcmenu') ||
                      x.n.includes('more options') ||
                      x.folded.includes('xem them tuy chon') ||
                      x.folded.includes('tuy chon khac') ||
                      x.folded.includes('them tuy chon') ||
                      x.n === '...' ||
                      x.n === '…'
                    ));
                  buttons.sort((a, b) => a.distance - b.distance || a.area - b.area);
                  const button = buttons[0]?.el;
                  if (!button) return false;
                  const r = button.getBoundingClientRect();
                  const x = r.left + r.width / 2;
                  const y = r.top + r.height / 2;
                  for (const type of ['mouseover', 'mousedown', 'mouseup', 'click']) {
                    button.dispatchEvent(new MouseEvent(type, {bubbles: true, clientX: x, clientY: y, buttons: type === 'mousedown' ? 1 : 0}));
                  }
                  return true;
                }
                """,
                token,
            )
        )
    except PlaywrightError:
        return False


def click_more_options(target: VisualTarget) -> None:
    target.locator.scroll_into_view_if_needed(timeout=20_000)
    target.locator.hover(timeout=20_000)
    target.frame.wait_for_timeout(1_000)
    if js_click_more_options(target.frame, target.token):
        target.frame.wait_for_timeout(1_000)
        return
    candidates = (
        lambda: target.locator.get_by_role("button", name=MORE_OPTIONS_RE).first,
        lambda: target.frame.get_by_role("button", name=MORE_OPTIONS_RE).first,
    )
    for build in candidates:
        try:
            button = build()
            if button.is_visible(timeout=1_000):
                button.click(timeout=5_000)
                return
        except PlaywrightError:
            continue
    raise PowerBIAbort("Không bấm được menu More options của visual. Hãy chạy --headed --list-visuals để kiểm tra tên visual.")


def try_click_locator(locator, *, timeout: int = 3_000) -> bool:
    try:
        if locator.is_visible(timeout=timeout):
            locator.click(timeout=timeout)
            return True
    except PlaywrightError:
        return False
    return False


def click_by_folded_terms(
    page,
    alternatives: list[list[str]],
    description: str,
    *,
    timeout_seconds: float = 10,
    selector: str = 'button, [role="button"], [role="menuitem"], [role="radio"], [role="option"], [role="checkbox"]',
) -> bool:
    deadline = time.monotonic() + timeout_seconds
    while time.monotonic() < deadline:
        for frame in all_frames(page):
            try:
                clicked = frame.evaluate(
                    """
                    ({alternatives, selector}) => {
                      const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
                      const fold = (s) => norm(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
                      const visible = (el) => {
                        const r = el.getBoundingClientRect();
                        const s = getComputedStyle(el);
                        return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
                          s.visibility !== 'hidden' && s.display !== 'none';
                      };
                      const isDisabled = (el) => {
                        const aria = (el.getAttribute('aria-disabled') || '').toLowerCase();
                        return aria === 'true' || el.disabled || el.getAttribute('disabled') !== null;
                      };
                      const nodes = [...document.querySelectorAll(selector)]
                        .filter(el => visible(el) && !isDisabled(el))
                        .map(el => {
                          const label = norm([
                            el.getAttribute('aria-label') || '',
                            el.getAttribute('title') || '',
                            el.innerText || el.textContent || ''
                          ].join(' '));
                          const r = el.getBoundingClientRect();
                          return {el, label, folded: fold(label), role: el.getAttribute('role') || '', area: r.width * r.height};
                        });
                      for (const alternative of alternatives) {
                        const terms = alternative.map(fold).filter(Boolean);
                        const matches = nodes.filter(x => terms.every(term => x.folded.includes(term)));
                        matches.sort((a, b) => {
                          const roleScore = (x) => /menuitem|radio|option|button/.test(x.role) ? 0 : 1;
                          return roleScore(a) - roleScore(b) || a.area - b.area;
                        });
                        const target = matches[0]?.el;
                        if (target) {
                          const r = target.getBoundingClientRect();
                          const x = r.left + r.width / 2;
                          const y = r.top + r.height / 2;
                          target.dispatchEvent(new MouseEvent('mouseover', {bubbles: true, clientX: x, clientY: y}));
                          target.dispatchEvent(new MouseEvent('mousedown', {bubbles: true, clientX: x, clientY: y, buttons: 1}));
                          target.dispatchEvent(new MouseEvent('mouseup', {bubbles: true, clientX: x, clientY: y}));
                          target.dispatchEvent(new MouseEvent('click', {bubbles: true, clientX: x, clientY: y}));
                          try { target.click(); } catch (e) {}
                          return true;
                        }
                      }
                      return false;
                    }
                    """,
                    {"alternatives": alternatives, "selector": selector},
                )
                if clicked:
                    return True
            except PlaywrightError:
                continue
        page.wait_for_timeout(400)
    return False


def click_by_role_or_text(page, pattern: re.Pattern[str], description: str, *, roles: Iterable[str]) -> None:
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        for frame in all_frames(page):
            for role in roles:
                try:
                    locator = frame.get_by_role(role, name=pattern).first
                    if try_click_locator(locator, timeout=700):
                        return
                except PlaywrightError:
                    continue
            try:
                text_locator = frame.get_by_text(pattern).first
                if try_click_locator(text_locator, timeout=700):
                    return
            except PlaywrightError:
                continue
        page.wait_for_timeout(500)
    raise PowerBIAbort(f"Không tìm thấy nút/mục '{description}' trong giao diện Power BI.")


def click_export_data_menu(page) -> None:
    if click_by_folded_terms(page, [["export", "data"], ["xuat", "du lieu"]], "Export data/Xuất dữ liệu"):
        return
    click_by_role_or_text(page, EXPORT_DATA_RE, "Export data/Xuất dữ liệu", roles=("menuitem", "button"))


def choose_data_kind(page, requested: str) -> str:
    primary = UNDERLYING_RE if requested == "underlying" else SUMMARIZED_RE
    fallback = SUMMARIZED_RE if requested == "underlying" else UNDERLYING_RE
    primary_name = "Underlying data" if requested == "underlying" else "Summarized data"
    fallback_name = "Summarized data" if requested == "underlying" else "Underlying data"
    export_choice_selector = (
        'button, [role="button"], [role="menuitem"], [role="radio"], [role="option"], '
        '[role="checkbox"], label, mat-radio-button'
    )

    if requested == "summarized" and click_by_folded_terms(
        page,
        [["summarized", "data"], ["du lieu", "tom tat"], ["data", "current", "layout"], ["bo cuc", "hien tai"]],
        primary_name,
        timeout_seconds=5,
        selector=export_choice_selector,
    ):
        return "summarized"
    if requested == "underlying" and click_by_folded_terms(
        page,
        [["underlying", "data"], ["du lieu", "co ban"], ["du lieu", "chi tiet"]],
        primary_name,
        timeout_seconds=5,
        selector=export_choice_selector,
    ):
        return "underlying"
    if click_choice(page, primary):
        return requested
    if requested == "underlying" and click_by_folded_terms(
        page,
        [["data", "current", "layout"], ["summarized", "data"], ["du lieu", "tom tat"], ["bo cuc", "hien tai"]],
        fallback_name,
        timeout_seconds=5,
        selector=export_choice_selector,
    ):
        print("Không chọn được Underlying data, đã fallback sang Summarized data.")
        return "summarized"
    if requested == "underlying" and click_choice(page, fallback):
        print("Không chọn được Underlying data, đã fallback sang Summarized data.")
        return "summarized"
    if requested == "summarized" and click_by_folded_terms(
        page,
        [["underlying", "data"], ["du lieu", "co ban"], ["du lieu", "chi tiet"]],
        fallback_name,
        timeout_seconds=5,
        selector=export_choice_selector,
    ):
        print("Không chọn được Summarized/current layout, đã fallback sang Underlying data.")
        return "underlying"
    raise PowerBIAbort(f"Không chọn được {primary_name} hoặc fallback {fallback_name}.")


def click_choice(page, pattern: re.Pattern[str]) -> bool:
    for frame in all_frames(page):
        for role in ("radio", "option", "button"):
            try:
                locator = frame.get_by_role(role, name=pattern).first
                if role == "radio" and locator.is_visible(timeout=700):
                    locator.check(timeout=2_000)
                    return True
                if try_click_locator(locator, timeout=700):
                    return True
            except PlaywrightError:
                continue
        try:
            text_locator = frame.get_by_text(pattern).first
            if try_click_locator(text_locator, timeout=700):
                return True
        except PlaywrightError:
            continue
    return False


def open_format_dropdown_button(page) -> bool:
    for frame in all_frames(page):
        try:
            clicked = frame.evaluate(
                """
                () => {
                  const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
                  const visible = (el) => {
                    const r = el.getBoundingClientRect();
                    const style = getComputedStyle(el);
                    return r.width > 0 && r.height > 0 && style.visibility !== 'hidden' && style.display !== 'none';
                  };
                  const buttons = [...document.querySelectorAll('mat-dialog-container button, .cdk-overlay-pane button, button, [role="button"]')]
                    .filter(visible)
                    .map(el => {
                      const label = norm([
                        el.getAttribute('aria-label') || '',
                        el.getAttribute('title') || '',
                        el.innerText || el.textContent || ''
                      ].join(' '));
                      return {el, label};
                    })
                    .filter(x => /\\.xlsx|\\.csv|excel|csv/i.test(x.label));
                  const target = buttons[0]?.el;
                  if (!target) return false;
                  const r = target.getBoundingClientRect();
                  const x = r.left + r.width / 2;
                  const y = r.top + r.height / 2;
                  target.dispatchEvent(new MouseEvent('mouseover', {bubbles: true, clientX: x, clientY: y}));
                  target.dispatchEvent(new MouseEvent('mousedown', {bubbles: true, clientX: x, clientY: y, buttons: 1}));
                  target.dispatchEvent(new MouseEvent('mouseup', {bubbles: true, clientX: x, clientY: y}));
                  target.dispatchEvent(new MouseEvent('click', {bubbles: true, clientX: x, clientY: y}));
                  try { target.click(); } catch (e) {}
                  return true;
                }
                """
            )
            if clicked:
                return True
        except PlaywrightError:
            continue
    return False


def choose_format(page, file_format: str) -> None:
    option_re = re.compile(rf"(\.{file_format}\b|{file_format}\b|{'Excel' if file_format == 'xlsx' else 'CSV'})", re.I)
    for frame in all_frames(page):
        try:
            combo = frame.get_by_role("combobox", name=FORMAT_LABEL_RE).first
            if combo.is_visible(timeout=700):
                combo.click(timeout=2_000)
                page.wait_for_timeout(500)
                click_by_role_or_text(page, option_re, file_format, roles=("option", "menuitem", "button"))
                return
        except PlaywrightError:
            continue
    if click_choice(page, option_re):
        return
    if file_format == "csv" and open_format_dropdown_button(page):
        page.wait_for_timeout(500)
        if click_by_folded_terms(
            page,
            [["csv"], [".csv"]],
            "csv",
            timeout_seconds=5,
            selector='button, [role="button"], [role="option"], [role="menuitem"], mat-option',
        ):
            return
    if file_format == "xlsx" and click_by_folded_terms(page, [["xlsx"], ["excel"]], "xlsx", timeout_seconds=4):
        return
    if file_format == "csv" and click_by_folded_terms(page, [["csv"]], "csv", timeout_seconds=4):
        return
    if file_format == "xlsx":
        print("Không thấy ô chọn định dạng; giữ mặc định của Power BI (thường là XLSX).")
        return
    raise PowerBIAbort("Không chọn được định dạng CSV trong dialog export.")


def wait_click_export_button(page) -> None:
    deadline = time.monotonic() + 60
    last_seen = False
    while time.monotonic() < deadline:
        for frame in all_frames(page):
            try:
                clicked = frame.evaluate(
                    """
                    () => {
                      const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
                      const fold = (s) => norm(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase();
                      const visible = (el) => {
                        const r = el.getBoundingClientRect();
                        const s = getComputedStyle(el);
                        return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
                          s.visibility !== 'hidden' && s.display !== 'none';
                      };
                      const disabled = (el) => {
                        const aria = (el.getAttribute('aria-disabled') || '').toLowerCase();
                        return aria === 'true' || el.disabled || el.getAttribute('disabled') !== null;
                      };
                      const nodes = [...document.querySelectorAll(
                        'mat-dialog-container button, .mat-mdc-dialog-container button, mat-dialog-actions button, .cdk-overlay-pane button'
                      )].filter(el => visible(el) && !disabled(el));
                      const candidates = nodes.map(el => {
                        const label = [
                          el.getAttribute('aria-label') || '',
                          el.getAttribute('title') || '',
                          el.innerText || el.textContent || ''
                        ].join(' ');
                        const f = fold(label);
                        const cls = String(el.className || '');
                        let score = 0;
                        if (f.includes('export') || f.includes('xuat')) score += 100;
                        if (cls.includes('primaryBtn')) score += 30;
                        if (cls.includes('exportButton')) score += 20;
                        return {el, score};
                      }).filter(x => x.score >= 100);
                      candidates.sort((a, b) => b.score - a.score);
                      const target = candidates[0]?.el;
                      if (!target) return false;
                      const r = target.getBoundingClientRect();
                      const x = r.left + r.width / 2;
                      const y = r.top + r.height / 2;
                      target.dispatchEvent(new MouseEvent('mouseover', {bubbles: true, clientX: x, clientY: y}));
                      target.dispatchEvent(new MouseEvent('mousedown', {bubbles: true, clientX: x, clientY: y, buttons: 1}));
                      target.dispatchEvent(new MouseEvent('mouseup', {bubbles: true, clientX: x, clientY: y}));
                      target.dispatchEvent(new MouseEvent('click', {bubbles: true, clientX: x, clientY: y}));
                      try { target.click(); } catch (e) {}
                      return true;
                    }
                    """
                )
                if clicked:
                    return
            except PlaywrightError:
                pass
            try:
                button = frame.get_by_role("button", name=EXPORT_BUTTON_RE).last
                if not button.is_visible(timeout=700):
                    continue
                last_seen = True
                disabled = button.get_attribute("aria-disabled", timeout=700)
                native_disabled = button.get_attribute("disabled", timeout=700)
                if disabled != "true" and native_disabled is None:
                    button.click(timeout=5_000)
                    return
            except PlaywrightError:
                continue
        page.wait_for_timeout(500)
    detail = "nút có hiện nhưng vẫn disabled" if last_seen else "không thấy nút"
    raise PowerBIAbort(f"Không bấm được nút Export/Xuất trong dialog ({detail}).")


def export_visual(page, target: VisualTarget, args: argparse.Namespace, output_path: Path) -> Path:
    click_more_options(target)
    click_export_data_menu(page)
    page.wait_for_timeout(1_000)
    actual_data_kind = choose_data_kind(page, args.data)
    choose_format(page, args.format)
    print(f"Đang export Power BI: data={actual_data_kind}, format={args.format}")
    with page.expect_download(timeout=args.download_timeout_ms) as download_info:
        wait_click_export_button(page)
    download = download_info.value
    output_path.parent.mkdir(parents=True, exist_ok=True)
    download.save_as(str(output_path))
    if not output_path.exists() or output_path.stat().st_size <= 0:
        raise PowerBIAbort(f"File tải về rỗng hoặc không tồn tại: {output_path}")
    ensure_export_sheet(output_path)
    print(f"Đã lưu file: {display_path(output_path)}")
    return output_path


def close_powerbi_overlays(page) -> None:
    for _ in range(3):
        try:
            page.keyboard.press("Escape")
            page.wait_for_timeout(350)
        except PlaywrightError:
            return
    for frame in all_frames(page):
        try:
            frame.evaluate(
                """
                () => {
                  const backdrops = [...document.querySelectorAll('.cdk-overlay-backdrop, .cdk-overlay-pane')];
                  for (const el of backdrops) {
                    const r = el.getBoundingClientRect();
                    if (r.width > 0 && r.height > 0) {
                      el.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape', bubbles: true}));
                      el.dispatchEvent(new MouseEvent('click', {bubbles: true, clientX: 5, clientY: 5}));
                    }
                  }
                }
                """
            )
        except PlaywrightError:
            continue
    try:
        page.mouse.click(20, 20)
        page.wait_for_timeout(300)
    except PlaywrightError:
        pass


def export_with_retries(page, args: argparse.Namespace, output_path: Path) -> Path:
    last_error: Exception | None = None
    custom_target = is_custom_report_target(args)
    strict_default_grid = is_default_busmetrics_target(args)
    expected_grid_month = expected_grid_month_for_args(args)
    retry_visual_name = args.visual
    retry_visual_index = args.visual_index
    for attempt in range(1, 4):
        try:
            close_powerbi_overlays(page)
            if strict_default_grid:
                ensure_busmetrics_grid_rendered(page, timeout_ms=args.render_timeout_ms, expected_month=expected_grid_month)
            target = locate_visual(page, retry_visual_name, retry_visual_index, prefer_package=custom_target)
            if custom_target and not retry_visual_name:
                retry_visual_name = (
                    target.descriptor.get("heading")
                    or target.descriptor.get("aria_label")
                    or target.descriptor.get("title")
                )
                retry_visual_index = None
            return export_visual(page, target, args, output_path)
        except (PowerBIAbort, PlaywrightError, PlaywrightTimeoutError) as exc:
            last_error = exc
            if attempt >= 3:
                break
            print(f"Export chưa thành công ở lần {attempt}; thử lại sau khi refresh visual.")
            close_powerbi_overlays(page)
            _scroll_to_render(page, delta_y=-1200)
            page.wait_for_timeout(1_500 * attempt)
            wait_for_report_idle(page, timeout_ms=45_000)
            if strict_default_grid:
                ensure_busmetrics_grid_rendered(page, timeout_ms=args.render_timeout_ms, expected_month=expected_grid_month)
    raise PowerBIAbort(f"Export vẫn lỗi sau 3 lần thử: {last_error}")


def ensure_export_sheet(path: Path) -> None:
    if path.suffix.lower() != ".xlsx":
        return
    try:
        from openpyxl import load_workbook
    except ImportError as exc:
        raise PowerBIAbort("Thiếu openpyxl nên không kiểm tra/rename worksheet XLSX được. Chạy python setup.py.") from exc
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Workbook contains no default style")
        workbook = load_workbook(path)
    try:
        if "Export" in workbook.sheetnames:
            return
        first = workbook[workbook.sheetnames[0]]
        old_name = first.title
        first.title = "Export"
        workbook.save(path)
        print(f"Đã đổi tên worksheet '{old_name}' thành 'Export' để tương thích parse_busmetrics_v2.py.")
    finally:
        workbook.close()


def cell_month_value(value: Any) -> str | None:
    if isinstance(value, datetime):
        return value.strftime("%Y-%m")
    if isinstance(value, date):
        return value.strftime("%Y-%m")
    if isinstance(value, str):
        text = value.strip()
        if re.fullmatch(r"\d{4}-\d{2}", text):
            return text
        m = re.match(r"(\d{4})-(\d{2})-\d{2}", text)
        if m:
            return f"{m.group(1)}-{m.group(2)}"
    return None


def extract_page_from_caption(caption: str) -> str | None:
    for line in caption.splitlines():
        folded = fold_text(line)
        if folded.startswith("page "):
            match = re.search(r"page\s+l\S*\s+(.+)", line, flags=re.I)
            if match:
                return normalize_text(match.group(1), 120)
    return None


def read_export_verification(path: Path) -> ExportVerification:
    if path.suffix.lower() != ".xlsx":
        raise PowerBIAbort("Chỉ kiểm chứng month/page tự động cho XLSX. Hãy dùng --format xlsx cho --month.")
    try:
        from openpyxl import load_workbook
    except ImportError as exc:
        raise PowerBIAbort("Thiếu openpyxl nên không đọc kiểm chứng XLSX được. Chạy python setup.py.") from exc

    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Workbook contains no default style")
        workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        sheet_name = "Export" if "Export" in workbook.sheetnames else workbook.sheetnames[0]
        sheet = workbook[sheet_name]
        header: list[str] | None = None
        month_values: set[str] = set()
        countries: set[str] = set()
        platforms: set[str] = set()
        row_count = 0
        filter_caption = ""
        filter_caption_row: int | None = None
        for row_number, row in enumerate(sheet.iter_rows(values_only=True), start=1):
            values = list(row)
            if not any(value is not None for value in values):
                continue
            first = values[0]
            if header is None and first == "Month_Year":
                header = [str(value) if value is not None else "" for value in values]
                continue
            text = "\n".join(str(value) for value in values if value is not None)
            if not filter_caption and ("Bộ lọc" in text or "Filter" in text):
                filter_caption = text
                filter_caption_row = row_number
                continue
            month_value = cell_month_value(first)
            if month_value:
                row_count += 1
                month_values.add(month_value)
                if header and "Platform" in header:
                    platform_index = header.index("Platform")
                    if platform_index < len(values) and values[platform_index]:
                        platforms.add(str(values[platform_index]))
                if header and "Country" in header:
                    country_index = header.index("Country")
                    if country_index < len(values) and values[country_index]:
                        countries.add(str(values[country_index]))
        if header is None:
            raise PowerBIAbort(f"Không tìm thấy header Month_Year trong {path}.")
        return ExportVerification(
            sheet_name=sheet_name,
            row_count=row_count,
            month_values=sorted(month_values),
            countries=sorted(countries),
            platforms=sorted(platforms),
            columns=[col for col in header if col],
            filter_caption=filter_caption,
            filter_caption_row=filter_caption_row,
            report_page=extract_page_from_caption(filter_caption),
        )
    finally:
        workbook.close()


def export_cell_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, datetime):
        return value.isoformat(sep=" ")
    if isinstance(value, date):
        return value.isoformat()
    return normalize_text(str(value), 500)


def trimmed_export_row(values: Iterable[Any]) -> list[str]:
    row = [export_cell_text(value) for value in values]
    while row and row[-1] == "":
        row.pop()
    return row


def export_filter_caption_row(row: list[str]) -> bool:
    folded = fold_text(" ".join(row))
    return "bo loc" in folded or "filter" in folded


def generic_header_index(rows: list[list[str]]) -> int | None:
    for index, row in enumerate(rows):
        if export_filter_caption_row(row):
            continue
        if sum(1 for value in row if value) >= 2:
            return index
    for index, row in enumerate(rows):
        if row and any(row) and not export_filter_caption_row(row):
            return index
    return None


def dedupe_columns(columns: list[str]) -> list[str]:
    out: list[str] = []
    seen: dict[str, int] = {}
    for index, column in enumerate(columns, start=1):
        base = column.strip() or f"Column_{index}"
        count = seen.get(base, 0) + 1
        seen[base] = count
        out.append(base if count == 1 else f"{base}_{count}")
    return out


def read_generic_export_verification(path: Path) -> GenericExportVerification:
    suffix = path.suffix.lower()
    sheet_name = "CSV" if suffix == ".csv" else ""
    rows: list[list[str]] = []
    if suffix == ".xlsx":
        try:
            from openpyxl import load_workbook
        except ImportError as exc:
            raise PowerBIAbort("Thiếu openpyxl nên không đọc kiểm chứng XLSX được. Chạy python setup.py.") from exc
        with warnings.catch_warnings():
            warnings.filterwarnings("ignore", message="Workbook contains no default style")
            workbook = load_workbook(path, read_only=True, data_only=True)
        try:
            sheet_name = "Export" if "Export" in workbook.sheetnames else workbook.sheetnames[0]
            sheet = workbook[sheet_name]
            rows = [trimmed_export_row(row) for row in sheet.iter_rows(values_only=True)]
        finally:
            workbook.close()
    elif suffix == ".csv":
        try:
            with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as handle:
                rows = [trimmed_export_row(row) for row in csv.reader(handle)]
        except OSError as exc:
            raise PowerBIAbort(f"Không đọc được CSV export: {path}") from exc
    else:
        raise PowerBIAbort(f"Không hỗ trợ verify generic cho định dạng: {path.suffix}")

    rows = [row for row in rows if any(row)]
    header_index = generic_header_index(rows)
    if header_index is None:
        raise PowerBIAbort(f"Export generic không có header/data đọc được: {path}")
    header = dedupe_columns(rows[header_index])
    data_rows = [
        row for row in rows[header_index + 1 :]
        if any(row) and not export_filter_caption_row(row)
    ]
    if not header or not any(header):
        raise PowerBIAbort(f"Export generic có header rỗng: {path}")
    if not data_rows:
        raise PowerBIAbort(f"Export generic không có data row sau header: {path}")

    sample_rows: list[dict[str, str]] = []
    for row in data_rows[:5]:
        sample_rows.append({column: (row[index] if index < len(row) else "") for index, column in enumerate(header)})
    return GenericExportVerification(
        sheet_name=sheet_name,
        row_count=len(data_rows),
        columns=header,
        sample_rows=sample_rows,
    )


def verify_generic_export_expectations(path: Path) -> GenericExportVerification:
    verification = read_generic_export_verification(path)
    print(
        "Kiểm tra export generic: "
        f"sheet={verification.sheet_name}, rows={verification.row_count}, "
        f"columns={json.dumps(verification.columns, ensure_ascii=False)}"
    )
    if verification.sample_rows:
        print("Sample rows:")
        print(json.dumps(verification.sample_rows, ensure_ascii=False, indent=2))
    return verification


def caption_has_expected_project(caption: str, expected_project: str) -> bool:
    folded_caption = fold_text(caption)
    folded_project = re.escape(fold_text(expected_project))
    return bool(re.search(rf"\bproject\s+(la|is|=)\s+{folded_project}(?=\b|$)", folded_caption))


# Bốn khoản chi hay bị hiểu nhầm là "BI không có". Chúng vắng khỏi bản xuất khi KHÔNG được
# chọn trong bộ chỉ số option_bs1 — và caption dòng 1 của mỗi file xuất ghi rõ bộ đó, nên
# không cần đoán: đọc caption là biết cột vắng vì bị bỏ chọn hay vì nguồn thật sự không có.
OVERHEAD_METRICS = ("ME Booking", "ME Branding", "ME Tool", "Lương NS")


def warn_metrics_not_selected(caption: str) -> list[str]:
    """Cảnh báo khoản chi nào KHÔNG nằm trong bộ chỉ số của bản xuất này."""
    folded = fold_text(caption)
    if "option_bs1" not in folded:
        return []
    missing = [m for m in OVERHEAD_METRICS if fold_text(m) not in folded]
    if missing:
        print(
            "Lưu ý bộ chỉ số: bản xuất này KHÔNG chọn " + ", ".join(missing)
            + ". Cột vắng ở đây là do bộ chỉ số option_bs1, KHÔNG phải nguồn không có số. "
            "Lấy các khoản đó bằng: python scripts/powerbi_me_totals.py --months YYYY-MM"
        )
    return missing


def verify_export_expectations(
    path: Path,
    *,
    date_filter: DateFilterExpectation | None,
    page_name: str | None,
    expected_project: str | None = None,
) -> ExportVerification:
    verification = read_export_verification(path)
    expected_columns = list(BUSMETRICS_EXPORT_COLUMNS)
    if verification.columns != expected_columns:
        raise PowerBIAbort(
            "Export sai schema BusMetrics: "
            f"columns={json.dumps(verification.columns, ensure_ascii=False)}, "
            f"cần={json.dumps(expected_columns, ensure_ascii=False)}."
        )
    # Caption phải CÓ MẶT — nó là bằng chứng bộ chỉ số nào đang được chọn, và mọi phép kiểm
    # option_bs / option_dimension / option_bs1 bên dưới đọc từ nó. Nhưng VỊ TRÍ của nó là
    # chuyện của Power BI, không phải của ta: bản xuất ngày 25/08/2026 đặt caption ở CUỐI
    # file (dòng 546, sau dòng Total) thay vì dòng 1. Khoá cứng "phải ở dòng 1" làm mọi lượt
    # kéo tháng đều dừng ở bước kiểm dù file đã tải đúng và đủ.
    if not verification.filter_caption:
        raise PowerBIAbort(
            "Bản xuất không có caption bộ lọc — không xác minh được bộ chỉ số đang chọn, "
            "nên không dùng file này. Kiểm lại visual đã export."
        )
    # Caption của Power BI có HAI KHUÔN, tuỳ bản dựng:
    #   (cũ)  mỗi tham số một dòng, mang tên kỹ thuật:  'option_bs'[parameter] is Month_Year
    #   (mới, thấy 25/08/2026) một khối chữ người đọc:  ... Parameter là Month_Year Parameter là Re, IAP, ...
    # Chỗ cần canh vẫn y nguyên: option_bs phải là Month_Year (KHÔNG phải Date — nhịp ngày),
    # và option_dimension phải gồm Country + Platform, không kèm Date/Project. Đọc theo TỪNG
    # ĐOẠN "Parameter là …" nên canh được cả hai khuôn; khoá cứng khuôn cũ thì mọi lượt kéo
    # đều dừng dù file tải về đúng.
    folded_caption_lines = [fold_text(line) for line in verification.filter_caption.splitlines() if line.strip()]
    param_segments = [
        fold_text(seg)
        for seg in re.split(r"parameter\s+(?:la|is)\s+", fold_text(verification.filter_caption))[1:]
    ]
    # Đoạn tham số dừng trước từ khoá mở đoạn kế tiếp (project/page/date) để không nuốt sang đoạn sau.
    param_segments = [re.split(r"(?:project (?:la|is)|page (?:la|is)|date )", seg)[0] for seg in param_segments]

    def _param_pick(*required: str) -> str:
        """Đoạn tham số chứa đủ các từ khoá yêu cầu — dùng cho khuôn caption mới."""
        for seg in param_segments:
            if all(token in seg for token in required):
                return seg
        return ""

    option_bs_line = next(
        (line for line in folded_caption_lines if "'option_bs'[parameter]" in line),
        "",
    ) or next((seg for seg in param_segments if seg.strip() == "month_year"), "")
    if "month_year" not in option_bs_line or "date" in option_bs_line:
        raise PowerBIAbort(
            "Export chưa khóa option_bs=Month_Year; "
            f"caption hiện tại: {normalize_text(verification.filter_caption, 500)}"
        )
    option_dimension_line = next(
        (line for line in folded_caption_lines if "'option_dimension'[parameter]" in line),
        "",
    ) or _param_pick("country", "platform")
    if (
        "country" not in option_dimension_line
        or "platform" not in option_dimension_line
        or "project" in option_dimension_line
        or "date " in option_dimension_line
    ):
        raise PowerBIAbort(
            "Export chưa khóa option_dimension gồm Country+Platform (không Date/Project); "
            f"caption hiện tại: {normalize_text(verification.filter_caption, 500)}"
        )
    if date_filter:
        if verification.month_values != date_filter.month_values:
            raise PowerBIAbort(
                f"Export chưa đúng kỳ: Month_Year={verification.month_values}, kỳ cần lấy={date_filter.month_values}."
            )
        has_start = date_filter.caption_start in verification.filter_caption
        has_upper = any(value in verification.filter_caption for value in date_filter.caption_upper_values)
        if not has_start or not has_upper:
            raise PowerBIAbort(
                f"Export chưa có filter caption đúng {date_filter.caption_description} "
                f"(upper bound chấp nhận: {date_filter.caption_upper_values}). "
                f"Caption hiện tại: {normalize_text(verification.filter_caption, 500)}"
            )
    expected_page = (page_name or "").strip()
    if expected_page and verification.report_page and fold_text(verification.report_page) != fold_text(expected_page):
        raise PowerBIAbort(
            f"Export sai page: caption page={verification.report_page!r}, page cần lấy={expected_page!r}."
        )
    if expected_project and not caption_has_expected_project(verification.filter_caption, expected_project):
        raise PowerBIAbort(
            f"Export sai project: caption không có project={expected_project!r}. "
            f"Caption hiện tại: {normalize_text(verification.filter_caption, 500)}"
        )
    if "country_name" in fold_text(verification.filter_caption):
        raise PowerBIAbort(
            "Export vẫn còn filter country_name trong caption; cần clear tất cả quốc gia. "
            f"Caption hiện tại: {normalize_text(verification.filter_caption, 500)}"
        )
    if len(verification.countries) < 4:
        raise PowerBIAbort(
            f"Export có quá ít Country distinct ({len(verification.countries)}): {verification.countries}. "
            "Có khả năng report vẫn đang bị filter 1 nước."
        )
    warn_metrics_not_selected(verification.filter_caption)
    print(
        "Kiểm tra export: "
        f"sheet={verification.sheet_name}, rows={verification.row_count}, "
        f"Month_Year={','.join(verification.month_values) or '(none)'}, "
        f"CountryDistinct={len(verification.countries)}, "
        f"Platform={','.join(verification.platforms) or '(none)'}, "
        f"page={verification.report_page or '(không đọc được)'}"
    )
    return verification


def parse_target_months(args: argparse.Namespace) -> list[str]:
    """Các tháng mà `--parse` sẽ ghi vào cây BusMetrics, dạng 'YYYY-MM'.

    Rỗng = lệnh không có date filter nên không biết trước bản xuất gồm tháng nào.
    """
    if args.month:
        return [args.month]
    date_range = cli_date_range(args)
    if date_range:
        return month_values_between(*date_range)
    return []


def abort_if_parse_target_conflicts(args: argparse.Namespace, project_scope: ProjectScope) -> None:
    """Cổng hạt dữ liệu chạy TRƯỚC khi mở phiên Playwright, cho lượt có `--parse`.

    Vì sao đứng ở đây chứ không chỉ ở parse_busmetrics_v2.py: cổng bên đó chỉ lên tiếng SAU
    khi lượt kéo đã mở trình duyệt, đăng nhập và tải xong file xlsx — người chạy mất trọn một
    phiên rồi mới biết là không được ghi. Người ta gõ `--parse` ngay trên dòng lệnh này, nên
    chỗ chặn phải ở đúng chữ họ gõ.

    Vì sao chặn: bộ ghi qua giao diện (parse_busmetrics_v2.py) chỉ có hạt THÁNG, còn cây
    BusMetrics hiện nay do scripts/powerbi_api_pull.py sinh ở hạt NGÀY, CÙNG tên file. Trộn
    dòng THÁNG vào cây NGÀY làm doanh thu tháng phồng ~1,9x mà số dòng KHÔNG đổi (đo thật:
    JP × iOS T7/2026 563.970.622 → 1.090.835.013 = 1,93x), và xoá mất các cột nguồn mới
    (Transfer, FO).

    Dùng lại nguyên hàm soi của parse_busmetrics_v2.py (preflight_targets + thông điệp của
    abort_on_grain_conflict) thay vì chép logic: hai bản chép tay sẽ trôi khỏi nhau, và lúc
    đó cổng ngoài cửa lại nói khác cổng trong nhà.
    """
    # Nhập trễ: chỉ lượt có --parse mới cần (kéo pandas + registry). catch_warnings để lời
    # gọi warnings.filterwarnings("ignore") ở cấp module của bộ parse không đè bộ lọc cảnh
    # báo của tiến trình này.
    with warnings.catch_warnings():
        import parse_busmetrics_v2 as bm_parse  # noqa: PLC0415

    months = parse_target_months(args)
    if not months:
        # Không có date filter ⇒ không biết bản xuất gồm tháng nào. Soi mọi tháng của mọi năm
        # đã có trong cây (bộ parse ghi vào <Business Metrics>/<năm>/) — thà chặn rộng còn hơn
        # để lọt, vì lượt ghi cũng không biết trước nó sẽ đụng file nào.
        years = (
            sorted(p.name for p in BM_ROOT.iterdir() if p.is_dir() and p.name.isdigit())
            if BM_ROOT.is_dir() else []
        )
        months = [f"{y}-{m:02d}" for y in years for m in range(1, 13)]
    if not months:
        return  # cây chưa có gì để đụng

    stamps = [date(int(m[:4]), int(m[5:7]), 1) for m in months]
    # Dựng đúng khuôn đầu vào của preflight_targets: mọi (thị trường × nền tảng) mà bộ parse
    # có thể ghi ra. Danh sách lấy từ chính khai báo bộ parse đọc (view `bm_parse` của
    # config/markets.json + PLATFORM_MAP), không gõ cứng — thêm thị trường là cổng tự phủ theo.
    platforms = sorted(set(bm_parse.PLATFORM_MAP.values()))
    out_files = {
        (market, plat): [{"Date": d} for d in stamps]
        for market in market_codes(view="bm_parse")
        for plat in platforms
    }
    overhead_rows = [{"Date": d} for d in stamps]

    problems = bm_parse.preflight_targets(
        out_files, overhead_rows, BM_ROOT, project_scope.project_code
    )
    if not problems:
        return
    try:
        bm_parse.abort_on_grain_conflict(problems)
    except SystemExit as exc:  # hàm kia thoát bằng SystemExit(2); ở đây phải là lỗi của lệnh này
        raise PowerBIAbort(
            "Dừng TRƯỚC khi mở phiên Power BI: cây BusMetrics đích không cùng khuôn với --parse "
            "(chi tiết ngay bên trên). Bỏ --parse để chỉ tải file xlsx, hoặc kéo qua "
            "scripts/powerbi_api_pull.py."
        ) from exc


def run_parser(path: Path, *, project_scope: ProjectScope | None = None) -> None:
    parser_path = REPO_ROOT / "scripts" / "parse_busmetrics_v2.py"
    command = [sys.executable, str(parser_path), "--input", str(path)]
    if project_scope is not None:
        command.extend(["--project", project_scope.project, "--code", project_scope.project_code])
    sys.stdout.flush()
    result = subprocess.run(
        command,
        cwd=REPO_ROOT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        raise PowerBIAbort(f"parse_busmetrics_v2.py lỗi với exit code {result.returncode}.")


COVERAGE_MANIFEST = raw_dir("Business Metrics", "_pull_coverage.json", code=PROJECT)


def record_month_coverage(args: argparse.Namespace) -> None:
    """Ghi lại lượt kéo tháng nào, kéo lúc nào, slicer tới ngày nào.

    Grid BusMetrics là nhịp THÁNG: 1 dòng cho cả tháng, KHÔNG có cột nào cho biết
    tháng đó gồm bao nhiêu ngày. Một tháng kéo giữa tháng (BI mới có tới ngày 20)
    trông giống hệt một tháng đủ 30 ngày → mọi so sánh PoP/YoY sau đó lệch im lặng
    (sự cố 05/08/2026: T6/2026 chỉ có 01–20/06 mà không ai biết).
    Sổ này là chỗ DUY NHẤT chứng minh một tháng đã đóng hay chưa.
    """
    month = (getattr(args, "month", None) or "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}", month):
        return
    year, mon = int(month[:4]), int(month[5:7])
    month_end = date(year, mon, calendar.monthrange(year, mon)[1])
    pulled_at = datetime.now().date()
    entry = {
        "pulled_at": pulled_at.isoformat(),
        "month_end": month_end.isoformat(),
        # BI chỉ có trọn tháng SAU khi tháng đã kết thúc. Kéo trong tháng ⇒ chắc chắn cụt.
        "complete": pulled_at > month_end,
    }
    if not entry["complete"]:
        entry["note"] = "kéo trước khi tháng kết thúc ⇒ dữ liệu tháng này CỤT, đừng dùng cho PoP/YoY"
    try:
        book: dict[str, Any] = {}
        if COVERAGE_MANIFEST.exists():
            book = json.loads(COVERAGE_MANIFEST.read_text(encoding="utf-8"))
        book[month] = entry
        COVERAGE_MANIFEST.parent.mkdir(parents=True, exist_ok=True)
        COVERAGE_MANIFEST.write_text(
            json.dumps(dict(sorted(book.items())), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    except (OSError, ValueError) as exc:
        print(f"Cảnh báo: không ghi được sổ độ phủ tháng ({exc}).", file=sys.stderr)
        return
    if entry["complete"]:
        print(f"Sổ độ phủ: {month} = trọn tháng (kéo {pulled_at}, tháng đóng {month_end}).")
    else:
        print(
            f"Sổ độ phủ: {month} = CỤT — kéo ngày {pulled_at} trong khi tháng chỉ đóng {month_end}. "
            "Kéo lại sau khi tháng kết thúc trước khi dùng cho so sánh kỳ."
        )


def apply_default_busmetrics_pull_state(
    page,
    *,
    project_scope: ProjectScope | None,
    all_platforms: bool,
    slicer_range: tuple[str, str] | None,
    render_timeout_ms: int,
    report_url: str,
    expected_grid_month: str | None,
    force_parameters: bool = False,
) -> None:
    close_powerbi_overlays(page)
    if project_scope is not None:
        set_busmetrics_default_scope(page, project_scope.project)
    set_busmetrics_field_parameters(page, force=force_parameters)
    if all_platforms:
        set_platform_all(page)
        wait_for_report_idle(page, timeout_ms=90_000)
    if slicer_range:
        start_str, end_str = slicer_range
        set_date_range(page, start_str, end_str)
        wait_for_report_render(page, render_timeout_ms, report_url)
    ensure_busmetrics_grid_rendered(
        page,
        timeout_ms=render_timeout_ms,
        expected_month=expected_grid_month,
    )


def pull(args: argparse.Namespace) -> int:
    custom_target = is_custom_report_target(args)
    default_busmetrics_target = is_default_busmetrics_target(args)
    report_url = resolve_report_url(args)
    if custom_target and args.parse:
        raise PowerBIAbort("--parse chỉ áp dụng cho BusMetrics export mặc định, không áp dụng cho --section/--report-url.")
    project_scope = None if custom_target else resolve_project_scope(args.project)
    if args.parse and project_scope is not None:
        # Chặn ngay cửa vào: cây đích sai khuôn thì dừng TRƯỚC khi tốn một phiên Playwright.
        abort_if_parse_target_conflicts(args, project_scope)
    output_path = resolve_output_path(args, project_scope)
    expected_page = args.page.strip() if args.page is not None and args.page.strip() else None
    slicer_range = slicer_range_for_args(args)
    expected_grid_month = expected_grid_month_for_args(args)
    date_filter = date_filter_expectation_for_args(args)
    with sync_playwright() as playwright:
        session = open_authenticated_report(
            playwright,
            headless=not args.headed,
            render_timeout_ms=args.render_timeout_ms,
            report_url=report_url,
        )
        try:
            if expected_page:
                select_report_page(session.page, expected_page)
            if default_busmetrics_target:
                try:
                    apply_default_busmetrics_pull_state(
                        session.page,
                        project_scope=project_scope,
                        all_platforms=args.all_platforms,
                        slicer_range=slicer_range,
                        render_timeout_ms=args.render_timeout_ms,
                        report_url=report_url,
                        expected_grid_month=expected_grid_month,
                    )
                except SessionExpired:
                    raise
                except PowerBIAbort as first_error:
                    print(
                        "BusMetrics chưa đạt cổng sau khi set scope/slicer "
                        f"({first_error}); đang Reset to default và áp lại một lần."
                    )
                    reset_powerbi_view_to_default(session.page)
                    if expected_page:
                        select_report_page(session.page, expected_page)
                    apply_default_busmetrics_pull_state(
                        session.page,
                        project_scope=project_scope,
                        all_platforms=args.all_platforms,
                        slicer_range=slicer_range,
                        render_timeout_ms=args.render_timeout_ms,
                        report_url=report_url,
                        expected_grid_month=expected_grid_month,
                        force_parameters=True,
                    )
            else:
                # Explicit/custom visual giữ hành vi generic; không ép field parameter/schema BusMetrics.
                close_powerbi_overlays(session.page)
                if project_scope is not None:
                    set_busmetrics_default_scope(session.page, project_scope.project)
                if args.all_platforms:
                    set_platform_all(session.page)
                    wait_for_report_idle(session.page, timeout_ms=90_000)
                if slicer_range:
                    start_str, end_str = slicer_range
                    set_date_range(session.page, start_str, end_str)
                    wait_for_report_render(session.page, args.render_timeout_ms, report_url)
            downloaded = export_with_retries(session.page, args, output_path)
        finally:
            close_session(session)
    if not default_busmetrics_target:
        verify_generic_export_expectations(downloaded)
    elif downloaded.suffix.lower() == ".xlsx":
        verify_export_expectations(
            downloaded,
            date_filter=date_filter,
            page_name=expected_page,
            expected_project=project_scope.project if project_scope else None,
        )
    elif date_filter:
        raise PowerBIAbort("Không thể tự kiểm chứng date filter với CSV; hãy dùng --format xlsx khi dùng --month hoặc --start/--end.")
    if args.parse:
        run_parser(downloaded, project_scope=project_scope)
    if default_busmetrics_target:
        record_month_coverage(args)
    return 0


def main() -> int:
    args = parse_args()
    if not (args.login or args.list_visuals or args.pull):
        args.pull = True
    try:
        validate_date_filter_args(args)
        if args.login:
            return login(args)
        if args.list_visuals:
            return list_visuals(args)
        return pull(args)
    except SessionExpired:
        print_login_required()
        return 1
    except (PowerBIAbort, PlaywrightError, PlaywrightTimeoutError) as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
