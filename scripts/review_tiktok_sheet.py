#!/usr/bin/env python3
"""Review TikTok UGC rows in the Mazii sheet.

Reads the cutoff time, fetches TikTok view count when due, and fills
status/payment/confidence fields using the TikTok post analysis skill data.
"""

from __future__ import annotations

import argparse
import asyncio
import importlib.util
import json
import shutil
import re
import sys
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from typing import Any

import gspread
from google.oauth2.service_account import Credentials
from gspread.utils import rowcol_to_a1

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent
LEGACY_PROBE_PATH = REPO_ROOT / ".codex" / "skills" / "tiktok-post-analysis" / "scripts" / "tiktok_post_probe.py"
PROBE_PATH = (
    LEGACY_PROBE_PATH
    if LEGACY_PROBE_PATH.exists()
    else REPO_ROOT / ".agents" / "skills" / "tiktok-post-analysis" / "scripts" / "tiktok_post_probe.py"
)
SPREADSHEET_ID = "1XNYb2dDpMYmJeBTbsiDwrk1vDQSJNHyatvdwcgjyNCY"
LEGACY_SERVICE_ACCOUNT_PATH = REPO_ROOT / "config" / "svc-mazii-community.json"
SERVICE_ACCOUNT_PATH = (
    LEGACY_SERVICE_ACCOUNT_PATH
    if LEGACY_SERVICE_ACCOUNT_PATH.exists()
    else REPO_ROOT / "config" / "sa-workspace.json"
)
SCOPES = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
RESULT_COLS = {
    "payment": 12,
    "status": 13,
    "comment": 14,
    "confidence": 16,
    "double_check": 17,
}

SHORT_LINK_RE = re.compile(
    r"(https?://(?:www\.)?(?:vt\.)?tiktok\.com/[^\s]+|(?:www\.)?tiktok\.com/[^\s]+|vt\.tiktok\.com/[^\s]+|tiktok\.com/[^\s]+)",
    re.IGNORECASE,
)
REQUIRED_HASHTAGS = {"mazii", "congdongjlpt"}
TOPIC_HINTS = {
    "jlpt",
    "onthi",
    "ôn thi",
    "học tiếng nhật",
    "hoc tieng nhat",
    "tiếng nhật",
    "tieng nhat",
    "nguoitrongcongdongjlpt",
}
KNOWN_VALID_HANDLES = {
    "ghientiengnhat8386",
    "ninihoctiengnhat",
    "pea24",
    "sansale1311",
    "metiengnhat_88",
    "tramtiengnhat88",
    "da.hu876",
    "ting.nht.kh.khum",
    "dechietrn",
    "cuoinam.dinhat",
    "reidanghoctiengnhat",
    "me_tiengnhat_88",
}
MAZII_VISUAL_TERMS = {
    "mazii",
    "kanji",
    "jlpt",
    "từ điển",
    "tieng nhat",
    "tiếng nhật",
    "luyen",
    "luyện",
    "ngữ pháp",
    "ngu phap",
    "flashcard",
    "tra cứu",
    "tra cuu",
    "dịch",
    "dich",
}
MAZII_MEDIA_IDENTITY_TERMS = {
    "mazii",
}
MAZII_APP_SCREEN_TERMS = {
    "flashcard",
    "tra cá»©u",
    "tra cuu",
    "tá»« Ä‘iá»ƒn",
    "tu dien",
    "dá»‹ch",
    "dich",
    "ngá»¯ phÃ¡p",
    "ngu phap",
    "luyen",
    "luyá»‡n",
    "luyen doc",
    "luyen noi",
    "luyen viet",
    "thi thu",
    "thithu",
    "minitest",
    "nop bai",
    "ná»™p bÃ i",
    "ket qua",
    "káº¿t quáº£",
    "time remaining",
    "timeremaining",
    "chon che do",
    "chá»n cháº¿ Ä‘á»™",
}
NEGATIVE_APP_TERMS = {
    "duolingo",
    "busuu",
    "lingodeer",
    "memrise",
    "quizlet",
    "anki",
}
MAX_OCR_IMAGES = 6
TMP_ROOT = REPO_ROOT / "tmp" / "tiktok_review"


