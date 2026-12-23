#!/usr/bin/env python3
"""Report Markdown lint guard for Reports/ and knowledge-base/.

Chế độ chạy:
- Hook mode: đọc 1 JSON event từ stdin. PreToolUse có thể chặn bằng exit 2
  khi config `mode` là `enforce`; PostToolUse trả feedback non-blocking qua
  `hookSpecificOutput.additionalContext`.
- CLI mode: `python scripts/report_lint.py <file> [...]` hoặc `--all`.

Điểm mù chấp nhận:
1. File ghi qua Bash/PowerShell/Codex-sandbox/NotebookEdit không đi qua hook;
   lưới bù là CLI `python scripts/report_lint.py --all`.
2. Output ghi Google Sheets/Docs qua MCP nằm ngoài phạm vi lint file Markdown.
3. W17 (khối Chốt/TL;DR) chỉ soi file MỚI qua Write: `--all` không đếm nó (file cũ không bị ép dọn
   nợ), nên file tạo bằng Bash/Codex không có lưới bù cho check này.

DEFER có chủ đích, không "tiện tay" thêm vào guard này:
- Recompute derived metric ±2%: corpus có 2 convention số ngược nhau, cần
  number normalizer/schema riêng.
- Verb-list Next Steps: có counter-example hợp lệ, để reviewer/the-evil xử lý.
- Value-check "Phân tích bởi": corpus có nhiều biến thể hợp lệ.
- 4-section structure: chưa suy ra tin cậy từ file hiện hữu.
"""
import argparse
import glob
import json
import os
import pathlib
from pathlib import Path
import re
import sys
import unicodedata
from datetime import date as dt_date


if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


FAIL_CHECKS = {"F1", "F2"}
CHECK_TITLES = {
    "F1": "Header 3 trường lõi",
    "F2": "Tên file mới",
    "W1": "Thiếu trường Nguồn",
    "W2": "Yêu cầu bởi lệch format",
    "W3": "Từ cấm",
    "W4": "PoP/YoY",
    "W5": "Thiếu Scope",
    "W6": "Me/Re thiếu khung 3 chiều",
    "W7": "Tiếng Việt không dấu",
    "W8": "Enum tên file",
    "W9": "KB format",
    "W10": "Flag marker",
    "W11": "KB Type ngoài enum",
    "W12": "KB Confidence ngoài enum",
    "W13": "Đẩy việc kiểm cho người đọc",
    "W14": "Nhãn hành động suy từ chỉ số",
    "W15": "Thiếu trường Sản phẩm",
    "W16": "Tên chỉ số bị dịch",
    "W17": "Chốt (TL;DR) đầu báo cáo mới",
    "W18": "Phủ định dữ liệu không kèm địa chỉ",
    "W19": "Khẳng định nhân quả/tuyệt đối thiếu bằng chứng",
    "W20": "🟢 Verified thiếu bằng chứng",
    "W21": "Thứ không khớp ngày",
    "W22": "Install tách/nhắc riêng số SKAN",
    "W23": "Báo cáo tháng UA thiếu mục của khuôn khoá cứng",
    "W24": "Thay đổi viết bằng \"điểm\" thay vì % tương đối",
}


def get_repo_root():
    env_root = os.environ.get("CLAUDE_PROJECT_DIR")
    if env_root:
        return Path(env_root).resolve()
    return Path(__file__).resolve().parent.parent


def load_config(root):
    config_path = root / "config" / "report_lint.json"
    with config_path.open("r", encoding="utf-8-sig", errors="replace") as fh:
        return json.load(fh)


def read_text(path):
    with Path(path).open("r", encoding="utf-8-sig", errors="replace") as fh:
        return fh.read()


def strip_bom(text):
    if isinstance(text, str) and text.startswith("\ufeff"):
        return text[1:]
    return text


def fold_text(text):
    text = str(text).replace("Đ", "D").replace("đ", "d")
    decomposed = unicodedata.normalize("NFD", text)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch)).casefold()


def compact_ws(text):
    return re.sub(r"\s+", " ", str(text)).strip()


def clean_inline(text):
    text = str(text).replace("\ufeff", "")
    text = text.replace("**", "").replace("__", "").replace("`", "")
    return text.strip()


def strip_line_prefix(text):
    value = str(text).strip()
    changed = True
    while changed:
        changed = False
        if value.startswith(">"):
            value = value[1:].strip()
            changed = True
        m = re.match(r"^[-*+]\s+", value)
        if m:
            value = value[m.end():].strip()
            changed = True
    return value


def clean_label(text):
    value = clean_inline(strip_line_prefix(text))
    value = value.strip().strip(":：").strip()
    return value


def table_cells(line):
    line = clean_inline(strip_line_prefix(line))
    if "|" not in line:
        return []
    parts = [cell.strip() for cell in line.strip().strip("|").split("|")]
    return parts if len(parts) >= 2 else []


def is_table_separator(line):
    cells = table_cells(line)
    if len(cells) < 2:
        return False
    return all(re.match(r"^\s*:?-{3,}:?\s*$", cell or "") for cell in cells)


def simple_glob_match(pattern, name):
    regex = ""
    for ch in pattern:
        if ch == "*":
            regex += ".*"
        elif ch == "?":
            regex += "."
        else:
            regex += re.escape(ch)
    return re.match("^" + regex + "$", name) is not None


def resolve_file_path(file_path, root):
    path = Path(str(file_path))
    if not path.is_absolute():
        path = root / path
    return path.resolve(strict=False)


def relative_path(path, root):
    try:
        return Path(path).resolve(strict=False).relative_to(root.resolve(strict=False))
    except ValueError:
        return None


def rel_posix(rel):
    return rel.as_posix() if rel is not None else ""


PRODUCT_ROOT_DIR = "products"
PORTFOLIO_ROOT_DIR = "portfolio"


def strip_scope_prefix(rel):
    """Bỏ tiền tố phạm vi để lấy phần đường dẫn TƯƠNG ĐỐI với gốc sản phẩm.

    Vì sao (kế hoạch đa sản phẩm, G0-4a): `Reports/` và `knowledge-base/` dời vào
    `products/<MÃ>/`. Nếu hàm phân vùng vẫn khoá vào `rel.parts[0]` thì sau khi dời,
    hook Write|Edit sẽ BỎ QUA mọi report và mọi entry KB — không lỗi, không cảnh báo,
    và bảng tổng kết trông như "sạch" chỉ vì không còn file nào được quét.

    `products/MA/Reports/...` → `Reports/...` · `Portfolio/Reports/...` → `Reports/...`
    """
    if rel is None or len(rel.parts) < 1:
        return rel
    first = rel.parts[0].casefold()
    if first == PRODUCT_ROOT_DIR and len(rel.parts) >= 3:
        return Path(*rel.parts[2:])
    if first == PORTFOLIO_ROOT_DIR and len(rel.parts) >= 2:
        return Path(*rel.parts[1:])
    return rel


def path_area(rel):
    rel = strip_scope_prefix(rel)
    if rel is None or len(rel.parts) < 1:
        return None
    first = rel.parts[0].casefold()
    if first == "reports":
        return "reports"
    if first == "knowledge-base":
        return "knowledge-base"
    return None


def is_in_scope(abs_path, rel):
    if rel is None:
        return False
    if Path(abs_path).suffix.casefold() != ".md":
        return False
    return path_area(rel) in {"reports", "knowledge-base"}


def is_excluded(rel, config):
    if rel is None:
        return False
    excludes = config.get("excludes", {})
    base = rel.name
    base_lower = base.casefold()
    for pattern in excludes.get("basename_globs", []):
        if simple_glob_match(str(pattern).casefold(), base_lower):
            return True
    for token in excludes.get("basename_tokens", []):
        if str(token).casefold() in base_lower:
            return True
    posix_lower = rel_posix(rel).casefold()
    for needle in excludes.get("path_contains", []):
        if str(needle).replace("\\", "/").casefold() in posix_lower:
            return True
    return False


def first_excerpt(content):
    for line in strip_bom(content).splitlines():
        if line.strip():
            return line.rstrip()
    return ""


def make_finding(severity, check, description, line, excerpt):
    return {
        "severity": severity,
        "check": check,
        "title": CHECK_TITLES.get(check, check),
        "description": description,
        "line": int(line or 1),
        "excerpt": str(excerpt or "").rstrip(),
    }


def header_zone_lines(content, config):
    lines = strip_bom(content).splitlines()
    first_h2 = None
    for index, line in enumerate(lines):
        if re.match(r"^\s*##\s+", line):
            first_h2 = index
            break
    min_lines = int(config.get("header_zone_min_lines", 40))
    if first_h2 is None:
        limit = min_lines
    else:
        limit = max(first_h2, min_lines)
    return lines[: min(len(lines), limit)]


