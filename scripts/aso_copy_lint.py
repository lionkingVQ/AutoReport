#!/usr/bin/env python3
"""Mechanical lint for ASO description copy.

The checks are intentionally heuristic and citation-first. They do not produce
an aggregate score; each warning includes the exact locale and excerpt to review.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


DEFAULT_CONTENT_FILE = Path(__file__).resolve().parent / "aso_copy_content.json"
CHECK_IDS = [
    "monetization_inline_tag",
    "cta_cliche_universal",
    "redundant_counter_candidate",
    "restate_candidate",
]

MONETIZATION_TAG_PATTERNS = [
    re.compile(r"\(\s*Premium\s*\)", re.IGNORECASE),
    re.compile(r"\(\s*Premium\s*/\s*AI\s*\)", re.IGNORECASE),
    re.compile(r"\(\s*gói\s+AI\s*\)", re.IGNORECASE),
    re.compile(r"\(\s*goi\s+AI\s*\)", re.IGNORECASE),
    re.compile(r"\(\s*AI\s+plan\s*\)", re.IGNORECASE),
]

CTA_CLICHE_PATTERNS = [
    ("vi", re.compile(r"\bcảm\s+nhận\b.{0,80}\b(?:sự\s+)?(?:khác\s+biệt|thay\s+đổi)\b", re.IGNORECASE)),
    ("en", re.compile(r"\b(?:feel|sense|see)\b.{0,60}\b(?:the\s+)?(?:difference|change)\b", re.IGNORECASE)),
    ("ja", re.compile(r"(?:違い.{0,30}感じ|感じ.{0,30}違い)", re.IGNORECASE)),
    ("id", re.compile(r"\brasakan\b.{0,60}\b(?:perbedaan|bedanya)\b", re.IGNORECASE)),
    ("zh", re.compile(r"(?:感受|感覺|體驗).{0,30}(?:不一樣|差異|不同)", re.IGNORECASE)),
]

COUNTER_PATTERNS_BY_LOCALE = {
    # Conservative by design: the approved baseline contains valid contrastive
    # phrases like "Tra một mẫu ngữ pháp dễ như tra một từ".
    "vi": [re.compile(r"\bMỗi\s+lần\s+tra\s+một\s+(?:từ|mẫu)\b", re.IGNORECASE)],
    "ja": [re.compile(r"一つの[^\s。、，,.]{1,12}")],
    "id": [re.compile(r"\b(?:setiap\s+kali\s+)?mencari\s+satu\s+(?:kata|pola)\b", re.IGNORECASE)],
    "en": [re.compile(r"\b(?:look\s+up|search)\s+(?:a|an)\s+(?:word|kanji|grammar\s+point)\b", re.IGNORECASE)],
}

FOOTER_MARKERS = [
    "privacy policy",
    "terms of user",
    "support@",
    "プライバシーポリシー",
    "利用規約",
    "サポート",
    "隱私政策",
    "使用條款",
    "客服支援",
    "kebijakan privasi",
    "ketentuan penggunaan",
    "bantuan:",
]

STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "in",
    "is",
    "it",
    "of",
    "on",
    "or",
    "so",
    "that",
    "the",
    "this",
    "to",
    "with",
    "you",
    "your",
    "bạn",
    "của",
    "cho",
    "để",
    "đó",
    "gì",
    "khi",
    "là",
    "mà",
    "mỗi",
    "một",
    "nó",
    "ra",
    "và",
    "với",
    "có",
    "the",
    "yang",
    "dan",
    "di",
    "ke",
    "dengan",
    "untuk",
    "kamu",
    "は",
    "が",
    "を",
    "に",
    "で",
    "と",
    "も",
    "の",
    "です",
    "ます",
}

RESTATE_CUE_RE = re.compile(
    r"^\s*(?:để\s+|so\s+|so\s+that\s+|that\s+means\b|jadi\b|artinya\b|つまり|すなわち)",
    re.IGNORECASE,
)


def load_content(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("content root phải là object")
    for platform in ("ios", "play"):
        if not isinstance(data.get(platform), dict):
            raise ValueError(f"thiếu object {platform}")
    return data


def iter_locale_texts(content: dict[str, Any]) -> list[tuple[str, str, str]]:
    out: list[tuple[str, str, str]] = []
    for platform in ("ios", "play"):
        locales = content.get(platform) or {}
        for locale, text in locales.items():
            if isinstance(text, str):
                out.append((platform, locale, text))
    return out


def line_col(text: str, index: int) -> tuple[int, int]:
    prefix = text[:index]
    line = prefix.count("\n") + 1
    last_newline = prefix.rfind("\n")
    column = index + 1 if last_newline == -1 else index - last_newline
    return line, column


def line_excerpt(text: str, index: int, max_len: int = 220) -> str:
    start = text.rfind("\n", 0, index) + 1
    end = text.find("\n", index)
    if end == -1:
        end = len(text)
    excerpt = text[start:end].strip()
    if len(excerpt) > max_len:
        return excerpt[: max_len - 1] + "…"
    return excerpt


def warning(
    platform: str,
    locale: str,
    check_id: str,
    text: str,
    index: int,
    message: str,
    quote: str | None = None,
    severity: str = "WARN",
) -> dict[str, Any]:
    line, column = line_col(text, index)
    return {
        "check_id": check_id,
        "severity": severity,
        "platform": platform,
        "locale": locale,
        "line": line,
        "column": column,
        "message": message,
        "quote": quote if quote is not None else line_excerpt(text, index),
    }


def strip_footer(text: str) -> str:
    kept: list[str] = []
    for line in text.splitlines():
        low = line.strip().lower()
        if not low:
            kept.append(line)
            continue
        if any(marker in low for marker in FOOTER_MARKERS):
            continue
        # Link chính sách/điều khoản của chính sản phẩm — domain đọc từ registry
        # thay vì viết cứng, để lint chạy đúng cho sản phẩm khác.
        if _product_policy_link(low):
            continue
        kept.append(line)
    return "\n".join(kept).strip()


def _product_policy_link(low: str) -> bool:
    """Dòng này có phải link chính sách/điều khoản của sản phẩm đang chạy không."""
    try:
        import sys as _sys
        from pathlib import Path as _Path

        _sys.path.insert(0, str(_Path(__file__).resolve().parent))
        from registry import project

        domain = str(project().get("web_domain") or "").lower()
    except Exception:
        return False
    if not domain or domain not in low:
        return False
    return any(k in low for k in ("privacy", "terms", "policy", "chinh-sach", "dieu-khoan"))


def split_sentences(text: str) -> list[str]:
    sentences: list[str] = []
    current: list[str] = []
    for ch in text:
        current.append(ch)
        if ch in ".!?。！？":
            sentence = "".join(current).strip()
            if sentence:
                sentences.append(sentence)
            current = []
    tail = "".join(current).strip()
    if tail:
        sentences.append(tail)
    return sentences


def final_sentences_for_cta(text: str, limit: int = 2) -> list[str]:
    core = strip_footer(text)
    sentences = [s for s in split_sentences(core) if len(s.strip()) > 2]
    return sentences[-limit:]


def find_sentence_index(text: str, sentence: str) -> int:
    compact = sentence.strip()
    idx = text.find(compact)
    if idx != -1:
        return idx
    first_line = compact.splitlines()[-1].strip()
    return max(text.find(first_line), 0)


def check_monetization(platform: str, locale: str, text: str) -> list[dict[str, Any]]:
    warnings: list[dict[str, Any]] = []
    for pattern in MONETIZATION_TAG_PATTERNS:
        for match in pattern.finditer(text):
            warnings.append(
                warning(
                    platform,
                    locale,
                    "monetization_inline_tag",
                    text,
                    match.start(),
                    f"Tag monetization dạng ngoặc cần review: {match.group(0)}",
                )
            )
    return warnings


def check_cta(platform: str, locale: str, text: str) -> list[dict[str, Any]]:
    warnings: list[dict[str, Any]] = []
    for sentence in final_sentences_for_cta(text):
        for family, pattern in CTA_CLICHE_PATTERNS:
            if pattern.search(sentence):
                idx = find_sentence_index(text, sentence)
                warnings.append(
                    warning(
                        platform,
                        locale,
                        "cta_cliche_universal",
                        text,
                        idx,
                        f"CTA cliché family '{family}' trong 1-2 câu cuối.",
                        quote=sentence,
                    )
                )
                break
    return warnings


def language_key(locale: str) -> str:
    if locale.startswith("vi"):
        return "vi"
    if locale.startswith("ja"):
        return "ja"
    if locale.startswith("id"):
        return "id"
    if locale.startswith("en"):
        return "en"
    return locale


def check_counter(platform: str, locale: str, text: str) -> list[dict[str, Any]]:
    warnings: list[dict[str, Any]] = []
    for pattern in COUNTER_PATTERNS_BY_LOCALE.get(language_key(locale), []):
        for match in pattern.finditer(text):
            excerpt = line_excerpt(text, match.start())
            letters = re.sub(r"[^A-Za-zÀ-ỹ]", "", excerpt)
            if letters and letters.upper() == letters:
                continue
            warnings.append(
                warning(
                    platform,
                    locale,
                    "redundant_counter_candidate",
                    text,
                    match.start(),
                    "Candidate số đếm/mạo từ thừa; cần đọc lại ngữ cảnh, không phải lỗi chắc chắn.",
                )
            )
    return warnings


def tokenize(sentence: str) -> list[str]:
    normalized = sentence.lower()
    replacements = {
        "cách dùng": "usage",
        "sử dụng": "usage",
        "dùng": "usage",
        "nghĩa": "meaning",
        "ý nghĩa": "meaning",
        "người nhật": "japanese",
        "tiếng nhật": "japanese",
        "japanese": "japanese",
        "meaning": "meaning",
        "meanings": "meaning",
        "usage": "usage",
        "use": "usage",
        "used": "usage",
    }
    for src, dst in replacements.items():
        normalized = normalized.replace(src, dst)
    tokens = re.findall(r"[a-z0-9]+|[à-ỹ]+|[一-龯ぁ-んァ-ヶー]+", normalized, re.IGNORECASE)
    return [token for token in tokens if token not in STOPWORDS and len(token) > 1]


def paragraph_sentences(text: str) -> list[list[str]]:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    return [split_sentences(p) for p in paragraphs]


def check_restate(platform: str, locale: str, text: str) -> list[dict[str, Any]]:
    warnings: list[dict[str, Any]] = []
    for sentences in paragraph_sentences(text):
        for prev, current in zip(sentences, sentences[1:]):
            prev_tokens = set(tokenize(prev))
            current_tokens = set(tokenize(current))
            if len(prev_tokens) < 6 or len(current_tokens) < 4:
                continue
            overlap = len(prev_tokens & current_tokens) / min(len(prev_tokens), len(current_tokens))
            has_restate_cue = bool(RESTATE_CUE_RE.search(current.strip()))
            repeats_meaning_usage = (
                has_restate_cue
                and bool({"meaning", "usage"} & prev_tokens)
                and bool({"meaning", "usage"} & current_tokens)
            )
            if overlap > 0.75 or (overlap > 0.5 and has_restate_cue) or repeats_meaning_usage:
                idx = find_sentence_index(text, current)
                quote = f"{prev.strip()} / {current.strip()}"
                warnings.append(
                    warning(
                        platform,
                        locale,
                        "restate_candidate",
                        text,
                        idx,
                        f"Candidate restate 2 câu liền nhau; token overlap={overlap:.2f}.",
                        quote=quote,
                    )
                )
    return warnings


def lint_content(content: dict[str, Any]) -> dict[str, Any]:
    checks = {check_id: {"id": check_id, "status": "PASS", "warnings": []} for check_id in CHECK_IDS}
    locales = iter_locale_texts(content)

    for platform, locale, text in locales:
        for item in check_monetization(platform, locale, text):
            checks[item["check_id"]]["warnings"].append(item)
        for item in check_cta(platform, locale, text):
            checks[item["check_id"]]["warnings"].append(item)
        for item in check_counter(platform, locale, text):
            checks[item["check_id"]]["warnings"].append(item)
        for item in check_restate(platform, locale, text):
            checks[item["check_id"]]["warnings"].append(item)

    cta_warnings = checks["cta_cliche_universal"]["warnings"]
    if len({(w["platform"], w["locale"]) for w in cta_warnings}) >= 2:
        total = len(locales)
        affected = len({(w["platform"], w["locale"]) for w in cta_warnings})
        for item in cta_warnings:
            item["severity"] = "WARN_HIGH"
            item["message"] = (
                f"{item['message']} Phát hiện ở {affected}/{total} locale — nghi ngờ default pattern của mô hình."
            )

    for check in checks.values():
        if check["warnings"]:
            check["status"] = "WARN"

    warning_count = sum(len(check["warnings"]) for check in checks.values())
    return {
        "summary": {
            "status": "WARN" if warning_count else "PASS",
            "warning_count": warning_count,
            "locale_count": len(locales),
        },
        "checks": [checks[check_id] for check_id in CHECK_IDS],
    }


def render_text(report: dict[str, Any], content_file: Path) -> str:
    lines = [
        f"ASO copy lint: {content_file}",
        f"Tổng locale: {report['summary']['locale_count']}",
        f"Kết quả tổng: {report['summary']['status']} ({report['summary']['warning_count']} WARN)",
        "",
    ]
    labels = {
        "monetization_inline_tag": "a. Monetization-tag rải inline",
        "cta_cliche_universal": "b. CTA cliché universal",
        "redundant_counter_candidate": "c. Số đếm/mạo từ thừa candidate",
        "restate_candidate": "d. Câu restate ý vừa liệt kê candidate",
    }
    for check in report["checks"]:
        lines.append(f"[{check['status']}] {labels[check['id']]}")
        if not check["warnings"]:
            lines.append("  PASS: không phát hiện candidate.")
            lines.append("")
            continue
        for item in check["warnings"]:
            lines.append(
                f"  [{item['severity']}] {item['platform']}.{item['locale']} "
                f"dòng {item['line']}, cột {item['column']}: {item['message']}"
            )
            lines.append(f"    Trích dẫn: {item['quote']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint ASO copy content JSON.")
    parser.add_argument("--content-file", default=str(DEFAULT_CONTENT_FILE), help="Path tới aso_copy_content.json")
    parser.add_argument("--json", action="store_true", help="Xuất JSON có cấu trúc")
    args = parser.parse_args(argv)

    content_file = Path(args.content_file)
    content = load_content(content_file)
    report = lint_content(content)
    report["content_file"] = str(content_file)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_text(report, content_file), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
