#!/usr/bin/env python3
"""Diagnose Meta video creative issues from per-second retention curves.

Reads the latest Meta creative snapshot and writes a sidecar CSV keyed by ad_id.
The script is stdlib-only and reads config/meta-credentials.json without ever
printing the access token.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "config" / "meta-credentials.json"
DEFAULT_CREATIVE_DIR = raw_dir("UA", "Paid Ads", code=PROJECT)
SNAPSHOT_PATTERN = "meta_creative_snapshot_*.csv"
DEFAULT_API_VERSION = "v23.0"
DEFAULT_FLOOR = 2000
DEFAULT_MAX_CREATIVES = 60
DEFAULT_THROTTLE = 0.25
SAMPLE_AD_ID = "52630544054290"

INSIGHT_FIELDS = [
    "date_start",
    "date_stop",
    "ad_id",
    "ad_name",
    "campaign_name",
    "spend",
    "impressions",
    "reach",
    "clicks",
    "ctr",
    "cpc",
    "cpm",
    "inline_link_clicks",
    "actions",
    "action_values",
    "purchase_roas",
    "video_play_actions",
    "video_continuous_2_sec_watched_actions",
    "video_thruplay_watched_actions",
    "video_avg_time_watched_actions",
    "video_p25_watched_actions",
    "video_p50_watched_actions",
    "video_p75_watched_actions",
    "video_p95_watched_actions",
    "video_p100_watched_actions",
    "video_play_curve_actions",
]

CSV_FIELDS = [
    "ad_id",
    "ad_name",
    "campaign_name",
    "adset_name",
    "market",
    "spend",
    "impressions",
    "video_plays",
    "date_start",
    "date_stop",
    "status",
    "skip_reason",
    "retention_curve",
    "curve_len",
    "ret_3s",
    "ret_6s",
    "ret_mid",
    "ret_last",
    "hook_rate_accurate",
    "hook_method",
    "six_second_rate",
    "six_second_views",
    "hold_rate",
    "thruplay_rate",
    "completion_rate",
    "hook_drop",
    "early_hold_drop",
    "mid_drop",
    "tail_drop",
    "primary_issue",
    "severity",
    "fix_suggestions",
    "body",
    "cta",
    "permalink",
    "thumbnail_url",
    "flags",
    "diagnosed_at",
]


class GraphError(Exception):
    def __init__(self, status: int, code: int | None, message: str, type_name: str = "", subcode: int | None = None):
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.type_name = type_name
        self.subcode = subcode

    def compact(self) -> str:
        bits = [f"http={self.status}"]
        if self.code is not None:
            bits.append(f"code={self.code}")
        if self.subcode is not None:
            bits.append(f"subcode={self.subcode}")
        if self.type_name:
            bits.append(f"type={self.type_name}")
        if self.message:
            bits.append("message=" + self.message.replace("\n", " ")[:240])
        return " ".join(bits)


def log(message: str) -> None:
    print(message, flush=True)


def resolve_path(raw_path: str | None) -> Path | None:
    if not raw_path:
        return None
    path = Path(raw_path)
    return path if path.is_absolute() else ROOT / path


def relative_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT)).replace("\\", "/")
    except ValueError:
        return str(path)


def num(value: Any) -> float:
    if value is None:
        return 0.0
    text = str(value).strip().replace(",", "")
    if text.endswith("%"):
        text = text[:-1].strip()
    if not text:
        return 0.0
    try:
        return float(text)
    except ValueError:
        return 0.0


def int_value(value: Any) -> int:
    return int(round(num(value)))


def rate(numerator: float | int | None, denominator: float | int | None) -> float | None:
    den = float(denominator or 0)
    if den == 0:
        return None
    return float(numerator or 0) / den


def fmt_float(value: float | None, digits: int = 12) -> str:
    if value is None:
        return ""
    return f"{value:.{digits}f}".rstrip("0").rstrip(".")


def load_token(config_path: Path) -> str:
    env_token = os.environ.get("META_ACCESS_TOKEN")
    if env_token:
        return env_token
    if not config_path.exists():
        raise SystemExit(f"Missing Meta credentials: {relative_path(config_path)}")
    with config_path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    token = str(data.get("access_token") or "").strip()
    if not token:
        raise SystemExit("Missing access_token in Meta credentials")
    return token


def parse_snapshot_name(path: Path) -> tuple[str, str, str]:
    match = re.match(
        r"meta_creative_snapshot_(?P<project>.+)_(?P<start>\d{4}-\d{2}-\d{2})_(?P<end>\d{4}-\d{2}-\d{2})\.csv$",
        path.name,
    )
    if not match:
        return "MA", "", ""
    return match.group("project"), match.group("start"), match.group("end")


def latest_snapshot(project: str | None, creative_dir: Path) -> Path:
    pattern = f"meta_creative_snapshot_{project}_*.csv" if project else SNAPSHOT_PATTERN
    files = sorted(creative_dir.glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
    if not files:
        raise SystemExit(f"No Meta creative snapshot found in {relative_path(creative_dir)}")
    return files[0]


def output_path_for(snapshot_path: Path, explicit_out: Path | None) -> Path:
    if explicit_out:
        return explicit_out
    project, start, end = parse_snapshot_name(snapshot_path)
    if start and end:
        return snapshot_path.parent / f"meta_creative_diag_{project}_{start}_{end}.csv"
    return snapshot_path.with_name(snapshot_path.stem.replace("snapshot", "diag") + ".csv")


def read_snapshot(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    if not rows:
        raise SystemExit(f"Snapshot has no rows: {relative_path(path)}")
    required = {"ad_id", "ad_name", "spend", "impressions", "is_video"}
    missing = sorted(required.difference(rows[0].keys()))
    if missing:
        raise SystemExit("Snapshot missing required columns: " + ",".join(missing))
    return rows


def is_video(row: dict[str, str]) -> bool:
    return str(row.get("is_video") or "").strip().lower() in {"1", "true", "yes", "y"}


def action_val(field: Any, action_type: str = "video_view") -> float | None:
    if field in (None, ""):
        return None
    if not isinstance(field, list):
        value = num(field)
        return value if value or str(field).strip() in {"0", "0.0"} else None
    hit = None
    for item in field:
        if isinstance(item, dict) and item.get("action_type") == action_type:
            hit = item
            break
    if hit is None and field:
        hit = field[0]
    if not isinstance(hit, dict):
        return None
    value = hit.get("value")
    if value in (None, ""):
        return None
    return num(value)


def parse_curve(row: dict[str, Any]) -> list[float] | None:
    actions = row.get("video_play_curve_actions")
    if not isinstance(actions, list) or not actions:
        return None
    entry = None
    for item in actions:
        if isinstance(item, dict) and item.get("action_type") == "video_view":
            entry = item
            break
    if entry is None:
        entry = actions[0]
    values = entry.get("value") if isinstance(entry, dict) else None
    if not isinstance(values, list) or not values:
        return None
    curve = []
    for value in values:
        x = num(value)
        if x < 0:
            x = 0.0
        if x > 100:
            x = 100.0
        curve.append(x)
    return curve or None


def is_transient(error: GraphError) -> bool:
    if error.status == 429:
        return True
    if error.code in {1, 2, 4, 17, 32, 613}:
        return True
    text = error.message.lower()
    return "temporarily" in text or "reduce the amount of data" in text or "rate limit" in text


def request_json(
    *,
    token: str,
    api_version: str,
    node: str,
    params: dict[str, Any],
    retries: int,
    timeout: int,
) -> dict[str, Any]:
    query: dict[str, str] = {"access_token": token}
    for key, value in params.items():
        if value is None or value == "":
            continue
        query[key] = json.dumps(value, separators=(",", ":")) if isinstance(value, (dict, list)) else str(value)
    encoded = urllib.parse.urlencode(query)
    url = f"https://graph.facebook.com/{api_version}/{node}?{encoded}"

    attempt = 0
    while True:
        req = urllib.request.Request(url, headers={"User-Agent": "mazii-meta-creative-diagnose/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                raw = response.read().decode("utf-8", errors="replace")
            return json.loads(raw or "{}")
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                payload = json.loads(raw or "{}")
            except json.JSONDecodeError:
                payload = {}
            error = payload.get("error") if isinstance(payload, dict) else {}
            graph_error = GraphError(
                status=exc.code,
                code=error.get("code") if isinstance(error, dict) else None,
                subcode=error.get("error_subcode") if isinstance(error, dict) else None,
                type_name=str(error.get("type") or "") if isinstance(error, dict) else "",
                message=str(error.get("message") or exc.reason or "HTTP error") if isinstance(error, dict) else str(exc.reason),
            )
            if attempt < retries and is_transient(graph_error):
                retry_after = exc.headers.get("Retry-After")
                wait = float(retry_after) if retry_after and retry_after.isdigit() else min(30.0, 2.0 ** attempt)
                time.sleep(wait)
                attempt += 1
                continue
            raise graph_error from exc
        except (urllib.error.URLError, TimeoutError) as exc:
            graph_error = GraphError(status=0, code=None, message=str(exc))
            if attempt < retries:
                time.sleep(min(30.0, 2.0 ** attempt))
                attempt += 1
                continue
            raise graph_error from exc


def fetch_ad_curve(
    *,
    token: str,
    api_version: str,
    ad_id: str,
    start: str,
    end: str,
    retries: int,
    timeout: int,
) -> tuple[dict[str, Any], list[float] | None]:
    params: dict[str, Any] = {
        "fields": ",".join(INSIGHT_FIELDS),
        "limit": 1,
    }
    if start and end:
        params["time_range"] = {"since": start, "until": end}
    else:
        params["date_preset"] = "last_30d"
    payload = request_json(
        token=token,
        api_version=api_version,
        node=f"{ad_id}/insights",
        params=params,
        retries=retries,
        timeout=timeout,
    )
    rows = payload.get("data") if isinstance(payload, dict) else None
    row = rows[0] if isinstance(rows, list) and rows else {"ad_id": ad_id}
    return row, parse_curve(row)


def ret_at(curve: list[float], second: int) -> float:
    if not curve:
        return 0.0
    if second < len(curve):
        return curve[second]
    return curve[-1]


def body_excerpt(value: str, limit: int = 72) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "..."


def classify_issue(
    *,
    hook_drop: float,
    early_hold_drop: float,
    mid_drop: float,
    ret3: float,
    ret6: float,
    ret_mid: float,
    ret_last: float,
    completion_rate: float | None,
) -> tuple[str, str]:
    if hook_drop >= 70 or ret3 <= 32:
        if hook_drop >= 85 or ret3 <= 15:
            return "hook_weak", "critical"
        if hook_drop >= 75 or ret3 <= 25:
            return "hook_weak", "high"
        return "hook_weak", "medium"

    if early_hold_drop >= 10 or (ret3 > 0 and ret6 / ret3 <= 0.55):
        if early_hold_drop >= 18 or ret6 <= 8:
            return "hold_weak", "critical"
        if early_hold_drop >= 12 or (ret3 > 0 and ret6 / ret3 <= 0.45):
            return "hold_weak", "high"
        return "hold_weak", "medium"

    if mid_drop >= 8 or (ret6 > 0 and ret_mid / ret6 <= 0.55):
        if mid_drop >= 15 or (ret6 > 0 and ret_mid / ret6 <= 0.35):
            return "mid_dropoff", "high"
        return "mid_dropoff", "medium"

    if (completion_rate is not None and completion_rate < 0.015) or ret_last <= 3:
        if (completion_rate is not None and completion_rate < 0.006) or ret_last <= 1:
            return "low_completion", "critical"
        if (completion_rate is not None and completion_rate < 0.012) or ret_last <= 2:
            return "low_completion", "high"
        return "low_completion", "medium"

    return "healthy", "low"


def suggestions_for(
    *,
    issue: str,
    hook_drop: float,
    early_hold_drop: float,
    mid_drop: float,
    completion_rate: float | None,
    body: str,
    cta: str,
) -> list[str]:
    copy_hint = body_excerpt(body)
    cta_hint = str(cta or "").strip()
    suggestions: list[str]
    if issue == "hook_weak":
        suggestions = [
            f"Rớt {hook_drop:.0f}% trong 3s đầu: đổi mở đầu bằng pattern interrupt hoặc câu lợi ích chính trong 1-2s đầu, bỏ intro chậm.",
            "Đưa demo/kết quả cuối lên ngay frame đầu thay vì để người xem chờ bối cảnh.",
        ]
        if copy_hint:
            suggestions.append(f"Biến ý chính trong copy thành overlay/voice ngắn ở đầu: \"{copy_hint}\".")
        if cta_hint:
            suggestions.append(f"Cho CTA {cta_hint} xuất hiện sớm hơn sau hook, không đợi cuối video.")
        return suggestions[:4]

    if issue == "hold_weak":
        suggestions = [
            f"Từ 3s đến 6s mất {early_hold_drop:.0f} điểm: sau hook cần chuyển ngay sang demo hoặc bằng chứng, tránh đoạn giải thích dài.",
            "Rút ngắn nhịp giữa 3-6s: mỗi cảnh chỉ giữ một ý, thêm caption cho lợi ích tiếp theo.",
        ]
        if cta_hint:
            suggestions.append(f"Đặt CTA {cta_hint} sau bằng chứng đầu tiên để người xem có điểm hành động sớm.")
        return suggestions[:4]

    if issue == "mid_dropoff":
        suggestions = [
            f"Đoạn giữa rớt {mid_drop:.0f} điểm: cắt hoặc đảo các cảnh sau 6s, đưa proof/benefit mạnh hơn lên trước.",
            "Thêm nhịp đổi cảnh hoặc màn hình kết quả trước đoạn bị rớt để giữ chú ý.",
            "Nếu video đang liệt kê nhiều tính năng, gom còn 1-2 lợi ích chính và test bản ngắn hơn.",
        ]
        return suggestions

    if issue == "low_completion":
        completion_text = "" if completion_rate is None else f" Completion chỉ {completion_rate * 100:.1f}%."
        suggestions = [
            "Người xem không trụ đến cuối:" + completion_text + " cắt ngắn video hoặc dồn thông điệp chính lên nửa đầu.",
            "Kết CTA sớm hơn, sau đó dùng phần cuối làm reminder thay vì để offer nằm cuối.",
            "Test bản 6-10s tập trung một pain point/một benefit thay vì bản kể chuyện dài.",
        ]
        return suggestions

    suggestions = [
        "Đường cong giữ chân tương đối ổn: giữ cấu trúc hiện tại và test biến thể hook/caption nhỏ để tăng lift.",
        "Ưu tiên scale có kiểm soát; nếu CPI tăng, tạo bản clone thay CTA hoặc proof trước khi thay toàn bộ concept.",
    ]
    if cta_hint:
        suggestions.append(f"Giữ CTA {cta_hint}, chỉ test timing xuất hiện sớm hơn hoặc wording ngắn hơn.")
    return suggestions[:4]


def build_diag_row(snapshot_row: dict[str, str], insight_row: dict[str, Any], curve: list[float]) -> dict[str, str]:
    impressions = action_safe_int(insight_row.get("impressions"), snapshot_row.get("impressions"))
    plays = action_val(insight_row.get("video_play_actions"))
    if plays is None:
        plays = float(int_value(snapshot_row.get("video_plays")))
    thruplay = action_val(insight_row.get("video_thruplay_watched_actions"))
    if thruplay is None:
        thruplay = float(int_value(snapshot_row.get("thruplay") or snapshot_row.get("watched_6s")))
    p100 = action_val(insight_row.get("video_p100_watched_actions"))
    if p100 is None:
        p100 = float(int_value(snapshot_row.get("p100")))

    ret3 = ret_at(curve, 3)
    ret6 = ret_at(curve, 6)
    mid_second = min(max(10, len(curve) // 2), len(curve) - 1)
    ret_mid = ret_at(curve, mid_second)
    ret_last = curve[-1]
    hook_rate = rate((ret3 / 100.0) * plays, impressions)
    six_second_views = (ret6 / 100.0) * plays if plays is not None else None
    six_second_rate = rate(six_second_views, impressions)
    hooked_views = (ret3 / 100.0) * plays if plays is not None else None
    hold_rate = rate(thruplay, hooked_views)
    thruplay_rate = rate(thruplay, impressions)
    completion_rate = rate(p100, impressions)

    hook_drop = max(0.0, 100.0 - ret3)
    early_hold_drop = max(0.0, ret3 - ret6)
    mid_drop = max(0.0, ret6 - ret_mid)
    tail_drop = max(0.0, ret_mid - ret_last)
    issue, severity = classify_issue(
        hook_drop=hook_drop,
        early_hold_drop=early_hold_drop,
        mid_drop=mid_drop,
        ret3=ret3,
        ret6=ret6,
        ret_mid=ret_mid,
        ret_last=ret_last,
        completion_rate=completion_rate,
    )
    body = snapshot_row.get("body", "")
    cta = snapshot_row.get("call_to_action_type") or snapshot_row.get("cta") or ""
    fixes = suggestions_for(
        issue=issue,
        hook_drop=hook_drop,
        early_hold_drop=early_hold_drop,
        mid_drop=mid_drop,
        completion_rate=completion_rate,
        body=body,
        cta=cta,
    )

    return {
        "ad_id": snapshot_row.get("ad_id", ""),
        "ad_name": snapshot_row.get("ad_name", ""),
        "campaign_name": snapshot_row.get("campaign_name", ""),
        "adset_name": snapshot_row.get("adset_name", ""),
        "market": snapshot_row.get("market", ""),
        "spend": snapshot_row.get("spend", ""),
        "impressions": str(impressions),
        "video_plays": str(int(round(plays or 0))),
        "date_start": snapshot_row.get("date_start", "") or str(insight_row.get("date_start") or "")[:10],
        "date_stop": snapshot_row.get("date_stop", "") or str(insight_row.get("date_stop") or "")[:10],
        "status": "diagnosed",
        "skip_reason": "",
        "retention_curve": json.dumps([round(x, 6) for x in curve], ensure_ascii=False, separators=(",", ":")),
        "curve_len": str(len(curve)),
        "ret_3s": fmt_float(ret3, 6),
        "ret_6s": fmt_float(ret6, 6),
        "ret_mid": fmt_float(ret_mid, 6),
        "ret_last": fmt_float(ret_last, 6),
        "hook_rate_accurate": fmt_float(hook_rate),
        "hook_method": "play_curve@3s",
        "six_second_rate": fmt_float(six_second_rate),
        "six_second_views": "" if six_second_views is None else str(int(round(six_second_views))),
        "hold_rate": fmt_float(hold_rate),
        "thruplay_rate": fmt_float(thruplay_rate),
        "completion_rate": fmt_float(completion_rate),
        "hook_drop": fmt_float(hook_drop, 6),
        "early_hold_drop": fmt_float(early_hold_drop, 6),
        "mid_drop": fmt_float(mid_drop, 6),
        "tail_drop": fmt_float(tail_drop, 6),
        "primary_issue": issue,
        "severity": severity,
        "fix_suggestions": json.dumps(fixes, ensure_ascii=False, separators=(",", ":")),
        "body": body,
        "cta": cta,
        "permalink": snapshot_row.get("permalink", ""),
        "thumbnail_url": snapshot_row.get("thumbnail_url", ""),
        "flags": snapshot_row.get("flags", ""),
        "diagnosed_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
    }


def action_safe_int(primary: Any, fallback: Any) -> int:
    value = int_value(primary)
    if value:
        return value
    return int_value(fallback)


def skipped_row(snapshot_row: dict[str, str], reason: str) -> dict[str, str]:
    row = {field: "" for field in CSV_FIELDS}
    for field in [
        "ad_id",
        "ad_name",
        "campaign_name",
        "adset_name",
        "market",
        "spend",
        "impressions",
        "body",
        "permalink",
        "thumbnail_url",
        "flags",
    ]:
        row[field] = snapshot_row.get(field, "")
    row["date_start"] = snapshot_row.get("date_start", "")
    row["date_stop"] = snapshot_row.get("date_stop", "")
    row["video_plays"] = snapshot_row.get("video_plays", "")
    row["cta"] = snapshot_row.get("call_to_action_type") or snapshot_row.get("cta") or ""
    row["status"] = "skipped"
    row["skip_reason"] = reason
    row["diagnosed_at"] = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    return row


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in CSV_FIELDS})
    tmp.replace(path)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Diagnose Meta creative retention curves.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--snapshot", help="Input meta_creative_snapshot_*.csv. Default: latest for --project.")
    parser.add_argument("--project", default="MA", help="Project token in snapshot filename. Default MA.")
    parser.add_argument("--out", help="Output sidecar CSV path. Default meta_creative_diag_<project>_<start>_<end>.csv")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="Meta credentials JSON path.")
    parser.add_argument("--api-version", default=DEFAULT_API_VERSION, help=f"Meta Graph API version. Default {DEFAULT_API_VERSION}.")
    parser.add_argument("--impression-floor", type=int, default=DEFAULT_FLOOR, help=f"Minimum impressions. Default {DEFAULT_FLOOR}.")
    parser.add_argument("--max-creatives", type=int, default=DEFAULT_MAX_CREATIVES, help=f"Top spend cap. Default {DEFAULT_MAX_CREATIVES}.")
    parser.add_argument("--throttle", type=float, default=DEFAULT_THROTTLE, help=f"Seconds between successful Graph calls. Default {DEFAULT_THROTTLE}.")
    parser.add_argument("--retries", type=int, default=4, help="Retries for 429/transient Graph errors. Default 4.")
    parser.add_argument("--timeout", type=int, default=60, help="HTTP timeout seconds. Default 60.")
    parser.add_argument("--ad-id", action="append", help="Optional ad_id filter for smoke tests. Repeat or comma-separate.")
    return parser


def parse_ad_filter(values: list[str] | None) -> set[str]:
    out: set[str] = set()
    for value in values or []:
        for part in str(value).split(","):
            part = part.strip()
            if part:
                out.add(part)
    return out


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    snapshot_path = resolve_path(args.snapshot) if args.snapshot else latest_snapshot(args.project, DEFAULT_CREATIVE_DIR)
    assert snapshot_path is not None
    out_path = output_path_for(snapshot_path, resolve_path(args.out))
    project, start, end = parse_snapshot_name(snapshot_path)
    token = load_token(resolve_path(args.config) or DEFAULT_CONFIG)
    rows = read_snapshot(snapshot_path)
    ad_filter = parse_ad_filter(args.ad_id)

    eligible = [
        row for row in rows
        if is_video(row) and int_value(row.get("impressions")) >= args.impression_floor and (not ad_filter or row.get("ad_id") in ad_filter)
    ]
    eligible.sort(key=lambda row: (-num(row.get("spend")), row.get("ad_name", ""), row.get("ad_id", "")))
    capped = max(0, len(eligible) - args.max_creatives)
    targets = eligible[: args.max_creatives]
    log(
        "Meta creative diagnose input: "
        f"snapshot={relative_path(snapshot_path)} rows={len(rows)} eligible_video_floor={len(eligible)} "
        f"selected={len(targets)} capped={capped} project={project or args.project} window={start}..{end}"
    )

    output_rows: list[dict[str, str]] = []
    diagnosed: list[dict[str, str]] = []
    skipped: list[dict[str, str]] = []
    issue_counts: dict[str, int] = {}

    for index, snapshot_row in enumerate(targets, start=1):
        ad_id = str(snapshot_row.get("ad_id") or "").strip()
        if not ad_id:
            row = skipped_row(snapshot_row, "missing_ad_id")
            output_rows.append(row)
            skipped.append(row)
            continue
        try:
            insight_row, curve = fetch_ad_curve(
                token=token,
                api_version=args.api_version,
                ad_id=ad_id,
                start=start,
                end=end,
                retries=args.retries,
                timeout=args.timeout,
            )
            if not curve:
                row = skipped_row(snapshot_row, "no_video_play_curve_actions")
                output_rows.append(row)
                skipped.append(row)
            else:
                row = build_diag_row(snapshot_row, insight_row, curve)
                output_rows.append(row)
                diagnosed.append(row)
                issue_counts[row["primary_issue"]] = issue_counts.get(row["primary_issue"], 0) + 1
        except GraphError as exc:
            row = skipped_row(snapshot_row, exc.compact())
            output_rows.append(row)
            skipped.append(row)
        if index < len(targets) and args.throttle > 0:
            time.sleep(args.throttle)

    diagnosed.sort(key=lambda row: (-num(row.get("spend")), row.get("ad_name", ""), row.get("ad_id", "")))
    output_rows.sort(key=lambda row: (-num(row.get("spend")), row.get("ad_name", ""), row.get("ad_id", "")))
    write_csv(out_path, output_rows)

    distribution = ",".join(f"{key}:{issue_counts[key]}" for key in sorted(issue_counts)) or "none"
    log(
        "Meta creative diagnose output: "
        f"path={relative_path(out_path)} diagnosed={len(diagnosed)} skipped={len(skipped)} capped={capped} issue_distribution={distribution}"
    )
    sample = next((row for row in diagnosed if row.get("ad_id") == SAMPLE_AD_ID), None)
    if sample:
        hook = num(sample.get("hook_rate_accurate"))
        status = "OK" if 0.18 <= hook <= 0.23 else "CHECK"
        log(f"CHECK_AD ad_id={SAMPLE_AD_ID} hook_rate_accurate={hook:.4f} expected≈0.20 status={status}")
    else:
        log(f"CHECK_AD ad_id={SAMPLE_AD_ID} status=not_diagnosed")

    for row in diagnosed[:3]:
        fixes = json.loads(row.get("fix_suggestions") or "[]")
        log(
            "DIAG_SAMPLE "
            + json.dumps(
                {
                    "ad_id": row.get("ad_id"),
                    "ad_name": row.get("ad_name"),
                    "hook_rate_accurate": round(num(row.get("hook_rate_accurate")), 4),
                    "primary_issue": row.get("primary_issue"),
                    "severity": row.get("severity"),
                    "fix": fixes[0] if fixes else "",
                },
                ensure_ascii=False,
                separators=(",", ":"),
            )
        )
    for row in skipped[:5]:
        log(f"DIAG_SKIP ad_id={row.get('ad_id')} reason={row.get('skip_reason')}")
    if not diagnosed:
        raise SystemExit("No creatives diagnosed; see DIAG_SKIP lines for exact blockers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