def label_match_value_from_line(line, labels):
    original = clean_inline(strip_line_prefix(line))
    labels_sorted = sorted(labels, key=lambda item: len(fold_text(item)), reverse=True)
    for label in labels_sorted:
        label_clean = clean_label(label)
        prefix_len = len(label_clean)
        if fold_text(original[:prefix_len]) != fold_text(label_clean):
            continue
        rest = original[prefix_len:].lstrip()
        if rest.startswith(":") or rest.startswith("："):
            return rest[1:].strip()
    return None


def find_field(content, config, field_key):
    labels = config.get("fields", {}).get(field_key, [])
    if not labels:
        return None
    for index, line in enumerate(header_zone_lines(content, config), start=1):
        cells = table_cells(line)
        if cells:
            for cell_index, cell in enumerate(cells):
                cell_label = clean_label(cell)
                for label in labels:
                    if fold_text(cell_label) == fold_text(clean_label(label)):
                        value = ""
                        if cell_index + 1 < len(cells):
                            value = clean_inline(cells[cell_index + 1])
                        return {"line": index, "value": value, "excerpt": line.rstrip()}
                value = label_match_value_from_line(cell, labels)
                if value is not None:
                    return {"line": index, "value": value, "excerpt": line.rstrip()}
        value = label_match_value_from_line(line, labels)
        if value is not None:
            return {"line": index, "value": value, "excerpt": line.rstrip()}
    return None


def team_roster_allowed_values(root):
    values = set()
    path = root / "config" / "team-roster.md"
    if not path.exists():
        return values
    try:
        content = read_text(path)
    except Exception:
        return values
    header = None
    for line in content.splitlines():
        cells = table_cells(line)
        if not cells:
            continue
        if all(re.match(r"^\s*:?-{3,}:?\s*$", cell or "") for cell in cells):
            continue
        if header is None and any(fold_text(cell) == "handle" for cell in cells):
            header = [fold_text(clean_label(cell)) for cell in cells]
            continue
        if header is None or len(cells) < len(header):
            continue
        row = {}
        for idx, name in enumerate(header):
            row[name] = clean_inline(cells[idx])
        for key in ("handle", "vi tri"):
            if row.get(key):
                values.add(fold_text(row[key]))
    return values


def requester_value_ok(value, root, config):
    value = compact_ws(value)
    if not value:
        return False
    if re.match(r"^.+\s[-–—]\s.+$", value):
        return True
    if re.match(r"^[^()]+\([^()]+\)\s*$", value):
        return True
    allowed = {fold_text(item) for item in config.get("requester_allowlist", [])}
    allowed.update(team_roster_allowed_values(root))
    return fold_text(value) in allowed


INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


def forbidden_patterns(config):
    patterns = []
    for word in config.get("forbidden_words", []):
        regex = r"(?<!\w)" + re.escape(str(word)) + r"(?!\w)"
        patterns.append((str(word), re.compile(regex, re.IGNORECASE)))
    return patterns


def heading_triggers_exclusion(title, config):
    folded_title = fold_text(title)
    for needle in config.get("forbidden_section_heading_contains", []):
        if fold_text(needle) in folded_title:
            return True
    return False


def load_terminology():
    """Từ vựng chuẩn — config/terminology.json. Thiếu file thì bỏ qua check, không chặn ai."""
    try:
        raw = (get_repo_root() / "config" / "terminology.json").read_text(encoding="utf-8-sig")
        data = json.loads(raw)
    except Exception:
        return {}
    if not isinstance(data, dict):
        return {}
    table = ((data.get("banned_translations") or {}).get("map") or {})
    return {str(k): str(v) for k, v in table.items() if k and v}