def col_to_index(value: str | int) -> int:
    if isinstance(value, int):
        return value
    raw = str(value).strip()
    if raw.isdigit():
        return int(raw)
    total = 0
    for ch in raw.upper():
        if not ("A" <= ch <= "Z"):
            raise argparse.ArgumentTypeError(f"Invalid column: {value}")
        total = total * 26 + (ord(ch) - ord("A") + 1)
    return total


def col_to_a1(col: int) -> str:
    letters = ""
    while col:
        col, rem = divmod(col - 1, 26)
        letters = chr(ord("A") + rem) + letters
    return letters


def quote_sheet_title(title: str) -> str:
    return "'" + title.replace("'", "''") + "'"

spec = importlib.util.spec_from_file_location("tiktok_post_probe", PROBE_PATH)
if spec is None or spec.loader is None:
    raise SystemExit(f"Could not load probe module from {PROBE_PATH}")
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


@lru_cache(maxsize=1)
def get_ocr_engine() -> Any | None:
    try:
        from rapidocr_onnxruntime import RapidOCR
    except ImportError:
        return None
    return RapidOCR()


def make_client() -> gspread.Client:
    if not SERVICE_ACCOUNT_PATH.exists():
        raise SystemExit(f"Service account JSON not found: {SERVICE_ACCOUNT_PATH}")
    creds = Credentials.from_service_account_file(str(SERVICE_ACCOUNT_PATH), scopes=SCOPES)
    return gspread.authorize(creds)


def normalize_source(raw: str) -> str | None:
    if not raw:
        return None
    match = SHORT_LINK_RE.search(raw.strip())
    if not match:
        return None
    source = match.group(1).strip().rstrip(").,;]")
    if not re.match(r"^https?://", source):
        source = "https://" + source.lstrip("/")
    return source


def parse_cutoff(raw: str) -> datetime | None:
    if not raw:
        return None
    for fmt in ("%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M"):
        try:
            return datetime.strptime(raw.strip(), fmt)
        except ValueError:
            continue
    return None


def extract_view_count(payload: dict[str, Any]) -> int | None:
    stats = payload.get("stats") or {}
    view_count = stats.get("playCount")
    if isinstance(view_count, int):
        return view_count
    if isinstance(view_count, str) and view_count.isdigit():
        return int(view_count)
    return None


def payment_for_views(view_count: int) -> int:
    if view_count >= 70000:
        return 1_000_000
    if view_count >= 20000:
        return 500_000
    if view_count >= 10000:
        return 300_000
    if view_count >= 5000:
        return 200_000
    if view_count >= 2000:
        return 100_000
    return 50_000


def mark_not_eligible(
    pending: list[dict[str, Any]],
    row_num: int,
    confidence: float = 10,
    double_check: bool = False,
    reason: str = "",
) -> None:
    pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["status"]), "values": [["Không hợp lệ"]]})
    pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["payment"]), "values": [[""]]})
    if reason:
        pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["comment"]), "values": [[reason]]})
    pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["confidence"]), "values": [[confidence]]})
    pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["double_check"]), "values": [["Cần check chéo" if double_check else ""]]})


def normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", value.lower()).strip()


def ocr_image(path: Path) -> dict[str, Any]:
    engine = get_ocr_engine()
    if engine is None:
        return {
            "path": str(path),
            "error": "OCR engine not available",
            "lines": [],
            "text": "",
        }

    try:
        result, inference_info = engine(str(path))
    except Exception as exc:
        return {
            "path": str(path),
            "error": str(exc),
            "lines": [],
            "text": "",
        }

    lines: list[dict[str, Any]] = []
    texts: list[str] = []
    if result:
        for item in result:
            if not item or len(item) < 2:
                continue
            box = item[0]
            text = str(item[1] or "").strip()
            confidence = item[2] if len(item) > 2 else None
            if not text:
                continue
            texts.append(text)
            lines.append({"box": box, "text": text, "confidence": confidence})

    return {
        "path": str(path),
        "error": None,
        "lines": lines,
        "text": "\n".join(texts),
        "raw_result_count": len(result or []),
        "inference_info": inference_info,
    }


async def capture_browser_screenshot(url: str, screenshot_path: Path) -> dict[str, Any]:
    try:
        from playwright.async_api import async_playwright
    except ImportError as exc:
        return {"path": str(screenshot_path), "error": f"Playwright not available: {exc}"}

    browser = None
    context = None
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                viewport={"width": 1280, "height": 900},
                user_agent=(
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/125.0.0.0 Safari/537.36"
                ),
            )
            page = await context.new_page()
            goto_error = None
            try:
                await page.goto(url, wait_until="domcontentloaded", timeout=90000)
            except Exception as exc:
                goto_error = str(exc)
            try:
                await page.wait_for_load_state("networkidle", timeout=15000)
            except Exception:
                pass
            await page.screenshot(path=str(screenshot_path), full_page=True)
            return {"path": str(screenshot_path), "error": goto_error}
    finally:
        if context is not None:
            try:
                await context.close()
            except Exception:
                pass
        if browser is not None:
            try:
                await browser.close()
            except Exception:
                pass


async def collect_media_evidence(session: Any, payload: dict[str, Any], row_dir: Path, final_url: str) -> dict[str, Any]:
    image_urls = payload.get("image_urls") or []
    media_dir = row_dir / "slides"
    ocr_dir = row_dir / "ocr"
    media_dir.mkdir(parents=True, exist_ok=True)
    ocr_dir.mkdir(parents=True, exist_ok=True)

    evidence: dict[str, Any] = {
        "downloaded_images": [],
        "ocr": {
            "images": [],
            "text": "",
            "engine": "rapidocr_onnxruntime",
        },
    }

    combined_texts: list[str] = []
    if image_urls:
        downloaded = probe.download_images(
            session,
            image_urls,
            media_dir,
            max_images=min(MAX_OCR_IMAGES, len(image_urls)),
        )
        evidence["downloaded_images"] = downloaded

        for image_path in downloaded:
            record = ocr_image(Path(image_path))
            evidence["ocr"]["images"].append(record)
            if record.get("text"):
                combined_texts.append(record["text"])

    if not combined_texts:
        screenshot_dir = row_dir / "browser"
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        screenshot_path = screenshot_dir / "page.png"
        browser_capture = await capture_browser_screenshot(final_url, screenshot_path)
        evidence["browser_capture"] = browser_capture
        if screenshot_path.exists():
            screenshot_record = ocr_image(screenshot_path)
            evidence["ocr"]["images"].append(
                {
                    **screenshot_record,
                    "source": "browser_screenshot",
                }
            )
            if screenshot_record.get("text"):
                combined_texts.append(screenshot_record["text"])

    evidence["ocr"]["text"] = "\n".join(combined_texts).strip()
    (ocr_dir / "ocr.json").write_text(
        json.dumps(evidence["ocr"], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (ocr_dir / "ocr.txt").write_text(evidence["ocr"]["text"], encoding="utf-8")
    return evidence


def review_payload(payload: dict[str, Any], ocr_text: str = "") -> dict[str, Any]:
    caption = (payload.get("caption") or "").lower()
    hashtags = {str(tag).lower() for tag in (payload.get("hashtags") or [])}
    author = ((payload.get("author") or {}).get("uniqueId") or "").lower()
    post_type = (payload.get("post_type") or "").lower()
    image_count = payload.get("image_count") or 0

    ocr_text = normalize_text(ocr_text)
    combined = " ".join([caption, " ".join(hashtags), author, ocr_text])
    required_hashtags = REQUIRED_HASHTAGS.issubset(hashtags) or all(tag in combined for tag in REQUIRED_HASHTAGS)
    topic_hint = any(hint in combined for hint in TOPIC_HINTS)
    visual_brand_hint = any(term in ocr_text for term in MAZII_VISUAL_TERMS)
    mazii_media_identity_hint = any(term in ocr_text for term in MAZII_MEDIA_IDENTITY_TERMS)
    app_screen_hint = any(term in ocr_text for term in MAZII_APP_SCREEN_TERMS)
    confirmed_mazii_app_hint = mazii_media_identity_hint and app_screen_hint
    visual_negative_hint = any(term in ocr_text for term in NEGATIVE_APP_TERMS)
    known_handle = author in KNOWN_VALID_HANDLES

    confidence = 0.0
    eligible = False
    force_not_eligible_status = False
    reason = ""

    if not required_hashtags:
        eligible = False
        confidence = 9.5 if visual_brand_hint or visual_negative_hint else 8.5
        reason = "Thiếu hashtag bắt buộc"
    elif visual_negative_hint:
        eligible = False
        force_not_eligible_status = True
        confidence = 6.5 if confirmed_mazii_app_hint else 9.0
        reason = "Có dấu hiệu app học khác"
    elif required_hashtags and app_screen_hint and not mazii_media_identity_hint:
        eligible = False
        force_not_eligible_status = True
        confidence = 8.5
        reason = "Chưa xác nhận màn hình Mazii"
    elif required_hashtags and visual_brand_hint and not confirmed_mazii_app_hint:
        eligible = False
        force_not_eligible_status = True
        confidence = 8.5
        reason = "Chỉ thấy brand/logo, thiếu màn hình Mazii"
    elif required_hashtags and confirmed_mazii_app_hint and (topic_hint or known_handle):
        eligible = True
        confidence = 9.7
    elif required_hashtags and confirmed_mazii_app_hint:
        eligible = True
        confidence = 9.0
    elif required_hashtags and (post_type in {"photo", "video"} or image_count >= 3):
        force_not_eligible_status = True
        confidence = 6.0
        reason = "Thiếu bằng chứng Mazii rõ ràng"
    elif required_hashtags:
        force_not_eligible_status = True
        confidence = 6.0
        reason = "Thiếu bằng chứng Mazii rõ ràng"
    elif known_handle or topic_hint:
        confidence = 5.5
        reason = "Chưa đủ bằng chứng hợp lệ"
    else:
        confidence = 4.0
        reason = "Không đủ dữ liệu đánh giá"

    if payload.get("browser_blocked_marker") or payload.get("embed_error"):
        confidence = min(confidence, 4.5)
        if not eligible:
            reason = "TikTok chặn/thiếu metadata"
    if ocr_text and not visual_brand_hint and not topic_hint and eligible:
        confidence = min(confidence, 7.0)

    result: dict[str, Any] = {
        "eligible": eligible,
        "confidence": round(confidence, 1),
        "double_check": confidence < 7.0,
        "reason": "" if eligible else reason,
    }

    if eligible:
        result["status"] = "Hợp lệ"
        result["payment"] = payment_for_views(int(extract_view_count(payload) or 0))
    elif force_not_eligible_status or confidence >= 7.0:
        result["status"] = "Không hợp lệ"
    else:
        result["status"] = None

    if not eligible and result.get("status") == "Không hợp lệ":
        result["payment"] = None
    return result


async def fetch_payload(source: str) -> tuple[str | None, str | None, dict[str, Any] | None, list[dict[str, Any]]]:
    session = probe.make_session()
    final_url = source
    if re.match(r"^https?://", source) or source.startswith("www.") or source.startswith("vt.tiktok.com"):
        final_url = probe.resolve_final_url(session, source)

    item_id = probe.extract_item_id(final_url) or probe.extract_item_id(source)
    if not item_id:
        return final_url, None, None, []

    payload: dict[str, Any] = {}
    attempts: list[dict[str, Any]] = []
    embed_error: str | None = None

    try:
        embed_html = probe.fetch_embed_page(session, item_id)
        payload = probe.parse_embed_payload(embed_html)
    except Exception as exc:
        embed_error = str(exc)

    if (not payload.get("stats") or payload.get("stats", {}).get("playCount") is None):
        browser_payload, attempts = await probe.fetch_browser_payload(item_id, final_url)
        if browser_payload:
            payload = probe.merge_payload(payload, browser_payload)

    if embed_error:
        payload["embed_error"] = embed_error
    return final_url, item_id, payload, attempts


def batch_write(ws: gspread.Worksheet, pending: list[dict[str, Any]]) -> None:
    if not pending:
        return
    ws.batch_update(pending, value_input_option="USER_ENTERED")


def worksheet_by_gid(ss: gspread.Spreadsheet, gid: int) -> gspread.Worksheet:
    for worksheet in ss.worksheets():
        if worksheet.id == gid:
            return worksheet
    raise SystemExit(f"Worksheet with gid={gid} not found")


def extract_link_from_cell(cell: dict[str, Any]) -> str:
    hyperlink = cell.get("hyperlink")
    if hyperlink:
        return str(hyperlink)

    for run in cell.get("textFormatRuns") or []:
        uri = (((run.get("format") or {}).get("link") or {}).get("uri"))
        if uri:
            return str(uri)

    uri = ((((cell.get("effectiveFormat") or {}).get("textFormat") or {}).get("link") or {}).get("uri"))
    if uri:
        return str(uri)
    return ""


def get_column_hyperlinks(
    ss: gspread.Spreadsheet,
    ws: gspread.Worksheet,
    col: int,
    start_row: int,
    end_row: int,
) -> dict[int, str]:
    col_letter = col_to_a1(col)
    cell_range = f"{quote_sheet_title(ws.title)}!{col_letter}{start_row}:{col_letter}{end_row}"
    endpoint = f"https://sheets.googleapis.com/v4/spreadsheets/{ss.id}"
    response = ss.client.request(
        "get",
        endpoint,
        params={
            "includeGridData": "true",
            "ranges": cell_range,
            "fields": (
                "sheets(data(rowData(values("
                "hyperlink,textFormatRuns(format(link(uri))),effectiveFormat(textFormat(link(uri)))"
                "))))"
            ),
        },
    )
    data = response.json()
    row_data = (((data.get("sheets") or [{}])[0].get("data") or [{}])[0].get("rowData") or [])
    links: dict[int, str] = {}
    for offset, row in enumerate(row_data):
        values = row.get("values") or []
        if not values:
            continue
        link = extract_link_from_cell(values[0])
        if link:
            links[start_row + offset] = link
    return links


async def run_view_only(ss: gspread.Spreadsheet, ws: gspread.Worksheet, args: argparse.Namespace) -> dict[str, int]:
    rows = ws.get_all_values()
    end_row = args.end_row or len(rows)
    link_col = col_to_index(args.link_col)
    view_col = col_to_index(args.view_col)
    hyperlinks = get_column_hyperlinks(ss, ws, link_col, args.start_row, end_row)
    pending: list[dict[str, Any]] = []
    summary = {
        "scanned": 0,
        "with_link": 0,
        "updated_view": 0,
        "skipped_with_view": 0,
        "failed": 0,
    }

    for idx, row_num in enumerate(range(args.start_row, end_row + 1), 1):
        if row_num > len(rows):
            break
        row = rows[row_num - 1]
        summary["scanned"] += 1
        raw_source = row[link_col - 1] if len(row) >= link_col else ""
        source = normalize_source(raw_source) or normalize_source(hyperlinks.get(row_num, ""))
        if not source:
            continue
        summary["with_link"] += 1

        existing_view = (row[view_col - 1] if len(row) >= view_col else "").strip()
        if existing_view and not args.recheck_existing_view:
            summary["skipped_with_view"] += 1
            continue

        print(f"[{idx}] row {row_num}: fetching view", flush=True)
        try:
            _final_url, _item_id, payload, _attempts = await asyncio.wait_for(
                fetch_payload(source),
                timeout=args.row_timeout,
            )
            view_count = extract_view_count(payload or {})
        except Exception as exc:
            print(f"  row {row_num} failed: {exc}", flush=True)
            summary["failed"] += 1
            continue

        if view_count is None:
            print(f"  row {row_num} failed: no view count in public metadata", flush=True)
            summary["failed"] += 1
            continue

        pending.append({"range": rowcol_to_a1(row_num, view_col), "values": [[view_count]]})
        summary["updated_view"] += 1
        if len(pending) >= 25:
            batch_write(ws, pending)
            print(f"  flushed {len(pending)} updates", flush=True)
            pending.clear()

    if pending:
        batch_write(ws, pending)
        print(f"  flushed {len(pending)} updates", flush=True)
        pending.clear()
    return summary


def print_sheet_inspection(ss: gspread.Spreadsheet, ws: gspread.Worksheet, args: argparse.Namespace) -> None:
    rows = ws.get_all_values()
    link_col = col_to_index(args.link_col)
    view_col = col_to_index(args.view_col)
    end_row = min(len(rows), 12)
    hyperlinks = get_column_hyperlinks(ss, ws, link_col, 1, end_row) if rows else {}
    print("Worksheets:", flush=True)
    for worksheet in ss.worksheets():
        marker = "*" if worksheet.id == ws.id else " "
        print(f"{marker} {worksheet.title} gid={worksheet.id}", flush=True)
    print(f"Selected: {ws.title} gid={ws.id}", flush=True)
    print(f"Rows: {len(rows)}", flush=True)
    for row_num in range(1, end_row + 1):
        row = rows[row_num - 1]
        link_val = row[link_col - 1] if len(row) >= link_col else ""
        view_val = row[view_col - 1] if len(row) >= view_col else ""
        hyperlink = hyperlinks.get(row_num, "")
        print(
            f"row {row_num}: {args.link_col}={link_val!r} link={hyperlink!r} {args.view_col}={view_val!r}",
            flush=True,
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a full review pass over the TikTok UGC sheet.")
    parser.add_argument("--spreadsheet-id", default=SPREADSHEET_ID, help="Spreadsheet ID to process")
    parser.add_argument("--gid", type=int, default=None, help="Worksheet gid to process")
    parser.add_argument("--sheet", default="Bản sao của VN_UGC", help="Worksheet title to process")
    parser.add_argument("--start-row", type=int, default=2, help="Start row (1-based)")
    parser.add_argument("--end-row", type=int, default=None, help="End row (1-based, inclusive)")
    parser.add_argument("--link-col", default="D", help="Column containing TikTok links")
    parser.add_argument("--view-col", default="J", help="Column to write TikTok view counts")
    parser.add_argument("--payment-col", default="L", help="Column to write payment amount")
    parser.add_argument("--status-col", default="M", help="Column to write video status")
    parser.add_argument("--comment-col", default="N", help="Column to write short invalid reason/comment")
    parser.add_argument("--confidence-col", default="P", help="Column to write confidence score")
    parser.add_argument("--double-check-col", default="Q", help="Column to write double-check flag")
    parser.add_argument("--view-only", action="store_true", help="Only fetch views from link-col and write view-col")
    parser.add_argument("--inspect", action="store_true", help="Print selected sheet and column samples without writing")
    parser.add_argument("--only-due", action="store_true", default=True, help="Process only rows whose cutoff has passed")
    parser.add_argument("--include-future", action="store_true", help="Process future rows as well")
    parser.add_argument("--recheck-existing-view", action="store_true", help="Re-evaluate rows even when column J already has a view count")
    parser.add_argument("--temp-root", default=str(TMP_ROOT), help="Root folder for OCR and media temp files")
    parser.add_argument("--keep-temp", action="store_true", help="Keep temp files after the run finishes")
    parser.add_argument("--row-timeout", type=int, default=240, help="Maximum seconds to spend on one row before marking it for double check")
    args = parser.parse_args()
    RESULT_COLS.update(
        {
            "payment": col_to_index(args.payment_col),
            "status": col_to_index(args.status_col),
            "comment": col_to_index(args.comment_col),
            "confidence": col_to_index(args.confidence_col),
            "double_check": col_to_index(args.double_check_col),
        }
    )

    client = make_client()
    ss = client.open_by_key(args.spreadsheet_id)
    ws = worksheet_by_gid(ss, args.gid) if args.gid is not None else ss.worksheet(args.sheet)
    if args.inspect:
        print_sheet_inspection(ss, ws, args)
        return 0

    if args.view_only:
        summary = asyncio.run(run_view_only(ss, ws, args))
        print("Summary:", flush=True)
        for key, value in summary.items():
            print(f"  {key}: {value}", flush=True)
        print(f"View: https://docs.google.com/spreadsheets/d/{args.spreadsheet_id}/edit#gid={ws.id}", flush=True)
        return 0

    rows = ws.get_all_values()
    now = datetime.now()
    temp_root = Path(args.temp_root)
    temp_root.mkdir(parents=True, exist_ok=True)
    run_dir = temp_root / now.strftime("run_%Y%m%d_%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    session = probe.make_session()
    end_row = args.end_row or len(rows)
    link_col = col_to_index(args.link_col)
    view_col = col_to_index(args.view_col)

    pending: list[dict[str, Any]] = []
    seen_item_rows: dict[str, int] = {}
    summary = {
        "scanned": 0,
        "due": 0,
        "updated_view": 0,
        "updated_status": 0,
        "invalid": 0,
        "duplicates": 0,
        "double_check": 0,
        "skipped_with_view": 0,
        "future": 0,
    }

    async def process_row(row_num: int, row: list[str]) -> None:
        nonlocal pending
        summary["scanned"] += 1

        def cell(idx: int) -> str:
            return row[idx - 1] if len(row) >= idx else ""

        cutoff_raw = cell(9)
        cutoff = parse_cutoff(cutoff_raw)
        if cutoff and cutoff > now and not args.include_future:
            summary["future"] += 1
            return

        if cutoff:
            summary["due"] += 1

        existing_view = cell(view_col).strip()
        if existing_view and not args.recheck_existing_view:
            summary["skipped_with_view"] += 1
            return

        raw_source = cell(link_col)
        source = normalize_source(raw_source)
        if not source:
            if raw_source.strip():
                mark_not_eligible(pending, row_num, 10, reason="Không đọc được link TikTok")
                summary["invalid"] += 1
                summary["updated_status"] += 1
            return

        if not re.search(r"tiktok\.com", source, re.I):
            mark_not_eligible(pending, row_num, 10, reason="Link không phải TikTok")
            summary["invalid"] += 1
            summary["updated_status"] += 1
            return

        try:
            final_url, item_id, payload, attempts = await fetch_payload(source)
        except Exception as exc:
            print(f"[{row_num}] probe error: {exc}")
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["confidence"]), "values": [[4]]})
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["double_check"]), "values": [["Cần check chéo"]]})
            summary["double_check"] += 1
            return

        if item_id is None:
            mark_not_eligible(pending, row_num, 10, reason="Không lấy được ID bài TikTok")
            summary["invalid"] += 1
            summary["updated_status"] += 1
            return

        if payload is None:
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["confidence"]), "values": [[4]]})
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["double_check"]), "values": [["Cần check chéo"]]})
            summary["double_check"] += 1
            return

        view_count = extract_view_count(payload)
        if view_count is None and existing_view:
            try:
                view_count = int(re.sub(r"[^\d]", "", existing_view))
            except ValueError:
                view_count = None
        if view_count is not None:
            pending.append({"range": rowcol_to_a1(row_num, view_col), "values": [[view_count]]})
            summary["updated_view"] += 1

        canonical_id = str((payload or {}).get("canonical_id") or (payload or {}).get("item_id") or item_id)
        if canonical_id in seen_item_rows:
            first_row = seen_item_rows[canonical_id]
            print(f"  duplicate item_id {canonical_id}; first seen at row {first_row}", flush=True)
            mark_not_eligible(pending, row_num, 10, reason=f"Trùng lặp với hàng {first_row}")
            summary["duplicates"] += 1
            summary["invalid"] += 1
            summary["updated_status"] += 1
            return
        seen_item_rows[canonical_id] = row_num

        if view_count is None:
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["confidence"]), "values": [[4]]})
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["double_check"]), "values": [["Cần check chéo"]]})
            summary["double_check"] += 1
            return

        if view_count < 500:
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["status"]), "values": [["Không hợp lệ"]]})
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["payment"]), "values": [[""]]})
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["comment"]), "values": [["View dưới 500"]]})
            return

        row_dir = run_dir / f"row_{row_num:04d}"
        row_dir.mkdir(parents=True, exist_ok=True)
        evidence = await collect_media_evidence(session, payload, row_dir, final_url)
        ocr_text = ((evidence.get("ocr") or {}).get("text") or "").strip()
        review = review_payload(payload, ocr_text=ocr_text)
        manifest = {
            "row": row_num,
            "source": source,
            "final_url": final_url,
            "item_id": item_id,
            "view_count": view_count,
            "payload_summary": {
                "post_type": payload.get("post_type"),
                "image_count": payload.get("image_count"),
                "caption": payload.get("caption"),
                "hashtags": payload.get("hashtags"),
                "author": payload.get("author"),
            },
            "ocr_text": ocr_text,
            "review": review,
        }
        (row_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        (row_dir / "manifest.txt").write_text(
            "\n".join(
                [
                    f"row={row_num}",
                    f"source={source}",
                    f"final_url={final_url}",
                    f"item_id={item_id}",
                    f"view_count={view_count}",
                    f"eligible={review['eligible']}",
                    f"confidence={review['confidence']}",
                    f"double_check={review['double_check']}",
                    f"status={review.get('status')}",
                ]
            ),
            encoding="utf-8",
        )
        if review["eligible"]:
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["status"]), "values": [[review["status"]]]})
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["payment"]), "values": [[review["payment"]]]})
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["comment"]), "values": [[""]]})
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["confidence"]), "values": [[review["confidence"]]]})
            summary["updated_status"] += 1
        elif review["status"] == "Không hợp lệ":
            mark_not_eligible(
                pending,
                row_num,
                review["confidence"],
                review["double_check"],
                review.get("reason", ""),
            )
            summary["invalid"] += 1
            if review["double_check"]:
                summary["double_check"] += 1
            summary["updated_status"] += 1
        else:
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["confidence"]), "values": [[review["confidence"]]]})
            pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["double_check"]), "values": [["Cần check chéo"]]})
            summary["double_check"] += 1

    async def runner() -> None:
        chunk_size = 25
        rows_to_process = []
        for row_num in range(args.start_row, end_row + 1):
            if row_num > len(rows):
                break
            rows_to_process.append((row_num, rows[row_num - 1]))

        for idx, (row_num, row) in enumerate(rows_to_process, 1):
            print(f"[{idx}/{len(rows_to_process)}] row {row_num}", flush=True)
            try:
                try:
                    await asyncio.wait_for(process_row(row_num, row), timeout=args.row_timeout)
                except asyncio.TimeoutError:
                    print(f"  row {row_num} timed out after {args.row_timeout}s", flush=True)
                    pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["confidence"]), "values": [[4]]})
                    pending.append({"range": rowcol_to_a1(row_num, RESULT_COLS["double_check"]), "values": [["Cần check chéo"]]})
                    summary["double_check"] += 1
            finally:
                if not args.keep_temp:
                    shutil.rmtree(run_dir / f"row_{row_num:04d}", ignore_errors=True)
            if len(pending) >= chunk_size:
                batch_write(ws, pending)
                print(f"  flushed {len(pending)} updates", flush=True)
                pending.clear()

        if pending:
            batch_write(ws, pending)
            print(f"  flushed {len(pending)} updates", flush=True)
            pending.clear()

    asyncio.run(runner())
    if not args.keep_temp:
        shutil.rmtree(run_dir, ignore_errors=True)
    print("Summary:", flush=True)
    for key, value in summary.items():
        print(f"  {key}: {value}", flush=True)
    print(f"Temp: {run_dir}", flush=True)
    print(f"View: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={ws.id}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