def check_canonical_terms(content):
    """W16 — tên chỉ số bị dịch sang tiếng Việt.

    Tên chỉ số là DANH TỪ RIÊNG: nguồn dữ liệu gọi là gì thì báo cáo gọi đúng thế. Dịch ra
    ("phần mua" cho User Ads) làm người đọc không đối chiếu được với BI, và mỗi người dịch
    một kiểu nên cùng một chỉ số có nhiều tên. Luật cũ chỉ ghi 'viết tiếng Việt có dấu' mà
    không chừa chỗ cho thuật ngữ, nên cả repo trôi theo hướng dịch hết.

    Mức WARN, CHƯA chặn: bộ dựng báo cáo tuần/danh mục còn in các nhãn này ra file, bật chặn
    ngay bây giờ là chặn chính đường ống đang chạy. Siết lên chặn sau khi dọn xong bộ dựng.
    """
    table = load_terminology()
    if not table:
        return []
    findings = []
    in_code = False
    for index, line in enumerate(strip_bom(content).splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        low = line.lower()
        for bad, good in table.items():
            if bad.lower() in low:
                findings.append(
                    make_finding(
                        "WARN",
                        "W16",
                        'Tên chỉ số bị dịch: "{}" → dùng đúng tên nguồn "{}"'.format(bad, good),
                        index,
                        line,
                    )
                )
    return findings


def check_forbidden_words(content, config):
    findings = []
    patterns = forbidden_patterns(config)
    if not patterns:
        return findings
    in_code = False
    skip_level = None
    for index, line in enumerate(strip_bom(content).splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        heading = re.match(r"^\s*(#{1,6})\s+(.+?)\s*$", line)
        if heading:
            level = len(heading.group(1))
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if heading_triggers_exclusion(heading.group(2), config):
                skip_level = level
                continue
        if skip_level is not None:
            continue
        if line.lstrip().startswith(">"):
            continue
        # Chuỗi trong dấu nháy ngược là TRÍCH NGUYÊN VĂN của nguồn — tên creative, tên
        # campaign, tên chỉ số nền tảng trả về — không phải lời nhận xét của người viết.
        # Cổng này gác NGÔN NGỮ THIÊN LỆCH, mà "Healthy hobby" là tên một creative thật:
        # bắt nó buộc người viết đổi tên nguồn, đúng cái mà luật "giữ nguyên văn tên của
        # nguồn" cấm. Từ thiên lệch thật ("nghiêm trọng", "giảm mạnh") không ai gõ trong
        # nháy ngược, nên miễn trừ này không mở đường lách.
        scan = INLINE_CODE_RE.sub(" ", line)
        for word, pattern in patterns:
            if pattern.search(scan):
                findings.append(
                    make_finding(
                        "WARN",
                        "W3",
                        'Từ cấm "{}" xuất hiện ngoài vùng miễn trừ'.format(word),
                        index,
                        line,
                    )
                )
    return findings


def check_install_total_only(content, config, rel=""):
    """W22 — Install chỉ lấy SỐ TỔNG, không tách/nhắc số SKAN (HuongLNQ yêu cầu 02/11/2026).

    Chỉ áp cho báo cáo thuộc UA (đường dẫn có `/Reports/UA/` hoặc `/ua/`). Bỏ qua khối code và trích
    dẫn `>`. Cụm khai ở config `install_total_only.patterns`. Chỉ WARN."""
    cfg = config.get("install_total_only") or {}
    pats = cfg.get("patterns") or []
    norm = str(rel or "").replace("\\", "/")
    if not pats or ("/Reports/UA/" not in "/" + norm and "Reports/UA/" not in norm):
        return []
    rx = re.compile("|".join("(?:" + x + ")" for x in pats), re.IGNORECASE)
    findings = []
    in_code = False
    for index, line in enumerate(strip_bom(content).splitlines(), start=1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith(">"):
            continue
        if rx.search(line):
            findings.append(make_finding(
                "WARN", "W22",
                "Install phải là số tổng của network; không tách, không cộng, không giải thích bằng số SKAN "
                "(.claude/rules/ua-paid-report-structure.md)",
                index, line))
    return findings


def check_ua_monthly_format(content, config, rel=""):
    """W23/W24 — báo cáo THÁNG UA theo khuôn khoá cứng (HuongLNQ 02–03/11/2026).

    Chỉ áp cho file `monthly-report` trong Reports/UA. W23: thiếu mục H2 bắt buộc (config `ua_monthly_format.required_h2`,
    mỗi phần tử là regex). W24: số đứng liền chữ "điểm" (vd "+6,9 điểm") — thay đổi của tỷ lệ phải viết bằng % tương đối.
    Bỏ qua khối code và trích dẫn `>`. Chỉ WARN."""
    cfg = config.get("ua_monthly_format") or {}
    norm = str(rel or "").replace("\\", "/")
    if not cfg or "Reports/UA/" not in norm or "monthly-report" not in norm.rsplit("/", 1)[-1]:
        return []
    findings = []
    lines = strip_bom(content).splitlines()
    h2 = [ln.strip() for ln in lines if ln.startswith("## ")]
    for pat in cfg.get("required_h2") or []:
        if not any(re.search(pat, h) for h in h2):
            findings.append(make_finding("WARN", "W23", "Thiếu mục bắt buộc của khuôn tháng UA: /" + pat + "/ (.claude/skills/_shared/ua-monthly-report/FORMAT.md)", 1, ""))
    rx = re.compile(cfg.get("points_regex") or r"\d\s*điểm", re.IGNORECASE)
    in_code = False
    for index, line in enumerate(lines, start=1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith(">"):
            continue
        if rx.search(line):
            findings.append(make_finding("WARN", "W24", "Viết thay đổi bằng % tương đối, không dùng \"điểm\" (FORMAT.md §4)", index, line))
    return findings


def period_token_regex(config):
    tokens = config.get("period_tokens", [])
    return re.compile("|".join("(?:" + token + ")" for token in tokens)) if tokens else None


def markdown_table_headers(content):
    lines = strip_bom(content).splitlines()
    headers = []
    for index in range(1, len(lines)):
        if is_table_separator(lines[index]) and "|" in lines[index - 1]:
            headers.append((index, lines[index - 1]))
    return headers


def has_comparison_table(content, config):
    token_re = period_token_regex(config)
    if token_re is None:
        return None
    for line_number, header in markdown_table_headers(content):
        found = []
        for match in token_re.finditer(header):
            found.append(match.group(0))
        if len(set(found)) >= 2:
            return (line_number, header)
    return None


def has_compare_escape_hatch(content):
    for line in strip_bom(content).splitlines():
        if fold_text(line).strip().startswith("so sanh voi:"):
            return True
    return False


def path_has_comparison_dept(rel, config):
    depts = {fold_text(item) for item in config.get("comparison_depts", [])}
    for part in rel.parts if rel is not None else []:
        if fold_text(part) in depts:
            return True
    return False


def check_pop_yoy(content, rel, config):
    findings = []
    if not path_has_comparison_dept(rel, config):
        return findings
    if has_compare_escape_hatch(content):
        return findings
    table = has_comparison_table(content, config)
    if table is None:
        return findings
    line_number, header = table
    has_pop = re.search(r"\bPoP\b", content) is not None or "liền kỳ" in content.casefold()
    has_yoy = re.search(r"\bYoY\b", content) is not None
    if not has_pop:
        findings.append(
            make_finding(
                "WARN",
                "W4",
                "Bảng so sánh kỳ thiếu PoP hoặc mô tả liền kỳ",
                line_number,
                header,
            )
        )
    if not has_yoy:
        findings.append(
            make_finding(
                "WARN",
                "W4",
                "Bảng so sánh kỳ thiếu YoY",
                line_number,
                header,
            )
        )
    return findings


def check_mere_framework(content):
    findings = []
    text = strip_bom(content)
    for line_number, header in markdown_table_headers(text):
        if "Me/Re" not in header:
            continue
        missing = []
        if "Net Profit" not in text:
            missing.append("Net Profit")
        if "LTV" not in text:
            missing.append("LTV")
        if missing:
            findings.append(
                make_finding(
                    "WARN",
                    "W6",
                    "Bảng có Me/Re nhưng thiếu {}".format(", ".join(missing)),
                    line_number,
                    header,
                )
            )
    return findings


def check_vietnamese_ascii(content, config):
    patterns = []
    for token in config.get("vietnamese_ascii_tokens", []):
        patterns.append((token, re.compile(r"(?<!\w)" + re.escape(str(token)) + r"(?!\w)", re.IGNORECASE)))
    threshold = int(config.get("vietnamese_ascii_threshold", 3))
    if not patterns:
        return []
    in_code = False
    hits = []
    for index, line in enumerate(strip_bom(content).splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for token, pattern in patterns:
            for _match in pattern.finditer(line):
                hits.append((token, index, line))
    if len(hits) < threshold:
        return []
    first = hits[0]
    return [
        make_finding(
            "WARN",
            "W7",
            "Có {} token tiếng Việt không dấu (ngưỡng {})".format(len(hits), threshold),
            first[1],
            first[2],
        )
    ]


def filename_structure_regex(config):
    return re.compile(config.get("filename", {}).get("structure_regex", r"$^"))


def check_filename_structure(rel, config):
    basename = rel.name
    if filename_structure_regex(config).match(basename):
        return None
    return make_finding(
        "FAIL",
        "F2",
        "File mới dưới Reports/ chưa đúng cấu trúc tên: {}".format(basename),
        1,
        basename,
    )


def _registry_market_codes():
    """Mã thị trường lấy từ sổ khai (config/markets.json) — KHÔNG gõ lại danh sách ở đây.

    Vì sao: mở một thị trường mới là thêm một dòng trong sổ khai; nếu cổng này giữ danh sách
    riêng thì báo cáo của thị trường mới bị cảnh báo "ngoài enum" dù tên file hoàn toàn đúng,
    và người ta sẽ học cách bỏ qua cảnh báo của cổng.
    """
    try:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        import registry  # noqa: PLC0415

        # include_inactive: thị trường đang KHẢO SÁT (chưa bật) vẫn có báo cáo nghiên cứu —
        # cổng đặt tên file không được coi tên đúng của chúng là sai.
        return {
            str(c).casefold()
            for c in registry.market_codes(include_buckets=True, include_inactive=True)
        }
    except Exception:  # noqa: BLE001 — cổng không được chết vì sổ khai lỗi; lùi về enum trong config
        return set()


def country_allowed(country, filename_config):
    countries = {str(item).casefold() for item in filename_config.get("country", [])}
    countries |= _registry_market_codes()
    value = country.casefold()
    if value in countries:
        return True
    if filename_config.get("allow_country_pairs") and "-" in value:
        parts = [part for part in value.split("-") if part]
        return len(parts) >= 2 and all(part in countries for part in parts)
    return False


def check_filename_enum(rel, config):
    filename_config = config.get("filename", {})
    basename = rel.name
    if not filename_structure_regex(config).match(basename):
        return []
    stem = basename[:-3]
    parts = stem.split("_")
    if len(parts) < 4:
        return []
    country, dept, platform = parts[0].casefold(), parts[1].casefold(), parts[2].casefold()
    bad = []
    if not country_allowed(country, filename_config):
        bad.append("country={}".format(parts[0]))
    if dept not in {str(item).casefold() for item in filename_config.get("dept", [])}:
        bad.append("dept={}".format(parts[1]))
    if platform not in {str(item).casefold() for item in filename_config.get("platform", [])}:
        bad.append("platform={}".format(parts[2]))
    if not bad:
        return []
    return [
        make_finding(
            "WARN",
            "W8",
            "Tên file có field ngoài enum: {}".format(", ".join(bad)),
            1,
            basename,
        )
    ]


def check_kb_format(content):
    lines = strip_bom(content).splitlines()
    start = 0
    while start < len(lines) and not lines[start].strip():
        start += 1
    ok_h1 = start < len(lines) and re.match(r"^#\s+\S", lines[start]) is not None
    block = []
    separator_found = False
    for line in lines[start + 1 : start + 12]:
        if line.strip() == "---":
            separator_found = True
            break
        if line.lstrip().startswith(">"):
            block.append(line)
    block_text = "\n".join(block)
    ok_block = "**Cập nhật:**" in block_text and "**Nguồn:**" in block_text
    if ok_h1 and ok_block and separator_found:
        return []
    return [
        make_finding(
            "WARN",
            "W9",
            "knowledge-base thiếu cấu trúc H1 -> blockquote có Cập nhật/Nguồn -> ---",
            1,
            first_excerpt(content),
        )
    ]


def check_kb_type_confidence(content, config):
    """Validate KB entry Type/Confidence enum (chỉ khi entry có khai 2 field này).

    Template chuẩn (.claude/skills/em-thu-ky/SKILL.md):
      > Type: [Observation/Hypothesis/Decision/Recommendation] | Confidence: [✅/🟡/⚠️] | Source: ...
    Guard chỉ soi dòng CÓ khai 'Type:' / 'Confidence:' — KHÔNG ép mọi entry phải có (nhiều
    file KB cũ theo format H1+blockquote, không dùng entry-level Type/Confidence). Chỉ flag khi
    ĐÃ khai nhưng giá trị ngoài enum.
    """
    schema = config.get("kb_entry_schema") or {}
    type_enum = schema.get("type_enum") or []
    conf_enum = schema.get("confidence_enum") or []
    if not type_enum and not conf_enum:
        return []
    type_words = {str(v).casefold() for v in type_enum}
    # Confidence enum = emoji + chữ (vd "✅ Verified"). Đạt nếu value chứa emoji ĐÚNG
    # hoặc chữ ĐÚNG (bỏ qua chú thích trong ngoặc như "✅ Verified (JF survey)").
    conf_emoji = {str(v).split()[0] for v in conf_enum if str(v).split() and not str(v).split()[0].isascii()}
    conf_words = {str(v).split()[-1].casefold() for v in conf_enum if str(v).split()}

    def _clean(s):
        # bỏ markdown bold/italic + ngoặc vuông placeholder, gọn khoảng trắng
        return re.sub(r"[*_`\[\]]", "", s).strip()

    findings = []
    for index, line in enumerate(strip_bom(content).splitlines(), start=1):
        low = line.casefold()
        # Chỉ coi là dòng KB-entry-tag khi có CẢ 'Type:' LẪN 'Confidence:' (chữ ký template
        # "Type: X | Confidence: Y | Source: Z"). Tránh false-positive với dòng dùng riêng
        # 'Confidence:' theo nghĩa khác (vd "Confidence: 65.9% High" = độ tin phân loại).
        if "type:" not in low or "confidence:" not in low:
            continue
        mt = re.search(r"Type:\s*\**\s*([^|]+)", line)
        if mt and type_words:
            val = _clean(mt.group(1))
            first = val.split()[0].casefold() if val.split() else ""
            # bỏ placeholder template dạng "Observation/Hypothesis/..."
            if first and "/" not in val and first not in type_words:
                findings.append(
                    make_finding("WARN", "W11",
                                 "KB entry Type ngoài enum: '{}' (cho phép: {})".format(
                                     val, ", ".join(type_enum)),
                                 index, line))
        mc = re.search(r"Confidence:\s*\**\s*([^|]+)", line)
        if mc and conf_enum:
            val = _clean(mc.group(1))
            has_emoji = any(e in val for e in conf_emoji)
            has_word = any(re.search(r"\b" + re.escape(w) + r"\b", val.casefold()) for w in conf_words)
            is_placeholder = "/" in val  # template "✅/🟡/⚠️"
            if val and not is_placeholder and not (has_emoji or has_word):
                findings.append(
                    make_finding("WARN", "W12",
                                 "KB entry Confidence ngoài enum: '{}' (cho phép: {})".format(
                                     val, ", ".join(conf_enum)),
                                 index, line))
    return findings


def strip_quoted(line):
    """Bỏ phần nằm trong nháy/backtick — cụm từ được TRÍCH DẪN không phải phát biểu."""
    out = re.sub(r"`[^`]*`", " ", str(line))
    out = re.sub(r"[\"“”‘’«»][^\"“”‘’«»]*[\"“”‘’«»]", " ", out)
    return out


def check_outsourced_verification(content, config):
    """W13 — câu đẩy việc kiểm định sang người đọc (cổng 3 analysis-integrity).

    Chỉ WARN: có ca hợp lệ (dữ liệu thật sự không phủ). Ca hợp lệ phải nêu TRƯỜNG
    dữ liệu còn thiếu + nguồn lấy nó, nên dòng nào có "cần <trường> từ <nguồn>"
    được miễn.
    """
    phrases = config.get("verification_outsourcing_phrases", [])
    if not phrases:
        return []
    exempt = re.compile(
        r"(cần\s+(dữ liệu|data|snapshot|trường|cột|file|export).*(từ|ở|trong))"
        r"|(nguồn\s+lấy)|(chưa có đường lấy)",
        re.IGNORECASE,
    )
    findings = []
    seen = set()
    in_code = False
    for index, line in enumerate(strip_bom(content).splitlines(), start=1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or exempt.search(line):
            continue
        low = fold_text(strip_quoted(line))
        for phrase in phrases:
            key = fold_text(str(phrase))
            if key and key in low and phrase not in seen:
                seen.add(phrase)
                findings.append(
                    make_finding(
                        "WARN",
                        "W13",
                        'câu "{}" dòng {} — cổng 3 analysis-integrity: dữ liệu trên đĩa kiểm được thì '
                        "phải kiểm rồi ghi nguyên nhân kèm số; nếu thật sự thiếu thì nêu TRƯỜNG dữ liệu "
                        "+ nguồn lấy nó".format(phrase, index),
                        index,
                        line,
                    )
                )
    return findings


def check_action_provenance(content, config):
    """W14 — nhãn hành động dùng cho thứ suy từ chỉ số (cổng 2 analysis-integrity)."""
    labels = config.get("action_claim_phrases", [])
    if not labels:
        return []
    findings = []
    seen = set()
    in_code = False
    for index, line in enumerate(strip_bom(content).splitlines(), start=1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        low = fold_text(strip_quoted(line))
        for phrase in labels:
            key = fold_text(str(phrase))
            if key and key in low and phrase not in seen:
                seen.add(phrase)
                findings.append(
                    make_finding(
                        "WARN",
                        "W14",
                        'nhãn "{}" dòng {} — cổng 2 analysis-integrity: chỉ gọi là hành động khi có BẢN GHI '
                        "cài đặt (giá trị cũ → mới). Suy từ chi tiêu/lượt = quan sát, đổi chữ (ngừng chi / "
                        "chi tiêu đổi) và tách sang khối riêng".format(phrase, index),
                        index,
                        line,
                    )
                )
    return findings


# ── Cổng phân tích W18–W21 (analysis-integrity + CLAUDE.md P0.1/P0.2) ───────────────────────
# Phần phát hiện được BẰNG MÁY của các luật phân tích vốn chỉ nằm ở mức skill/tài liệu. Cố ý chỉ
# WARN, không vào blocking_checks: cả bốn cần phán đoán ngữ cảnh một phần (W21 khách quan nhất).
# Danh sách cụm hiệu chỉnh trên 299 report thật (29/10/2026) rồi mới chốt — bản đầu (14 cụm hedge +
# `chắc chắn`/`không bao giờ`/`drive`) cho W18 trúng 51% file và W19 trúng 31% file, gần hết là báo
# nhầm (lời trích của người dùng, "Google Drive", "không bao giờ trùng chữ"); sau khi thu hẹp:
# W18 12% · W19 2% · W20 7% · W21 1 ca/34 cặp. Cụm khai ở config `analysis_gates`, sửa JSON không sửa mã.
WEEKDAY_TOKENS = {"hai": 0, "ba": 1, "tư": 2, "năm": 3, "sáu": 4, "bảy": 5,
                  "2": 0, "3": 1, "4": 2, "5": 3, "6": 4, "7": 5}
_WD = r"(?:thứ\s+(?:hai|ba|tư|năm|sáu|bảy|[2-7])|chủ\s*nhật)"
_WD_THEN_DATE = re.compile(
    r"(?<![\w])(" + _WD + r")[\s,:\-–(]*(?:ngày\s*)?(\d{1,2})/(\d{1,2})(?:/(20\d{2}))?(?![\d/])", re.IGNORECASE)
_DATE_THEN_WD = re.compile(
    r"(?<![\d/])(\d{1,2})/(\d{1,2})(?:/(20\d{2}))?[\s,\-–(]*(" + _WD + r")(?![\w])", re.IGNORECASE)
# "thứ 4" đứng sau MỘT TRONG các danh từ này là SỐ THỨ TỰ (review thứ 4, bên thứ ba), không phải thứ
# trong tuần. Dùng danh sách đen chứ không phải danh sách trắng: thứ trong tuần đứng sau đủ loại từ
# ("họp thứ Ba", "dự kiến thứ Bảy"), liệt kê hết thì bỏ sót gần như mọi ca thật.
_ORDINAL_NOUNS = {"review", "bai", "tuan", "lan", "hang", "buoc", "nguoi", "ban", "ky", "dot", "cot", "dong",
                  "muc", "diem", "nhom", "phan", "tang", "cap", "vong", "tran", "mua", "quy", "luot", "the",
                  "video", "ben", "nguon", "cach", "doan", "so", "tri", "cau", "hoi", "phien", "goi", "kenh",
                  "app", "ad", "creative", "campaign", "bo", "loai", "kieu", "dang"}
_NAME_CHARS = "A-Za-zÀ-ỹĐđ"


def _boundary_regex(phrase):
    return re.compile(r"(?<![a-z0-9])" + re.escape(fold_text(phrase)) + r"(?![a-z0-9])")


def analysis_blocks(content):
    """Chia nội dung thành khối đọc được: đoạn liền nhau, MỖI hàng bảng một khối; bỏ khối mã.

    Bằng chứng của một phát biểu phải nằm TRONG khối của nó — một dòng "Đã kiểm…" ở mục khác
    không cứu được câu phủ định ở đây.
    """
    blocks, cur, start, in_code = [], [], None, False

    def flush():
        nonlocal cur, start
        if cur:
            blocks.append((start, cur))
        cur, start = [], None

    for index, line in enumerate(strip_bom(content).splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            flush()
            in_code = not in_code
            continue
        if in_code:
            continue
        if not stripped or re.match(r"^#{1,6}\s", stripped) or re.match(r"^[-*_]{3,}$", stripped):
            flush()
            continue
        if stripped.startswith("|"):
            flush()
            blocks.append((index, [line]))
            continue
        if start is None:
            start = index
        cur.append(line)
    flush()
    return blocks


def _claims_without_evidence(content, phrases, markers):
    """[(cụm, dòng, nội dung)] cho cụm có mặt trong khối KHÔNG chứa dấu hiệu bằng chứng; mỗi cụm báo một lần.

    So trên bản đã bỏ dấu với RANH GIỚI TỪ: bỏ dấu làm "ngày rảnh" thành "ngay ranh" nên so chuỗi con
    trần sẽ trúng "gây ra" — đúng lỗi đã đo được khi hiệu chỉnh.
    """
    rules = [(str(p), _boundary_regex(p)) for p in phrases if str(p).strip()]
    marks = [fold_text(str(m)) for m in markers if str(m).strip()]
    found, seen = [], set()
    for start, lines in analysis_blocks(content):
        joined = fold_text(" ".join(lines))
        if any(m in joined for m in marks):
            continue
        for offset, line in enumerate(lines):
            low = fold_text(strip_quoted(line))
            for phrase, rx in rules:
                if phrase not in seen and rx.search(low):
                    seen.add(phrase)
                    found.append((phrase, start + offset, line))
    return found


def check_gap_claims(content, config):
    """W18 — câu phủ định dữ liệu ("không có dữ liệu", "thiếu dữ liệu"…) không kèm địa chỉ dữ liệu.

    P0.1 + P0.2 + cổng 1 analysis-integrity: trước khi khai thiếu phải quét đĩa và ghi "Đã kiểm X → kết
    quả"; thiếu thật thì nêu TRƯỜNG nào từ NGUỒN nào. Dấu hiệu bằng chứng = chữ "đã kiểm/đã quét", đường
    dẫn, tên file, tên cột trong cùng khối.
    """
    cfg = (config.get("analysis_gates") or {}).get("gap_claims") or {}
    findings = []
    for phrase, line_no, line in _claims_without_evidence(content, cfg.get("phrases", []), cfg.get("address_markers", [])):
        findings.append(make_finding(
            "WARN", "W18",
            'cụm "{}" dòng {} không kèm địa chỉ dữ liệu — P0.2 + cổng 1: quét Raw Data/ và data-registry '
            'trước, ghi "Đã kiểm <file/cột> → <kết quả>"; thiếu thật thì nêu TRƯỜNG thiếu + nguồn lấy nó'.format(phrase, line_no),
            line_no, line))
    return findings


def check_strong_claims(content, config):
    """W19 — khẳng định nhân quả/tuyệt đối không kèm mức tin hay cách kiểm (P0.1 "khẳng định")."""
    cfg = (config.get("analysis_gates") or {}).get("strong_claims") or {}
    findings = []
    for phrase, line_no, line in _claims_without_evidence(content, cfg.get("phrases", []), cfg.get("evidence_markers", [])):
        findings.append(make_finding(
            "WARN", "W19",
            'cụm "{}" dòng {} là khẳng định mạnh mà khối này không có bằng chứng hay mức tin — P0.1: trích lại '
            'dữ liệu trong phiên, khớp mức tin với bằng chứng, tách tương quan khỏi nhân quả (Likely/Possible '
            'nếu chưa đủ)'.format(phrase, line_no),
            line_no, line))
    return findings


def check_verified_proof(content, config):
    """W20 — nhãn "🟢 Verified" không kèm dấu hiệu đủ điều kiện (P0.1: ≥4 điểm dữ liệu + kiểm ngược + loại nhiễu)."""
    cfg = (config.get("analysis_gates") or {}).get("verified_proof") or {}
    marks = [fold_text(str(m)) for m in cfg.get("proof_markers", []) if str(m).strip()]
    if not marks:
        return []
    findings = []
    for start, lines in analysis_blocks(content):
        joined = fold_text(" ".join(lines))
        if any(m in joined for m in marks):
            continue
        for offset, line in enumerate(lines):
            if "🟢" in line and "verified" in fold_text(line):
                findings.append(make_finding(
                    "WARN", "W20",
                    'nhãn 🟢 Verified dòng {} không kèm bằng chứng — P0.1: chỉ dùng khi ≥4 điểm dữ liệu + kiểm '
                    'ngược + đã loại nhiễu; ghi rõ n=… và cách kiểm, chưa đủ thì hạ xuống 🟡 Likely'.format(start + offset),
                    start + offset, line))
                break
    return findings


def check_weekday_dates(content, config):
    """W21 — "Thứ Hai 28/09/2026" mà ngày đó không phải thứ Hai (cổng 6 analysis-integrity: kiểm thứ trong tuần).

    Khách quan nhất trong bốn cổng. Thứ và ngày phải đứng LIỀN KỀ. Ngày không ghi năm thì thử năm của
    header ± 1 và chỉ báo khi KHÔNG năm nào khớp (báo cáo thường nhắc mốc năm trước/năm sau, đoán một năm
    là báo nhầm). "thứ 4" sau danh từ (review thứ 4) là số thứ tự nên bỏ qua.
    """
    if not (config.get("analysis_gates") or {}).get("weekday_dates", {}).get("enabled", True):
        return []
    text = strip_bom(content)
    m0 = re.search(r"(?<!\d)(20\d{2})(?!\d)", text[:1500])
    header_year = int(m0.group(1)) if m0 else None
    names = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]
    findings = []
    in_code = False
    for index, line in enumerate(text.splitlines(), start=1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        scan = strip_quoted(line)
        pairs = []
        for m in _WD_THEN_DATE.finditer(scan):
            pairs.append((m.group(1), m.start(), m.group(2), m.group(3), m.group(4)))
        for m in _DATE_THEN_WD.finditer(scan):
            pairs.append((m.group(4), m.start(4), m.group(1), m.group(2), m.group(3)))
        for token, pos, day, month, year in pairs:
            low = token.lower()
            if "chủ" in low:
                wd = 6
            else:
                before = re.search(r"([" + _NAME_CHARS + r"]+)\s*$", scan[:pos])
                if before and fold_text(before.group(1)) in _ORDINAL_NOUNS:
                    continue  # số thứ tự, không phải thứ trong tuần
                wd = WEEKDAY_TOKENS.get(re.sub(r"thứ\s+", "", low))
            if wd is None:
                continue
            day, month = int(day), int(month)
            years = [int(year)] if year else ([header_year - 1, header_year, header_year + 1] if header_year else [])
            if not years:
                continue
            real, valid = set(), False
            for y in years:
                try:
                    real.add(dt_date(y, month, day).weekday())
                    valid = True
                except ValueError:
                    pass
            if not valid or wd in real:
                continue
            shown = names[sorted(real)[0]] if len(real) == 1 else "/".join(names[i] for i in sorted(real))
            findings.append(make_finding(
                "WARN", "W21",
                '"{}" đi với {:02d}/{:02d}{} dòng {} nhưng ngày đó là {} — cổng 6 analysis-integrity: tính thứ '
                'bằng lịch (python: datetime.date(năm, tháng, ngày).strftime("%A")), đừng đoán'.format(
                    token.strip(), day, month, "/" + year if year else " (năm quanh " + str(header_year) + ")",
                    index, shown),
                index, line))
    return findings


def check_flag_markers(content, config):
    findings = []
    seen = set()
    for index, line in enumerate(strip_bom(content).splitlines(), start=1):
        for marker in config.get("flag_markers", []):
            if marker in seen:
                continue
            if str(marker) in line:
                seen.add(marker)
                findings.append(
                    make_finding(
                        "WARN",
                        "W10",
                        "marker {} dòng {} — kiểm P0 Rule 3 / confidence gate trước khi chốt".format(marker, index),
                        index,
                        line,
                    )
                )
    return findings


def report_dept(rel):
    """Tên thư mục bộ phận ngay dưới Reports/ (vd 'Business'); None nếu file nằm thẳng trong Reports/."""
    rel = strip_scope_prefix(rel)
    if rel is None or len(rel.parts) < 3 or rel.parts[0].casefold() != "reports":
        return None
    return rel.parts[1]


def tldr_gate_applies(rel, config):
    """Cổng Chốt (TL;DR) có áp cho đường dẫn này không? Phạm vi khai ở config `tldr_gate`.

    Thiếu khối `tldr_gate` hoặc `enabled` không phải true → TẮT, để mã đi trước cấu hình
    (hay ngược lại) không làm đổi hành vi của cổng. Caller chỉ gọi cho file MỚI.
    """
    cfg = config.get("tldr_gate") or {}
    if rel is None or not cfg.get("enabled"):
        return False
    dept = report_dept(rel)
    if dept is None:
        return False
    if fold_text(dept) not in {fold_text(item) for item in cfg.get("dept_folders", [])}:
        return False
    base = fold_text(rel.name)
    for token in cfg.get("exempt_basename_tokens", []):
        if token and fold_text(token) in base:
            return False
    posix = fold_text(rel_posix(rel))
    for needle in cfg.get("exempt_path_contains", []):
        if needle and fold_text(str(needle).replace("\\", "/")) in posix:
            return False
    return True


def tldr_heading_core(raw):
    """Phần chữ của tiêu đề sau khi bỏ ký hiệu đầu dòng (§, emoji, 'Section') và số mục ('0.', '0 ·')."""
    text = clean_inline(raw)
    text = re.sub(r"^[^\w]+", "", text)
    text = re.sub(r"^(?:section|mục|phần)\s+", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^\d+(?:\.\d+)*\s*[.):\-–—]?\s*", "", text)
    return re.sub(r"^[^\w]+", "", text)


def is_tldr_heading(raw, cfg):
    """Tiêu đề bắt đầu bằng 'Chốt'/'TL;DR' (sau khi bỏ số mục) hoặc có chứa 'TL;DR'."""
    core = fold_text(tldr_heading_core(raw))
    for prefix in cfg.get("heading_starts_with") or ("Chốt", "TL;DR", "TLDR"):
        key = fold_text(prefix)
        if key and core.startswith(key):
            rest = core[len(key):]
            if not rest or not rest[0].isalnum():
                return True
    whole = fold_text(clean_inline(raw))
    return any(fold_text(item) in whole for item in (cfg.get("heading_contains") or ("TL;DR", "TLDR")) if item)


def check_tldr_block(content, rel, config):
    """W17 — báo cáo phân tích MỚI phải mở bằng khối Chốt (TL;DR) ngay sau header.

    Leader MKT yêu cầu 10/08/2026: mọi report phân tích mở bằng §0 "Chốt (TL;DR — đọc 30 giây)"
    để người ra quyết định nắm điểm chính trước khi đọc số (khuôn: _shared/report-structure-v2.md
    §Section 0, có từ v2.1 ngày 29/07/2026 nhưng không được áp). Luật nằm trong skill + template
    mà vẫn bị bỏ sót lặp đi lặp lại — văn xuôi không tạo ra tuân thủ, nên chuyển thành cổng.

    Hợp lệ = mục H2 ĐẦU TIÊN của file, tiêu đề bắt đầu bằng "Chốt"/"TL;DR" (hoặc có "TL;DR"),
    thân có đủ `min_content_lines` dòng và `min_chars` ký tự. Chỉ gọi cho file MỚI thuộc phạm
    vi `tldr_gate_applies` — sửa file cũ không bao giờ bị chặn vì thiếu Chốt.
    """
    cfg = config.get("tldr_gate") or {}
    spec = cfg.get("spec", ".claude/skills/_shared/report-structure-v2.md")
    canonical = cfg.get("canonical_heading", "## 0. Chốt (TL;DR — đọc 30 giây)")
    level = int(cfg.get("heading_level", 2))
    min_lines = int(cfg.get("min_content_lines", 2))
    min_chars = int(cfg.get("min_chars", 40))
    guide = "mẫu + ví dụ: {} §Section 0".format(spec)
    lines = strip_bom(content).splitlines()

    headings = []  # (chỉ số dòng, cấp, chữ) của mọi tiêu đề NGOÀI khối code
    in_code = False
    for index, line in enumerate(lines):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        match = re.match(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if match:
            headings.append((index, len(match.group(1)), match.group(2)))

    sections = [item for item in headings if item[1] == level]
    pos = next((n for n, item in enumerate(sections) if is_tldr_heading(item[2], cfg)), None)

    if pos is None:
        where = sections[0] if sections else None
        return [
            make_finding(
                "WARN",
                "W17",
                'thiếu: ngay sau header phải có mục "{}" — ≤5 dòng bullet gồm Tình hình · Nguyên nhân chính · '
                "Cần quyết · Rủi ro lớn nhất, đứng TRƯỚC Executive Summary và mọi bảng ({})".format(canonical, guide),
                (where[0] + 1) if where else 1,
                lines[where[0]] if where else first_excerpt(content),
            )
        ]

    t_index = sections[pos][0]
    t_line = lines[t_index]
    if pos > 0:
        first = sections[0]
        return [
            make_finding(
                "WARN",
                "W17",
                'sai chỗ: khối Chốt (TL;DR) nằm ở dòng {} nhưng phía trên còn mục "{}" (dòng {}). Chốt phải là mục '
                "H2 ĐẦU TIÊN, ngay sau header, trước mọi mục khác và mọi bảng — chuyển nó lên đầu ({})".format(
                    t_index + 1, clean_inline(first[2]), first[0] + 1, guide
                ),
                t_index + 1,
                t_line,
            )
        ]

    end = len(lines)
    for index, lv, _title in headings:
        if index > t_index and lv <= level:
            end = index
            break
    texts = []
    for raw in lines[t_index + 1 : end]:
        stripped = raw.strip()
        if (
            not stripped
            or stripped.startswith("#")
            or stripped.startswith("```")
            or stripped.startswith("<!--")
            or re.fullmatch(r"[-*_=\s]{3,}", stripped)
            or is_table_separator(stripped)
        ):
            continue
        texts.append(clean_inline(strip_line_prefix(stripped)))
    chars = sum(len(item) for item in texts)
    if len(texts) >= min_lines and chars >= min_chars:
        return []
    return [
        make_finding(
            "WARN",
            "W17",
            "rỗng/quá ngắn: khối Chốt (TL;DR) có {} dòng, {} ký tự (cần ≥{} dòng, ≥{} ký tự) — ghi Tình hình "
            "(1 câu + số key) · Nguyên nhân chính · Cần quyết · Rủi ro lớn nhất ({})".format(
                len(texts), chars, min_lines, min_chars, guide
            ),
            t_index + 1,
            t_line,
        )
    ]


def check_header_core(content, config, severity):
    missing = []
    labels = {
        "date": "Ngày",
        "analyst": "Người phân tích",
        "requester": "Người yêu cầu",
    }
    for key, display in labels.items():
        if find_field(content, config, key) is None:
            missing.append(display)
    if not missing:
        return []
    if severity == "FAIL":
        description = "Header zone thiếu trường lõi: {}".format(", ".join(missing))
    else:
        description = (
            "Header zone thiếu trường lõi: {}. File đang tồn tại nên không chặn edit, "
            "nhưng file mới sẽ bị block"
        ).format(", ".join(missing))
    return [
        make_finding(
            severity,
            "F1",
            description,
            1,
            first_excerpt(content),
        )
    ]


def lint_content(file_path, content, config, root, include_fail=True, include_warn=True, is_new_file=False):
    content = strip_bom(content if isinstance(content, str) else "")
    abs_path = resolve_file_path(file_path, root)
    rel = relative_path(abs_path, root)
    if not is_in_scope(abs_path, rel):
        return []
    if is_excluded(rel, config):
        return []

    findings = []
    area = path_area(rel)

    if include_fail and area == "reports":
        findings.extend(check_header_core(content, config, "FAIL" if is_new_file else "WARN(existing)"))
        if is_new_file:
            f2 = check_filename_structure(rel, config)
            if f2:
                findings.append(f2)

    if include_warn:
        if area == "reports":
            if find_field(content, config, "source") is None:
                findings.append(
                    make_finding(
                        "WARN",
                        "W1",
                        "Thiếu trường Nguồn/Nguồn dữ liệu trong header zone",
                        1,
                        first_excerpt(content),
                    )
                )
            requester = find_field(content, config, "requester")
            if requester is not None and not requester_value_ok(requester.get("value", ""), root, config):
                findings.append(
                    make_finding(
                        "WARN",
                        "W2",
                        'Giá trị "Yêu cầu bởi" lệch format/roster: {}'.format(requester.get("value", "")),
                        requester.get("line", 1),
                        requester.get("excerpt", ""),
                    )
                )
            findings.extend(check_pop_yoy(content, rel, config))
            # Repo đa sản phẩm: report phải tự nói nó thuộc sản phẩm nào, vì file bị copy
            # ra khỏi thư mục là mất thông tin đó (vị trí thư mục không đi cùng nội dung).
            if find_field(content, config, "product") is None:
                findings.append(
                    make_finding(
                        "WARN",
                        "W15",
                        "Thiếu trường Sản phẩm trong header zone (xem _shared/report-structure-v2.md)",
                        1,
                        first_excerpt(content),
                    )
                )
            if find_field(content, config, "scope") is None:
                findings.append(
                    make_finding(
                        "WARN",
                        "W5",
                        "Thiếu trường Scope/Phạm vi trong header zone",
                        1,
                        first_excerpt(content),
                    )
                )
            # Cổng Chốt (TL;DR): CHỈ file MỚI (sửa file cũ không bị ép dọn nợ) và chỉ trong phạm vi
            # config `tldr_gate` (báo cáo phân tích, không phải brief/đề xuất/bản dịch). Check mới
            # hỏng (vd cấu hình sai kiểu) không được làm câm các check cũ → nuốt lỗi RIÊNG nó.
            if is_new_file:
                try:
                    if tldr_gate_applies(rel, config):
                        findings.extend(check_tldr_block(content, rel, config))
                except Exception:  # noqa: BLE001
                    pass
            # Cổng phân tích W18–W21: cùng nguyên tắc — hỏng thì nuốt lỗi RIÊNG nó.
            for gate in (check_gap_claims, check_strong_claims, check_verified_proof, check_weekday_dates):
                try:
                    findings.extend(gate(content, config))
                except Exception:  # noqa: BLE001
                    pass
        if area == "knowledge-base":
            findings.extend(check_kb_format(content))
            findings.extend(check_kb_type_confidence(content, config))
        findings.extend(check_forbidden_words(content, config))
        findings.extend(check_canonical_terms(content))
        findings.extend(check_mere_framework(content))
        findings.extend(check_vietnamese_ascii(content, config))
        findings.extend(check_filename_enum(rel, config))
        findings.extend(check_flag_markers(content, config))
        findings.extend(check_outsourced_verification(content, config))
        findings.extend(check_action_provenance(content, config))
        try:
            findings.extend(check_install_total_only(content, config, rel))
        except Exception:  # noqa: BLE001
            pass
        try:
            findings.extend(check_ua_monthly_format(content, config, rel))
        except Exception:  # noqa: BLE001
            pass

    return findings


def reconstruct_edit_content(file_path, tool_input):
    old_string = tool_input.get("old_string")
    new_string = tool_input.get("new_string")
    if not isinstance(old_string, str) or not isinstance(new_string, str) or old_string == "":
        return None
    try:
        current = read_text(file_path)
    except Exception:
        return None
    if old_string not in current:
        return None
    if tool_input.get("replace_all"):
        return current.replace(old_string, new_string)
    return current.replace(old_string, new_string, 1)


def format_finding_line(finding):
    excerpt = str(finding.get("excerpt", "")).replace('"', '\\"')
    return '[{severity}] {check}: {title} — {description} (dòng {line}: "{excerpt}")'.format(
        severity=finding.get("severity", ""),
        check=finding.get("check", ""),
        title=finding.get("title", finding.get("check", "")),
        description=finding.get("description", ""),
        line=finding.get("line", 1),
        excerpt=excerpt,
    )


def format_block_message(rel, findings):
    lines = [
        "[report-lint] Chặn ghi report Markdown vì vi phạm check chặn (blocking_checks): {}".format(rel_posix(rel) or "<unknown>"),
        "Sửa các mục dưới rồi ghi lại:",
    ]
    for finding in findings:
        lines.append("- " + format_finding_line(finding))
    if any(finding.get("check") != "W17" for finding in findings):
        lines.append("Gợi ý: bổ sung header Ngày / Phân tích bởi / Yêu cầu bởi và dùng tên file đúng pattern nếu là file mới.")
    return "\n".join(lines)


def format_additional_context(rel, findings):
    lines = ["[report-lint] Cảnh báo hình thức Markdown cho {}:".format(rel_posix(rel) or "<unknown>")]
    for finding in findings:
        lines.append(format_finding_line(finding))
    return "\n".join(lines)



def _only_new_violations(blocking_findings, file_path, abs_path, config, root):
    """Lọc ra những vi phạm mà lần ghi này MỚI thêm vào (mốc chỉ-giảm).

    So số lượng theo từng mã check giữa bản trên đĩa và bản sắp ghi. Mã nào không tăng
    thì đó là nợ tồn đọng — cho qua, để người đang sửa việc khác không bị chặn oan.
    Đọc đĩa lỗi (file mới, quyền) → giữ nguyên danh sách, tức chặn như cũ.
    """
    try:
        before_text = read_text(abs_path)
    except Exception:
        return blocking_findings
    try:
        before = lint_content(
            file_path, before_text, config, root,
            include_fail=True, include_warn=True, is_new_file=False,
        )
    except Exception:
        return blocking_findings
    seen = {}
    for finding in before:
        cid = finding.get("check")
        seen[cid] = seen.get(cid, 0) + 1
    out = []
    for finding in blocking_findings:
        cid = finding.get("check")
        if seen.get(cid, 0) > 0:
            seen[cid] -= 1          # khớp với một vi phạm đã có → coi là nợ cũ
            continue
        out.append(finding)
    return out


def hook_main(raw):
    try:
        event = json.loads(raw) if raw.strip() else {}
        if not isinstance(event, dict):
            return 0
        event_name = event.get("hook_event_name")
        tool_name = event.get("tool_name")
        if tool_name not in {"Write", "Edit"} or event_name not in {"PreToolUse", "PostToolUse"}:
            return 0
        tool_input = event.get("tool_input") or {}
        if not isinstance(tool_input, dict):
            return 0
        file_path = tool_input.get("file_path")
        if not isinstance(file_path, str) or not file_path:
            return 0

        root = get_repo_root()
        config = load_config(root)
        abs_path = resolve_file_path(file_path, root)
        rel = relative_path(abs_path, root)
        if not is_in_scope(abs_path, rel) or is_excluded(rel, config):
            return 0

        mode = str(config.get("mode", "shadow")).casefold()
        if event_name == "PreToolUse":
            if tool_name == "Write":
                content = tool_input.get("content")
                if not isinstance(content, str):
                    return 0
                is_new = not abs_path.exists()
            else:
                content = reconstruct_edit_content(abs_path, tool_input)
                if content is None:
                    return 0
                is_new = False
            # Tính TOÀN BỘ check (không chỉ FAIL) để blocking_checks có thể chọn cả check WARN.
            # blocking_checks = data trong config (dbt-style): thêm/bớt check chặn = sửa JSON,
            # KHÔNG sửa code. Mặc định ["F1","F2"] = giữ đúng hành vi cũ (không regression).
            findings = lint_content(file_path, content, config, root, include_fail=True, include_warn=True, is_new_file=is_new)
            blocking_ids = set(config.get("blocking_checks", ["F1", "F2"]))
            blocking_findings = [finding for finding in findings if finding.get("check") in blocking_ids]
            # BÁNH CÓC: file đã có thì chỉ chặn phần vi phạm MỚI SINH RA bởi chính lần ghi này.
            # Không có bước này thì bật cổng lên là mọi lần sửa file cũ đều bị chặn vì nợ tồn
            # đọng của người khác — cổng sẽ bị tắt sau nửa ngày. Nợ cũ vẫn hiện ở mức NHẮC.
            if blocking_findings and not is_new:
                blocking_findings = _only_new_violations(
                    blocking_findings, file_path, abs_path, config, root
                )
            if blocking_findings and mode == "enforce":
                print(format_block_message(rel, blocking_findings), file=sys.stderr)
                return 2
            return 0

        try:
            content = read_text(abs_path)
        except Exception:
            return 0
        findings = lint_content(file_path, content, config, root, include_fail=True, include_warn=True, is_new_file=False)
        if not findings:
            return 0
        payload = {
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": format_additional_context(rel, findings),
            }
        }
        print(json.dumps(payload, ensure_ascii=False))
        return 0
    except Exception:
        return 0


def collect_all_files(root, config):
    files = []
    # Quét CẢ hai bố cục: gốc (bản 1 sản phẩm) và products/<MÃ>/ + Portfolio/ (bản đa sản phẩm).
    # Giữ cả hai để trạng thái "đã dời một phần" vẫn được lint đầy đủ — xem strip_scope_prefix().
    patterns = [
        str(root / "Reports" / "**" / "*.md"),
        str(root / "knowledge-base" / "**" / "*.md"),
        str(root / PRODUCT_ROOT_DIR / "*" / "Reports" / "**" / "*.md"),
        str(root / PRODUCT_ROOT_DIR / "*" / "knowledge-base" / "**" / "*.md"),
        str(root / "Portfolio" / "Reports" / "**" / "*.md"),
    ]
    for pattern in patterns:
        for path in glob.glob(pattern, recursive=True):
            abs_path = Path(path).resolve(strict=False)
            rel = relative_path(abs_path, root)
            if is_in_scope(abs_path, rel) and not is_excluded(rel, config):
                files.append(abs_path)
    return sorted(set(files), key=lambda item: rel_posix(relative_path(item, root)).casefold())


def cli_result_for_file(path, root, config):
    abs_path = resolve_file_path(path, root)
    rel = relative_path(abs_path, root)
    content = read_text(abs_path)
    findings = lint_content(abs_path, content, config, root, include_fail=True, include_warn=True, is_new_file=False)
    return {
        "path": rel_posix(rel) if rel is not None else str(abs_path),
        "findings": findings,
    }


def summarize(results):
    warn_histogram = {}
    fail_files = []
    fail_count = 0
    would_fail_if_new = 0
    for result in results:
        file_has_fail = False
        file_would_fail_if_new = False
        for finding in result.get("findings", []):
            check = finding.get("check")
            severity = finding.get("severity")
            if severity == "FAIL":
                fail_count += 1
                file_has_fail = True
            elif isinstance(severity, str) and severity.startswith("WARN"):
                warn_histogram[check] = warn_histogram.get(check, 0) + 1
            if check == "F1":
                file_would_fail_if_new = True
        if file_has_fail:
            fail_files.append(result)
        if file_would_fail_if_new:
            would_fail_if_new += 1
    total = len(results)
    return {
        "files_scanned": total,
        "fail_files": len(fail_files),
        "fail_findings": fail_count,
        "fail_rate": (len(fail_files) / total) if total else 0.0,
        "would_fail_if_new": would_fail_if_new,
        "warn_histogram": dict(sorted(warn_histogram.items())),
        "failed": fail_files,
    }


def print_human_results(results, summary, explicit_files):
    for result in results:
        findings = result.get("findings", [])
        if not findings and not explicit_files:
            continue
        print(result.get("path", "<unknown>"))
        if not findings:
            print("  OK")
            continue
        for finding in findings:
            print("  " + format_finding_line(finding))
    print("Tổng kết:")
    print("  File quét: {}".format(summary["files_scanned"]))
    print("  File có FAIL: {} ({:.2%})".format(summary["fail_files"], summary["fail_rate"]))
    print("  Tổng finding FAIL: {}".format(summary["fail_findings"]))
    print("  File sẽ FAIL nếu tạo mới: {}".format(summary["would_fail_if_new"]))
    print("  Histogram WARN:")
    if summary["warn_histogram"]:
        for check, count in summary["warn_histogram"].items():
            print("    {}: {}".format(check, count))
    else:
        print("    (không có)")


def _selftest_gates(root):
    """Kiểm bốn cổng phân tích W18–W21: ca phải trúng, ca không được trúng, và đường nối vào lint_content."""
    config = load_config(root)
    fails = []

    def ids(fn, text):
        return [f["check"] for f in fn(text, config)]

    cases = [
        # (nhãn, hàm, nội dung, số finding mong đợi)
        ("W21 đúng thứ", check_weekday_dates, "Họp vào Thứ Hai 28/09/2026 như kế hoạch.", 0),
        ("W21 sai thứ", check_weekday_dates, "Họp vào Thứ Ba 28/09/2026 như kế hoạch.", 1),
        ("W21 ngày trước thứ", check_weekday_dates, "Kỳ báo cáo bắt đầu 28/09/2026 (Thứ Ba).", 1),
        ("W21 Chủ nhật đúng", check_weekday_dates, "Hết kỳ Chủ nhật 04/10/2026.", 0),
        ("W21 số thứ tự không phải thứ", check_weekday_dates, "Review thứ 4 (4/7/2025, 1★) chỉ nói về lỗi.", 0),
        ("W21 bên thứ ba không liền kề", check_weekday_dates, "iOS bên thứ ba: bản 1.1.7, ngày 10–11/10/2026.", 0),
        ("W21 phân số không phải ngày", check_weekday_dates, "Điểm cao thứ hai (17/25) trong nhóm.", 0),
        ("W21 không năm, header 2026, khớp năm sau", check_weekday_dates,
         "Ngày: 30/10/2026\n\nKỳ thi dự kiến thứ Bảy 16/10.", 0),
        ("W21 không năm, header 2026, sai mọi năm", check_weekday_dates,
         "Ngày: 30/10/2026\n\nKỳ thi dự kiến thứ Ba 16/10.", 1),
        ("W21 trong nháy thì bỏ", check_weekday_dates, 'Người dùng viết "Thứ Ba 28/09/2026" trong review.', 0),
        ("W18 phủ định trần", check_gap_claims, "Không có dữ liệu follower growth nên chưa kết luận được.", 1),
        ("W18 có địa chỉ dữ liệu", check_gap_claims,
         "Không có dữ liệu Q3 — Đã kiểm Raw Data/Social/*.csv, cột followers vắng.", 0),
        ("W18 trong backtick", check_gap_claims, "Cụm `không có dữ liệu` là cụm bị cấm viết trần.", 0),
        ("W18 hàng bảng tách khối", check_gap_claims,
         "| A | Đã kiểm file x.csv |\n| B | Không có dữ liệu follower |", 1),
        ("W19 khẳng định trần", check_strong_claims, "Đây là nguyên nhân duy nhất của đợt giảm.", 1),
        ("W19 có mức tin", check_strong_claims,
         "Đây là nguyên nhân duy nhất (🟡 Likely, tương quan n=6 tuần, chưa kiểm ngược).", 0),
        ("W19 bỏ dấu không trúng chuỗi con", check_strong_claims, "Bận nhất: Hendri (ngày rảnh 3h, 1h/ngày).", 0),
        ("W20 Verified trần", check_verified_proof, "| Mô hình A | 🟢 Verified |", 1),
        ("W20 Verified có bằng chứng", check_verified_proof, "🟢 Verified (n=6 tuần, kiểm ngược với ASC)", 0),
        ("W20 không có Verified", check_verified_proof, "🟡 Likely — cần thêm dữ liệu", 0),
    ]
    for label, fn, text, want in cases:
        got = len(fn(text, config))
        if got != want:
            fails.append("{}: chờ {} finding, ra {}".format(label, want, got))

    # đường nối: lint_content phải thực sự chạy cổng cho report; KB không bị tính
    rel_report = "Reports/UA/jp/2026/jp_ua_all_20260821_audit_2026-Q3.md"
    body = "# T\n\n> **Ngày báo cáo:** 21/08/2026\n\nHọp Thứ Ba 28/09/2026. Không có dữ liệu follower growth.\n"
    got = {f["check"] for f in lint_content(rel_report, body, config, root)}
    for need in ("W21", "W18"):
        if need not in got:
            fails.append("lint_content không chạy {} cho report".format(need))
    got_kb = {f["check"] for f in lint_content("knowledge-base/insights/global.md", body, config, root)}
    if {"W18", "W19", "W20", "W21"} & got_kb:
        fails.append("cổng phân tích không được áp cho knowledge-base")
    # cổng hỏng không được làm câm check cũ: cấu hình rỗng vẫn trả list
    if check_gap_claims("Không có dữ liệu x.", {}) != [] or check_weekday_dates("Thứ Ba 28/09/2026", {}) == []:
        fails.append("cấu hình rỗng: W18 phải im, W21 mặc định bật")
    return fails, len(cases) + 4


def _selftest_scope(root):
    """Kiểm HÀNH VI phân vùng — chống lỗi 'lint tắt im lặng' khi đổi bố cục thư mục.

    Cả hai bố cục phải cùng in-scope: nếu bố cục đa sản phẩm bị coi là ngoài phạm vi,
    hook Write|Edit sẽ bỏ qua toàn bộ report và KB mà không báo gì.
    """
    cases = [
        ("Reports/UA/jp/2026/jp_ua_all_20260821_audit_2026-Q3.md", "reports"),
        ("knowledge-base/insights/global.md", "knowledge-base"),
        ("products/MA/Reports/UA/jp/2026/jp_ua_all_20260821_audit_2026-Q3.md", "reports"),
        ("products/MJ/knowledge-base/insights/global.md", "knowledge-base"),
        ("Portfolio/Reports/portfolio_business_all_20260821_xcompare_2026-07.md", "reports"),
        ("scripts/registry.py", None),
        ("products/MA/Raw Data/Business Metrics/x.csv", None),
        ("products/MA", None),
    ]
    fails = []
    for rel_str, expected in cases:
        got = path_area(Path(rel_str))
        if got != expected:
            fails.append("{} → {} (chờ {})".format(rel_str, got, expected))
    scope_cases = [
        ("products/MA/Reports/UA/jp/2026/x_ua_all_20260821_a_b.md", True),
        ("products/MA/Raw Data/x.md", False),
    ]
    for rel_str, expected in scope_cases:
        got = is_in_scope(root / rel_str, Path(rel_str))
        if got != expected:
            fails.append("is_in_scope({}) → {} (chờ {})".format(rel_str, got, expected))
    gate_fails, gate_total = _selftest_gates(root)
    fails.extend(gate_fails)
    for f in fails:
        print("[report-lint] FAIL: {}".format(f))
    if fails:
        return 1
    print("[report-lint] selftest phạm vi: {}/{} PASS".format(len(cases) + len(scope_cases), len(cases) + len(scope_cases)))
    print("[report-lint] selftest cổng phân tích W18–W21: {}/{} PASS".format(gate_total, gate_total))
    return 0


def cli_main(argv):
    parser = argparse.ArgumentParser(description="Lint hình thức report Markdown trong Reports/ và knowledge-base/.")
    parser.add_argument("files", nargs="*", help="File .md cần lint")
    parser.add_argument("--all", action="store_true", help="Quét Reports/**/*.md và knowledge-base/**/*.md")
    parser.add_argument("--json", action="store_true", help="Xuất JSON máy đọc được")
    parser.add_argument("--strict", action="store_true", help="Exit 1 nếu có FAIL")
    parser.add_argument("--selftest", action="store_true", help="Kiểm hành vi phân vùng (2 bố cục thư mục)")
    args = parser.parse_args(argv)

    if args.selftest:
        return _selftest_scope(get_repo_root())

    root = get_repo_root()
    config = load_config(root)
    paths = []
    if args.all:
        paths.extend(collect_all_files(root, config))
    paths.extend(args.files)
    if not paths:
        parser.error("cần truyền <file> hoặc --all")

    results = []
    for path in paths:
        abs_path = resolve_file_path(path, root)
        rel = relative_path(abs_path, root)
        if not is_in_scope(abs_path, rel) or is_excluded(rel, config):
            continue
        results.append(cli_result_for_file(abs_path, root, config))
    summary = summarize(results)
    output = {"root": str(root), "summary": summary, "files": results}
    if args.json:
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print_human_results(results, summary, explicit_files=not args.all)
    if args.strict and summary["fail_files"] > 0:
        return 1
    return 0


def main():
    if len(sys.argv) > 1:
        return cli_main(sys.argv[1:])
    try:
        raw = sys.stdin.read()
        return hook_main(raw)
    except Exception:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
